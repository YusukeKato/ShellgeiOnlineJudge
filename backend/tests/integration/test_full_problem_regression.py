import asyncio
import os
from pathlib import Path

import pytest
from soj_shared.problem_schema import load_problem_definition
from tests.integration.solution_support import solution_client, solution_repository
from soj_backend.judge import JudgeVerdict, ShellgeiJudge


pytestmark = [
    pytest.mark.docker,
    pytest.mark.full_regression,
    pytest.mark.skipif(
        os.getenv("SOJ_RUN_DOCKER_TESTS") != "1"
        or os.getenv("SOJ_RUN_FULL_REGRESSION") != "1",
        reason="explicit isolated-host opt-in is required for full regression",
    ),
]

REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
V3_DIRECTORY = REPOSITORY_ROOT / "problems" / "v3"


def test_all_problem_answers_in_real_sandboxes() -> None:
    # 全回答例を実行し、画像問題のみconvert未収録による画像欠損を確認する。
    repository = solution_repository()
    judge = ShellgeiJudge(repository)
    with solution_client(repository) as client:
        for yaml_path in sorted(V3_DIRECTORY.glob("*.yaml")):
            definition = load_problem_definition(yaml_path)
            execution = asyncio.run(
                client.run_with_timeout(
                    definition.reference_solution,
                    yaml_path.stem,
                )
            )
            verdict = judge.judge(execution, yaml_path.stem).verdict
            if yaml_path.stem.startswith("IMAGE-"):
                assert execution.exit_code == 127 and execution.artifact is None, (
                    yaml_path.name
                )
                assert verdict is JudgeVerdict.WRONG_IMAGE, yaml_path.name
            else:
                assert verdict is JudgeVerdict.ACCEPTED, yaml_path.name
