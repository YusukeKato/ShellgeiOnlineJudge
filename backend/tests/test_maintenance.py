"""日常保守の選択条件と、誤った成功・上書きを防ぐ検査。"""

from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest
import yaml

from ci import packages
from soj_runner.sandbox_executor import SandboxOutputCapturer
from soj_shared.problem_schema import load_problem_definition
from soj_tools.problem_manifest import create_preview
from tests.integration.solution_support import solution_client
from tests.problem_cases import CASES, load_cases
from tools import workflow_status
from tools.soj import check_plan

ROOT = Path(__file__).resolve().parents[2]


def test_cases_have_text_problems_and_distinct_commands() -> None:
    """全追加ケースに実在のテキスト問題を要求し、誤答と本解の取り違えを拒否する。"""
    paths = sorted(CASES.glob("*.yaml"))
    assert paths
    for path in paths:
        definition = load_problem_definition(ROOT / "problems/v3" / path.name)
        assert definition.judge.type == "text"
        for case in load_cases(path):
            assert case.mistake != definition.reference_solution


@pytest.mark.parametrize(
    "invalid", ["cases: []", "cases: []\ncases: []", "cases: [{expected: 3}]"]
)
def test_invalid_cases_fail_before_docker(tmp_path: Path, invalid: str) -> None:
    """空・重複・項目不足をスキップ扱いにしない。"""
    path = tmp_path / "invalid.yaml"
    path.write_text(invalid)
    with pytest.raises(ValueError, match="invalid.yaml"):
        load_cases(path)


def test_preview_is_exclusive_and_text_only(tmp_path: Path) -> None:
    """共通画像を複製し、既存画像・画像問題・範囲外の指定は拒否する。"""
    source = "STANDARD-00000001.jpg"
    (tmp_path / source).write_bytes((ROOT / "problems/image" / source).read_bytes())
    definitions = ROOT / "problems/v3"
    create_preview(definitions, tmp_path, "PRACTICE-uniq-03")
    target = tmp_path / "PRACTICE-uniq-03.jpg"
    assert target.read_bytes() == (tmp_path / source).read_bytes()
    target.write_bytes(b"keep")
    with pytest.raises(FileExistsError):
        create_preview(definitions, tmp_path, "PRACTICE-uniq-03")
    assert target.read_bytes() == b"keep"
    for invalid in ("../outside", "IMAGE-00000001"):
        with pytest.raises(ValueError):
            create_preview(definitions, tmp_path, invalid)


def test_solution_cleanup_even_if_pool_fails(monkeypatch: pytest.MonkeyPatch) -> None:
    """実daemonへ接続せず、初期化・破棄の両方で例外が出てもclientを閉じる。"""
    monkeypatch.setenv("SOJ_RUN_DOCKER_TESTS", "1")
    monkeypatch.setenv("DOCKER_HOST", "unix:///nonexistent")
    with (
        patch("tests.integration.solution_support.ContainerManager") as manager,
        patch("tests.integration.solution_support.ShellgeiDockerClient") as client,
    ):
        manager.return_value.initialize_pool.side_effect = ValueError("init")
        manager.return_value.shutdown_pool.side_effect = RuntimeError("cleanup")
        with pytest.raises(RuntimeError, match="cleanup"), solution_client(MagicMock()):
            pytest.fail("pool unavailable")
        client.return_value.close.assert_called_once()


def test_oversized_artifact_closes_stream() -> None:
    """境界を超えた判定画像を破棄し、読み取り途中のストリームも閉じる。"""
    stream = MagicMock()
    stream.__iter__.return_value = iter([b"12345", b"6"])
    container = MagicMock()
    container.exec_run.return_value.output = stream
    assert SandboxOutputCapturer._read_artifact(container, ["unused"], 4) is None
    stream.close.assert_called_once()


def test_alpine_pins_match_across_images() -> None:
    """共通ライブラリの固定ずれをオフラインで検出し、配布終了を成功扱いしない。"""
    _, inventory = packages.alpine_inventory()
    assert set(inventory["libxml2"]) == {"frontend", "db"}
    with patch.object(packages, "alpine_versions", return_value={}):
        assert packages.check_dependencies(True) == 1
    for bad in ("a", "a=1-r0 a=2-r0"):
        with pytest.raises(ValueError):
            packages.pinned_packages("RUN apk add --no-cache --upgrade " + bad)


def test_dependabot_batches_compatible_updates() -> None:
    """定期更新を種類ごとにまとめ、メジャー更新を通常グループに混ぜない。"""
    config = yaml.safe_load((ROOT / ".github/dependabot.yml").read_text())
    for update in config["updates"]:
        group = next(g for g in update["groups"].values() if g["patterns"] == ["*"])
        assert set(group["update-types"]) == {"minor", "patch"}


def test_check_plan_defaults_to_both() -> None:
    """差分不明・混在・共通部の変更は検査を縮小しない。"""
    for paths in (
        [],
        ["unknown"],
        ["frontend/Dockerfile"],
        ["frontend/x", "backend/x"],
    ):
        assert check_plan(paths) == (True, True)
    assert check_plan(["problems/v3/new.yaml"]) == (True, False)
    assert check_plan(["frontend/src/main.tsx"]) == (False, True)
    assert check_plan(["frontend/src/api/submission.fixture.json"]) == (True, True)


def test_latest_attempt_wins_and_stale_success_is_ignored() -> None:
    """同一SHAの最新失敗を旧成功・別コミット・forkの実行で覆わない。"""
    run = dict(
        id=1,
        run_attempt=1,
        head_sha="a",
        event="push",
        head_branch="main",
        path="ci",
        head_repository={"full_name": workflow_status.REPO},
        conclusion="success",
    )
    failed = dict(run, run_attempt=2, conclusion="failure")
    runs = [
        failed,
        run,
        dict(run, id=3, head_sha="b"),
        dict(run, id=4, head_repository=None),
    ]
    assert workflow_status.latest_runs(runs, "a", "push") == {"ci": failed}


def test_deploy_requires_confirmed_record() -> None:
    """配備workflow成功でも記録stepが省略された場合は未配備として返す。"""
    runs = [
        dict(
            id=i,
            run_attempt=1,
            head_sha="a",
            event="push",
            head_branch="main",
            path=f".github/workflows/{name}",
            head_repository={"full_name": workflow_status.REPO},
            status="completed",
            conclusion="success",
            html_url="url",
        )
        for i, name in enumerate((*workflow_status.WORKFLOWS, "deploy.yaml"))
    ]
    for result, code in (("skipped", 1), ("success", 0)):
        step = {"name": workflow_status.DEPLOY_RECORD_STEP, "conclusion": result}
        job = {"name": "deploy", "conclusion": "success", "steps": [step]}
        with patch.object(
            workflow_status,
            "api",
            side_effect=[
                {"object": {"sha": "a"}},
                {"workflow_runs": runs},
                {"jobs": [job]},
            ],
        ):
            assert workflow_status.status(None) == code
