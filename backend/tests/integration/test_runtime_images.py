import json
import os
import re
import time
import uuid
from collections.abc import Iterator
from contextlib import ExitStack
from pathlib import Path
from typing import Any

import docker
import pytest
import yaml

from ci.packages import ALPINE_MINIMUM
from tests.integration.image_samples import write_image_command
from soj_shared.version import APP_VERSION
from soj_runner.container_manager import OWNER_LABEL
from soj_shared.problem_repository import build_problem_repository
from tests.postgres_support import database_image


pytestmark = [
    pytest.mark.docker,
    pytest.mark.skipif(
        os.getenv("SOJ_RUN_DOCKER_TESTS") != "1"
        or os.getenv("SOJ_RUN_RUNTIME_IMAGE_TESTS") != "1",
        reason="enable Docker and runtime image tests after building both production targets",
    ),
]
ROOT = Path(__file__).resolve().parents[3]
COMPOSE = yaml.safe_load((ROOT / "docker-compose.yml").read_text(encoding="utf-8"))


@pytest.fixture
def runtime_client() -> Iterator[Any]:
    """明示されたlocal rootless daemonとbuild済みimageだけを使うtest clientを返す。"""
    assert os.environ.get("DOCKER_HOST", "").startswith("unix://")
    client = docker.from_env(timeout=30)
    try:
        assert "name=rootless" in client.info()["SecurityOptions"]
        for service in ("backend", "runner"):
            client.images.get(os.environ[f"SOJ_{service.upper()}_RUNTIME_IMAGE"])
        yield client
    finally:
        client.close()


def _image(service: str) -> str:
    """実際にbuildした各runtime imageの明示的なreferenceを環境から返す。"""
    return os.environ[f"SOJ_{service.upper()}_RUNTIME_IMAGE"]


def _restrictions(service: str) -> dict[str, Any]:
    """Composeの実行制限をDocker SDKへ渡し、test独自の緩い設定で起動しない。"""
    config = COMPOSE["services"][service]
    return {
        "read_only": config["read_only"],
        "tmpfs": dict(value.split(":", 1) for value in config["tmpfs"]),
        "cap_drop": config["cap_drop"],
        "security_opt": config["security_opt"],
    }


