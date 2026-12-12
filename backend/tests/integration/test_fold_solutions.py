"""foldの固定幅分割とawk別解、元の改行・残り・順序の取り違えを実sandboxで検証する。"""

import asyncio
import shlex

from soj_backend.judge import JudgeVerdict, ShellgeiJudge
from tests.integration.solution_support import (
    SOLUTION_MARKS,
    solution_client,
    solution_repository,
)
from soj_shared.models.execution import ExecutionStatus


pytestmark = SOLUTION_MARKS
PROBLEM_ID = "PRACTICE-fold-01"


def test_fold_solutions_and_common_mistakes_in_real_sandboxes() -> None:
    # 参照解・別解と境界条件を確認し、幅の誤り・連結・切り捨て・整列の6誤答を拒否する。
    repository = solution_repository()
    record = repository.require(PROBLEM_ID)
    reference = record.definition.reference_solution
    alternative = (
        "awk 'NF==0{print;next} "
        "{for(i=1;i<=length($0);i+=8)print substr($0,i,8)}' input.txt"
    )
    cases = [
        ("reference", reference, JudgeVerdict.ACCEPTED),
        ("awk", alternative, JudgeVerdict.ACCEPTED),
        ("unchanged", "cat input.txt", JudgeVerdict.WRONG_ANSWER),
        ("width4", "fold -w4 input.txt", JudgeVerdict.WRONG_ANSWER),
        ("width9", "fold -w9 input.txt", JudgeVerdict.WRONG_ANSWER),
        ("joined", "tr -d '\\n' < input.txt | fold -w8", JudgeVerdict.WRONG_ANSWER),
        ("truncated", "cut -c1-8 input.txt", JudgeVerdict.WRONG_ANSWER),
        ("sorted", "fold -w8 input.txt | sort", JudgeVerdict.WRONG_ANSWER),
    ]
    judge = ShellgeiJudge(repository)
    with solution_client(repository) as client:
        for case_name, command, verdict in cases:
            execution = asyncio.run(client.run_with_timeout(command, PROBLEM_ID))
            context = (case_name, command, execution)
            assert execution.status is ExecutionStatus.COMPLETED, context
            assert execution.exit_code == 0, context
            assert execution.stderr == "", context
            assert judge.judge(execution, PROBLEM_ID).verdict is verdict, context
            if verdict is JudgeVerdict.ACCEPTED:
                assert execution.stdout == record.expected_output, context
        # 公開入力とは別に短い行・幅ちょうど・1文字超過・空行を確認する。
        # 入力の差し替えも隔離sandbox内で行い、各実行後にcontainerを破棄する。
        boundaries = [
            ("ABC\n", "ABC\n"),
            ("ABCDEFGH\n", "ABCDEFGH\n"),
            ("ABCDEFGHI\n", "ABCDEFGH\nI\n"),
            ("AB\n\nCDEFGHIJK\n", "AB\n\nCDEFGHIJ\nK\n"),
        ]
        for fixture, expected in boundaries:
            for solution in (reference, alternative):
                command = f"printf %s {shlex.quote(fixture)} > input.txt; {solution}"
                execution = asyncio.run(client.run_with_timeout(command, PROBLEM_ID))
                assert execution.status is ExecutionStatus.COMPLETED, execution
                assert execution.exit_code == 0, execution
                assert execution.stderr == "", execution
                assert execution.stdout == expected, execution
