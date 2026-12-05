import os
import time
import uuid
from contextlib import ExitStack
from typing import Any

import docker
import pytest

from tests.postgres_support import database_image, upstream_postgres_image


pytestmark = [
    pytest.mark.docker,
    pytest.mark.skipif(
        os.getenv("SOJ_RUN_DOCKER_TESTS") != "1",
        reason="enable Docker tests after building the database image",
    ),
]


def sql(container: Any, statement: str) -> str:
    """専用DBへ固定SQLを実行し、失敗を隠さず結果を返す。外部portは使用しない。"""
    result = container.exec_run(
        [
            "psql",
            "-U",
            "upgrade_test",
            "-d",
            "upgrade_test",
            "-At",
            "-v",
            "ON_ERROR_STOP=1",
            "-c",
            statement,
        ]
    )
    assert result.exit_code == 0, result.output.decode()
    return result.output.decode().strip()


def wait_ready(container: Any) -> None:
    """initdb中の一時serverを避け、PID 1のpostgresがSQLを受け付けるまで上限付きで待つ。"""
    deadline = time.monotonic() + 45
    while time.monotonic() < deadline:
        container.reload()
        if container.status == "exited":
            raise RuntimeError("temporary database exited")
        result = container.exec_run(["cat", "/proc/1/comm"])
        if result.exit_code == 0 and result.output.strip() == b"postgres":
            result = container.exec_run(["pg_isready", "-U", "upgrade_test"])
            if result.exit_code == 0:
                return
        time.sleep(0.2)
    raise TimeoutError("temporary database did not become ready")


def test_existing_database_survives_image_upgrade_and_rollback() -> None:
    # 旧imageの初期化済みvolumeを新imageで読み書きし、旧imageへの復帰後もdataと非root実行を確認する。
    assert os.environ.get("DOCKER_HOST", "").startswith("unix://")
    client = docker.from_env(timeout=30)
    with ExitStack() as cleanup:
        cleanup.callback(client.close)
        assert "name=rootless" in client.info()["SecurityOptions"]
        old = client.images.get(upstream_postgres_image())
        new = client.images.get(database_image())
        # DBのABIと既存volumeを変えず、OpenSSL・musl-utils・zlib・zstd・XSLT・Kerberosの旧copyを拒否する。
        client.containers.run(
            new,
            [
                "--no-network",
                "info",
                "--exists",
                "busybox>=1.37.0-r32",
                "busybox-binsh>=1.37.0-r32",
                "ssl_client>=1.37.0-r32",
                "libcrypto3>=3.5.10-r0",
                "libssl3>=3.5.10-r0",
                "musl>=1.2.6-r3",
                "musl-utils>=1.2.6-r3",
                "zlib>=1.4-r0",
                "zstd-libs>=1.6.0-r1",
                "libxml2>=2.13.9-r5",
                "libxslt>=1.1.43-r4",
                "krb5-libs>=1.22.3-r0",
            ],
            entrypoint="/sbin/apk",
            network_mode="none",
            read_only=True,
            cap_drop=["ALL"],
            security_opt=["no-new-privileges:true"],
            remove=True,
        )
        for field in ("Entrypoint", "Cmd", "Volumes"):
            assert new.attrs["Config"][field] == old.attrs["Config"][field]
        assert "PGDATA=/var/lib/postgresql/data" in new.attrs["Config"]["Env"]
        owner = "soj-db-upgrade-" + uuid.uuid4().hex
        volume = client.volumes.create(name=owner, labels={"soj.test.owner": owner})
        cleanup.callback(volume.remove)
        old_version = None
        for index, image in enumerate((old.id, new.id, old.id)):
            assert image is not None
            with ExitStack() as containers:
                container = client.containers.create(
                    image,
                    name=f"{owner}-{index}",
                    environment={
                        "POSTGRES_USER": "upgrade_test",
                        "POSTGRES_DB": "upgrade_test",
                        "POSTGRES_PASSWORD": uuid.uuid4().hex,
                    },
                    volumes={
                        volume.name: {"bind": "/var/lib/postgresql/data", "mode": "rw"}
                    },
                    network_mode="none",
                    mem_limit="256m",
                    memswap_limit="256m",
                    pids_limit=100,
                    log_config=docker.types.LogConfig(type="none"),
                )
                containers.callback(container.remove, force=True, v=True)
                container.start()
                wait_ready(container)
                version = int(sql(container, "SHOW server_version_num"))
                assert 150000 <= version < 160000
                # 15.20同士の比較に後退せず、旧15.19→修正版→旧15.19の実遷移を確認する。
                if index == 0:
                    assert version == 150019
                    old_version = version
                elif index == 1:
                    assert old_version is not None
                    assert 150020 <= version < 160000 and version > old_version
                else:
                    assert version == old_version
                status = container.exec_run(["cat", "/proc/1/status"])
                assert status.exit_code == 0
                # streamを使わないexecの結果はbyte列として受け取る。
                assert isinstance(status.output, bytes)
                uid = next(
                    line
                    for line in status.output.decode().splitlines()
                    if line.startswith("Uid:")
                )
                assert all(int(value) != 0 for value in uid.split()[1:])
                if index == 0:
                    sql(container, "CREATE TABLE retained (id integer PRIMARY KEY)")
                assert sql(container, "SELECT count(*) FROM retained") == str(index)
                sql(container, f"INSERT INTO retained VALUES ({index})")
                assert sql(container, "SELECT count(*) FROM retained") == str(index + 1)
                # SIGTERM/SIGINTを受けるPID 1を維持し、次の起動前に正常終了を確認する。
                container.stop(timeout=20)
                container.reload()
                assert container.attrs["State"]["ExitCode"] == 0