@pytest.mark.parametrize("service", ["backend", "runner"])
def test_production_image_contains_only_its_runtime_boundary(
    runtime_client: Any, service: str
) -> None:
    # 実imageのPython/Expat修正版、非root import、不要package・逆側コード・開発資産の不在を確認する。
    script = """
import importlib
import importlib.metadata
import json
import os
import pkgutil
import pyexpat
import sys
from pathlib import Path
from soj_shared.problem_repository import load_problem_repository

service = os.environ['SOJ_TEST_SERVICE']
# tarfile修正済みPythonと内蔵Expatの修正版を要求し、scannerの取りこぼしによる後退も拒否する。
assert sys.version_info[:3] >= (3, 12, 16)
assert pyexpat.version_info >= (2, 9, 0)
# 二乗時間parseの修正版を要求し、通常header・任意空白・重複key拒否の互換性を確認する。
from opentelemetry.trace import TraceState
assert tuple(map(int, importlib.metadata.version("opentelemetry-api").split("."))) >= (1, 45, 2)
assert dict(TraceState.from_header(["a=b"]).items()) == {"a": "b"}
assert dict(TraceState.from_header(["a=b,  c=d"]).items()) == {"a": "b", "c": "d"}
assert len(TraceState.from_header(["a=b,a=c"])) == 0
assert len(TraceState.from_header([" " * 1024])) == 0
# traceparentの短い境界入力を確認し、長いDoS payloadは生成しない。
from opentelemetry import trace
from opentelemetry.context import Context
from opentelemetry.trace.propagation.tracecontext import TraceContextTextMapPropagator
propagator = TraceContextTextMapPropagator()
header = "00-0123456789abcdef0123456789abcdef-0123456789abcdef-01"
for length, valid in ((512, True), (513, False)):
    context = propagator.extract({"traceparent": header + " " * (length-len(header))}, context=Context())
    assert trace.get_current_span(context).get_span_context().is_valid is valid
package = importlib.import_module('soj_backend' if service == 'backend' else 'soj_runner')
shared = importlib.import_module('soj_shared')
for base in (shared, package):
    for module in pkgutil.walk_packages(base.__path__, base.__name__ + '.'):
        importlib.import_module(module.name)
load_problem_repository()
assert os.getuid() == os.getgid() == 10001
assert not os.access('/app/backend', os.W_OK)
assert not Path('/run/docker.sock').exists()
assert not Path('tests').exists()
assert not list(Path('/app/backend').rglob('test_*.py'))
assert not Path('problems/yaml_data').exists()
assert not Path('/build').exists()
assert not Path('soj_tools').exists()
assert not Path('scripts').exists()
assert not Path('models').exists()
assert not list(Path('/app').rglob('poetry.lock'))
assert not list(Path('/app').rglob('pyproject.toml'))
assert 'CapEff:\\t0000000000000000' in Path('/proc/self/status').read_text()
packages = {d.metadata['Name'].lower() for d in importlib.metadata.distributions()}
assert not packages.intersection({'poetry', 'pytest', 'ruff', 'mypy', 'gunicorn', 'pytz', 'playwright', 'pyee'})
assert not any(name.startswith('types-') for name in packages)
if service == 'backend':
    assert 'docker' not in packages
    assert {'sqlalchemy', 'psycopg2-binary', 'pillow'} <= packages
    assert not Path('soj_runner').exists()
    assert importlib.util.find_spec('soj_runner') is None
else:
    assert 'docker' in packages
    assert not packages.intersection({'sqlalchemy', 'psycopg2-binary', 'pillow'})
    assert not Path('soj_backend').exists()
    assert importlib.util.find_spec('soj_backend') is None
print(json.dumps({'service': service, 'uid': os.getuid(), 'packages': sorted(packages)}))
"""
    output = runtime_client.containers.run(
        _image(service),
        ["python", "-c", script],
        environment={"SOJ_TEST_SERVICE": service, "DATABASE_URL": "sqlite:///:memory:"},
        network_mode="none",
        remove=True,
        **_restrictions(service),
    )
    assert json.loads(output)["uid"] == 10001


def _socket_binding() -> dict[str, dict[str, str]]:
    """明示済みlocal daemon socketを、test runner内の固定pathへmountする設定を返す。"""
    return {
        os.environ["DOCKER_HOST"].removeprefix("unix://"): {
            "bind": "/run/docker.sock",
            "mode": "ro",
        }
    }


def _socket_gid(client: Any) -> int:
    """rootless namespace内のsocket GIDを読み取り、host側の数値を誤用しない。"""
    output = client.containers.run(
        _image("runner"),
        ["python", "-c", "import os; print(os.stat('/run/docker.sock').st_gid)"],
        user="0:0",
        volumes=_socket_binding(),
        network_mode="none",
        remove=True,
        **_restrictions("runner"),
    )
    return int(output)


def test_runner_socket_requires_the_explicit_supplementary_group(
    runtime_client: Any,
) -> None:
    # 補助groupなしではsocketへ接続できず、実測GIDを付与した場合だけ同じ非root UIDで接続できる。
    script = """
import os
import socket
assert os.getuid() == 10001
with socket.socket(socket.AF_UNIX) as connection:
    try:
        connection.connect('/run/docker.sock')
    except PermissionError:
        print('denied')
    else:
        print('connected')
"""
    for groups, expected in (
        ([], b"denied"),
        ([_socket_gid(runtime_client)], b"connected"),
    ):
        output = runtime_client.containers.run(
            _image("runner"),
            ["python", "-c", script],
            group_add=groups,
            volumes=_socket_binding(),
            network_mode="none",
            remove=True,
            **_restrictions("runner"),
        )
        assert output.strip() == expected


