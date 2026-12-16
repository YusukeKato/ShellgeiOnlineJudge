import os
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("package", ["ca-certificates", "dbus-user-session"])
@pytest.mark.parametrize("failure", ["", "test", "update"])
def test_ubuntu_sources_only(tmp_path: Path, package: str, failure: str) -> None:
    """両段階の取得元を限定し、設定欠落・更新失敗時にはインストールしない。"""
    stub = tmp_path / "sudo"
    stub.write_text(
        '#!/bin/bash\necho "$*" >> "$CALLS"\n'
        'if [[ -n $FAIL && " $* " == *" $FAIL "* ]]; then exit 1; fi\n'
    )
    stub.chmod(0o700)
    log = tmp_path / "calls"
    result = subprocess.run(
        ["bash", str(ROOT / "ci/install_ubuntu_package.sh"), package],
        env=dict(
            os.environ,
            PATH=f"{tmp_path}:{os.environ['PATH']}",
            CALLS=str(log),
            FAIL=failure,
        ),
        check=False,
    )
    assert result.returncode == int(bool(failure))
    calls = log.read_text().splitlines()
    source = "/etc/apt/sources.list.d/ubuntu.sources"
    assert calls[0] == f"test -s {source}"
    apt = f"apt-get -o Dir::Etc::sourcelist={source} -o Dir::Etc::sourceparts=-"
    expected = []
    if failure != "test":
        expected.append(f"{apt} --no-list-cleanup --error-on=any update")
    if not failure:
        flags = "--only-upgrade " if package == "ca-certificates" else ""
        expected.append(f"{apt} install -y {flags}{package}")
    assert calls[1:] == expected
