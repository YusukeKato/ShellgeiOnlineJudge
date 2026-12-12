"""IDごとのテキスト問題ケースを実際の判定処理へ通す。"""

import asyncio

import pytest

from soj_backend.judge import JudgeVerdict, ShellgeiJudge
from soj_shared.models.execution import ExecutionStatus
from tests.integration.solution_support import (
    SOLUTION_MARKS,
    solution_client,
    solution_repository,
)
from tests.problem_cases import CASES, SolutionCase, load_cases

pytestmark = SOLUTION_MARKS


@pytest.mark.parametrize(
    ("problem_id", "case"),
    [
        pytest.param(path.stem, case, id=f"{path.stem}-{index}")
        for path in sorted(CASES.glob("*.yaml"))
        for index, case in enumerate(load_cases(path), 1)
    ],
)
def test_public_and_boundary(problem_id: str, case: SolutionCase) -> None:
    """公開例の回答例・別解・誤答を採点し、正しい両解法は追加境界でも照合する。"""
    repo = solution_repository()
    record = repo.require(problem_id)
    judge = ShellgeiJudge(repo)
    with solution_client(repo) as client:
        for command, verdict in (
            (record.definition.reference_solution, JudgeVerdict.ACCEPTED),
            (case.alternative, JudgeVerdict.ACCEPTED),
            (case.mistake, JudgeVerdict.WRONG_ANSWER),
        ):
            result = asyncio.run(client.run_with_timeout(command, problem_id))
            assert result.status is ExecutionStatus.COMPLETED
            assert result.exit_code == 0 and result.stderr == ""
            assert not result.timed_out and not result.truncated
            assert judge.judge(result, problem_id).verdict is verdict
            if verdict is JudgeVerdict.WRONG_ANSWER:
                continue
            assert result.stdout == record.expected_output
            boundary = asyncio.run(
                client.run_with_timeout(case.setup + "; " + command, problem_id)
            )
            assert boundary.status is ExecutionStatus.COMPLETED
            assert boundary.exit_code == 0 and boundary.stderr == ""
            assert not boundary.timed_out and not boundary.truncated
            assert boundary.stdout == case.expected