def _wait_for_command(container: Any, command: list[str]) -> bytes:
    """一時serviceの起動を上限付きで待ち、成功した確認commandの出力を返す。"""
    deadline = time.monotonic() + 60
    while time.monotonic() < deadline:
        container.reload()
        assert container.status == "running", "temporary runtime exited during startup"
        result = container.exec_run(command)
        if result.exit_code == 0:
            return result.output
        time.sleep(0.2)
    pytest.fail("temporary runtime did not become ready")


def test_split_images_execute_judge_and_persist_through_private_networks(
    runtime_client: Any,
) -> None:
    # 本番targetと制限で起動し、内部通信・非root sandbox実行・text/image判定・DB保存を確認する。
    client = runtime_client
    owner = f"runtime-test-{uuid.uuid4().hex}"
    containers: list[Any] = []
    networks: list[Any] = []
    repository = build_problem_repository(
        ROOT / "problems/v3",
        ROOT / "problems/image",
        ROOT / "problems/v3/manifest.json",
    )
    secret = uuid.uuid4().hex + uuid.uuid4().hex

    def create_service(image: str, network: Any, alias: str, **kwargs: Any) -> Any:
        """test専用networkの固定aliasでcontainerを作成し、cleanup対象へ直ちに登録する。"""
        container = client.containers.create(
            image,
            name=f"{owner}-{alias}",
            network=network.name,
            networking_config={
                network.name: client.api.create_endpoint_config(aliases=[alias])
            },
            log_config=docker.types.LogConfig(
                type=COMPOSE["services"]["backend"]["logging"]["driver"],
                config=COMPOSE["services"]["backend"]["logging"]["options"],
            ),
            **kwargs,
        )
        containers.append(container)
        return container

    try:
        for suffix in ("runner", "db"):
            networks.append(client.networks.create(f"{owner}-{suffix}", internal=True))
        runner_network, db_network = networks
        db = create_service(
            database_image(),
            db_network,
            "db",
            environment={
                "POSTGRES_USER": "runtime_test",
                "POSTGRES_PASSWORD": secret,
                "POSTGRES_DB": "runtime_test",
            },
            tmpfs={"/var/lib/postgresql/data": "rw,size=128M"},
        )
        db.start()
        _wait_for_command(
            db, ["pg_isready", "-U", "runtime_test", "-d", "runtime_test"]
        )
        app_secret = uuid.uuid4().hex
        app_url = f"postgresql://runtime_app:{app_secret}@db:5432/runtime_test"
        maintenance = create_service(
            _image("backend"),
            db_network,
            "migrate",
            command=["python", "-m", "soj_backend.database_admin", "head"],
            environment={
                "MIGRATION_DATABASE_URL": f"postgresql://runtime_test:{secret}@db:5432/runtime_test",
                "DATABASE_URL": app_url,
            },
            **_restrictions("backend"),
        )
        maintenance.start()
        assert maintenance.wait(timeout=40)["StatusCode"] == 0
        runner = create_service(
            _image("runner"),
            runner_network,
            "runner",
            command=COMPOSE["services"]["runner"]["command"],
            environment={
                "DOCKER_HOST": "unix:///run/docker.sock",
                "SANDBOX_OWNER_ID": owner,
                "SANDBOX_IMAGE_ID": os.environ["SANDBOX_IMAGE_ID"],
                "RUNNER_SHARED_SECRET": secret,
            },
            volumes=_socket_binding(),
            group_add=[_socket_gid(client)],
            **_restrictions("runner"),
        )
        runner.start()
        _wait_for_command(
            runner,
            [
                "python",
                "-c",
                "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8001/internal/ready').read()",
            ],
        )
        backend = create_service(
            _image("backend"),
            runner_network,
            "backend",
            environment={
                "DATABASE_URL": app_url,
                "RUNNER_SHARED_SECRET": secret,
            },
            **_restrictions("backend"),
        )
        db_network.connect(backend)
        backend.start()
        _wait_for_command(
            backend,
            [
                "python",
                "-c",
                "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/api').read()",
            ],
        )
        for problem_id, command, verdict in (
            ("STANDARD-00000001", "echo test", "accepted"),
            ("STANDARD-00000001", "printf wrong", "wrong_answer"),
            (
                "IMAGE-00000001",
                write_image_command(
                    repository.require("IMAGE-00000001").answer_image, "jpg"
                ),
                "accepted",
            ),
        ):
            payload = json.dumps({"shellgei": command, "problem_id": problem_id})
            result = backend.exec_run(
                [
                    "python",
                    "-c",
                    "import sys, urllib.request; request = urllib.request.Request('http://127.0.0.1:8000/api/v3/submissions', data=sys.argv[1].encode(), headers={'Content-Type': 'application/json'}); print(urllib.request.urlopen(request, timeout=40).read().decode())",
                    payload,
                ]
            )
            assert result.exit_code == 0, result.output.decode()
            response = json.loads(result.output)
            assert response["verdict"] == verdict
            assert response["execution"]["status"] == "completed"
            assert response["persistence"] == "saved"
            assert response["submission_id"] > 0
            if problem_id.startswith("IMAGE"):
                assert response["artifact"]["media_type"] == "image/jpeg"
    finally:
        # 1件の停止・削除が失敗しても、残るtest専用資源のcleanupをすべて試みる。
        with ExitStack() as cleanup:
            for network in networks:
                cleanup.callback(network.remove)
            cleanup.callback(_remove_owned_sandboxes, client, owner)
            for container in containers:
                cleanup.callback(container.remove, force=True, v=True)
                cleanup.callback(container.stop, timeout=20)


def _remove_owned_sandboxes(client: Any, owner: str) -> None:
    """service停止後に当該test ownerのsandboxだけを回収し、他環境には触れない。"""
    with ExitStack() as cleanup:
        for sandbox in client.containers.list(
            all=True, filters={"label": f"{OWNER_LABEL}={owner}"}
        ):
            cleanup.callback(sandbox.remove, force=True, v=True)


@pytest.mark.parametrize("service", ["backend", "runner", "frontend", "db", "sandbox"])
def test_runtime_image_product_version(runtime_client: Any, service: str) -> None:
    """実際の本番5 imageが製品versionの正本と同じOCI labelを持つことを確認する。"""
    references = {
        "backend": os.getenv("SOJ_BACKEND_RUNTIME_IMAGE"),
        "runner": os.getenv("SOJ_RUNNER_RUNTIME_IMAGE"),
        "frontend": os.getenv("SOJ_COMPOSE_FRONTEND_IMAGE"),
        "db": database_image(),
        "sandbox": os.getenv("SANDBOX_IMAGE_ID"),
    }
    image = runtime_client.images.get(references[service])
    assert (
        image.attrs["Config"]["Labels"]["org.opencontainers.image.version"]
        == APP_VERSION
    )


def test_frontend_runtime_contains_fixed_nginx_and_x11_libraries(
    runtime_client: Any,
) -> None:
    """実frontendのnginx・OpenSSL・Expat・libxml2・XSLT・X11/XPM・Brotli・zlib・zstd・musl関連packageが修正版から後退しないことを確認する。"""
    output = runtime_client.containers.run(
        os.environ["SOJ_COMPOSE_FRONTEND_IMAGE"],
        [
            "-ec",
            'nginx -v 2>&1; apk --no-network info --exists "$@"',
            "check-versions",
            *ALPINE_MINIMUM["frontend"],
        ],
        entrypoint="/bin/sh",
        network_mode="none",
        read_only=True,
        cap_drop=["ALL"],
        security_opt=["no-new-privileges:true"],
        remove=True,
    )
    version = re.search(rb"nginx/(\d+)\.(\d+)\.(\d+)", output)
    assert version is not None, output
    assert tuple(int(part) for part in version.groups()) >= (1, 31, 11), output


def test_frontend_runtime_has_no_curl_client_or_library(runtime_client: Any) -> None:
    """不要なcurl本体・別名・共有libraryが実frontendへ再収録されないことを確認する。"""
    runtime_client.containers.run(
        os.environ["SOJ_COMPOSE_FRONTEND_IMAGE"],
        [
            "-ec",
            """
for package in curl libcurl; do
    if apk --no-network info --exists "$package"; then
        echo "unexpected package: $package" >&2
        exit 1
    fi
done
for command in curl wcurl; do
    if command -v "$command"; then exit 1; fi
done
for library in /lib/libcurl.so* /usr/lib/libcurl.so* /usr/local/lib/libcurl.so*; do
    if test -e "$library" || test -L "$library"; then exit 1; fi
done
""",
        ],
        entrypoint="/bin/sh",
        network_mode="none",
        read_only=True,
        cap_drop=["ALL"],
        security_opt=["no-new-privileges:true"],
        remove=True,
    )


@pytest.mark.parametrize("service", ["backend", "runner", "sandbox"])
def test_runtime_apt_is_fixed_and_has_no_bootstrap_ca_override(
    runtime_client: Any, service: str
) -> None:
    """実収録APT/libaptの修正版を要求し、一時CAやbootstrap設定の残存を拒否する。"""
    image = os.environ["SANDBOX_IMAGE_ID"] if service == "sandbox" else _image(service)
    library = "libapt-pkg6.0t64" if service == "sandbox" else "libapt-pkg7.0"
    minimum = "2.8.4ubuntu0.1" if service == "sandbox" else "3.0.4"
    script = (
        "set -eu; for package in apt "
        + library
        + "; do actual=$(dpkg-query -W -f='${Version}' \"$package\"); "
        + 'dpkg --compare-versions "$actual" ge '
        + minimum
        + "; done; "
        + "test ! -e /tmp/soj-apt-ca.pem; test ! -e /tmp/soj-prepare-apt.sh; "
        + "test ! -e /etc/apt/apt.conf.d/99soj-apt-bootstrap"
    )
    runtime_client.containers.run(
        image,
        ["/bin/sh", "-ec", script],
        network_mode="none",
        read_only=True,
        cap_drop=["ALL"],
        security_opt=["no-new-privileges:true"],
        remove=True,
    )


@pytest.mark.parametrize("service", ["backend", "runner"])
def test_runtime_debian_glibc_zstd_and_openssl_packages_are_fixed(
    runtime_client: Any, service: str
) -> None:
    """両最終イメージでglibc・zstd・OpenSSLのインストール状態・Debian修正revisionを検査する。"""
    runtime_client.containers.run(
        _image(service),
        [
            "/bin/sh",
            "-ec",
            """while read -r pkg minimum; do
                test "$(dpkg-query -W -f='${db:Status-Status}' "$pkg")" = installed
                version=$(dpkg-query -W -f='${Version}' "$pkg")
                dpkg --compare-versions "$version" ge "$minimum"
            done <<'PACKAGES'
libc6 2.41-12+deb13u6
libc-bin 2.41-12+deb13u6
libzstd1 1.5.7+dfsg-1+deb13u1
libssl3t64 3.5.10-1~deb13u1
openssl 3.5.10-1~deb13u1
openssl-provider-legacy 3.5.10-1~deb13u1
PACKAGES
python -c 'import ssl; assert ssl.OPENSSL_VERSION_INFO[:4] >= (3, 5, 0, 10); ssl.create_default_context()'
""",
        ],
        network_mode="none",
        read_only=True,
        cap_drop=["ALL"],
        security_opt=["no-new-privileges:true"],
        remove=True,
    )


@pytest.mark.parametrize("service", ["backend", "runner"])
def test_runtime_debian_zlib_is_fixed_and_preserves_compression(
    runtime_client: Any, service: str
) -> None:
    """実Debian packageの修正下限と、通常のnative gzip書き込み・CRC結合を通信なしで確認する。"""
    script = """
import ctypes
import gzip
import subprocess
import zlib
from pathlib import Path

# backend・runner の双方で shadow 由来の2パッケージが修正版以上であることを確認する。
for package in ("login.defs", "passwd"):
    revision = subprocess.check_output(
        ["dpkg-query", "-W", "-f=${Version}", package], text=True
    ).strip()
    subprocess.run(
        ["dpkg", "--compare-versions", revision, "ge", "1:4.17.5-0+deb13u1"], check=True
    )
minimum = "1:1.3.dfsg+really1.3.1-1+deb13u1"
actual = subprocess.check_output(
    ["dpkg-query", "-W", "-f=${Version}", "zlib1g"], text=True
).strip()
subprocess.run(["dpkg", "--compare-versions", actual, "ge", minimum], check=True)
# upstreamのversion文字列ではbackportを識別できないため、Debian revisionを比較する。
for version, accepted in (
    ("1:1.3.dfsg+really1.3.1-1+b1", False),
    (minimum, True),
    ("1:1.3.dfsg+really1.3.1-1+deb13u2", True),
):
    assert (subprocess.run(
        ["dpkg", "--compare-versions", version, "ge", minimum]
    ).returncode == 0) is accepted

native = ctypes.CDLL("libz.so.1")
native.gzopen.argtypes = [ctypes.c_char_p, ctypes.c_char_p]
native.gzopen.restype = ctypes.c_void_p
native.gzwrite.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint]
native.gzwrite.restype = ctypes.c_int
native.gzclose.argtypes = [ctypes.c_void_p]
native.gzclose.restype = ctypes.c_int
native.crc32_combine64.argtypes = [ctypes.c_ulong, ctypes.c_ulong, ctypes.c_longlong]
native.crc32_combine64.restype = ctypes.c_ulong
payload = "alpha=12\\n色=red\\nbeta=34\\n".encode()
path = Path("/tmp/soj-zlib-roundtrip.gz")
handle = native.gzopen(bytes(path), b"wb")
assert handle
try:
    assert native.gzwrite(handle, payload, len(payload)) == len(payload)
finally:
    assert native.gzclose(handle) == 0
assert gzip.decompress(path.read_bytes()) == payload
for position in (0, 8, len(payload)):
    first, second = payload[:position], payload[position:]
    assert native.crc32_combine64(
        zlib.crc32(first), zlib.crc32(second), len(second)
    ) == zlib.crc32(payload)
path.unlink()
print(actual)
"""
    runtime_client.containers.run(
        _image(service),
        ["python", "-c", script],
        network_mode="none",
        mem_limit="512m",
        nano_cpus=500000000,
        pids_limit=50,
        remove=True,
        **_restrictions(service),
    )


@pytest.mark.parametrize(
    "distribution,ca_path,expected_message",
    [
        ("debian", "/tmp/nonexistent-soj-ca.pem", b""),
        (
            "unsupported",
            "/etc/ssl/certs/ca-certificates.crt",
            b"unsupported APT distribution",
        ),
    ],
)
def test_apt_bootstrap_rejects_missing_ca_and_unknown_distribution_before_acquisition(
    runtime_client: Any, distribution: str, ca_path: str, expected_message: bytes
) -> None:
    """通信不可・read-onlyの一時image内で不正bootstrapが取得前に停止することを確認する。"""
    payload = (ROOT / "ci/prepare_apt.sh").read_text(encoding="utf-8")
    container = runtime_client.containers.create(
        _image("backend"),
        ["/bin/sleep", "30"],
        network_mode="none",
        read_only=True,
        tmpfs={"/tmp": "rw,noexec,nosuid,nodev,size=1M,mode=1777"},
        cap_drop=["ALL"],
        security_opt=["no-new-privileges:true"],
        mem_limit="512m",
        nano_cpus=500000000,
        pids_limit=50,
    )
    try:
        container.start()
        result = container.exec_run(
            ["/bin/sh", "-c", payload, "soj-apt-probe", distribution, ca_path]
        )
        assert result.exit_code != 0
        if expected_message:
            assert expected_message in result.output
        else:
            assert result.output == b""
    finally:
        try:
            container.stop(timeout=5)
        finally:
            container.remove(force=True, v=True)
