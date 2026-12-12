"""revの文字反転とawk別解、行順・空行・スペースの取り違えを実sandboxで検証する。"""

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
PROBLEM_ID = "PRACTICE-rev-01"


def test_rev_solutions_and_common_mistakes_in_real_sandboxes() -> None:
    # 参照解・別解と境界条件を確認し、行順反転・空行削除・スペース圧縮などの6誤答を拒否する。
    repository = solution_repository()
    record = repository.require(PROBLEM_ID)
    reference = record.definition.reference_solution
    alternative = 'awk \'{for(i=length($0);i>0;i--)printf "%s",substr($0,i,1);print ""}\' input.txt'
    cases = [
        ("reference", reference, JudgeVerdict.ACCEPTED),
        ("awk", alternative, JudgeVerdict.ACCEPTED),
        ("unchanged", "cat input.txt", JudgeVerdict.WRONG_ANSWER),
        ("line_order", "tac input.txt", JudgeVerdict.WRONG_ANSWER),
        ("both_orders", "rev input.txt | tac", JudgeVerdict.WRONG_ANSWER),
        ("blank_removed", "rev input.txt | sed '/^$/d'", JudgeVerdict.WRONG_ANSWER),
        ("space_squeezed", "rev input.txt | tr -s ' '", JudgeVerdict.WRONG_ANSWER),
        (
            "words_only",
            "awk '{for(i=NF;i>0;i--)printf \"%s%s\",$i,(i==1?ORS:OFS)}' input.txt",
            JudgeVerdict.WRONG_ANSWER,
        ),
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
        # 公開入力とは別に空ファイル・1文字・行境界・空行と端のスペースを確認する。
        # fixtureの差し替えも隔離sandbox内で行い、ホストでは解答を実行しない。
        boundaries = [
            ("", ""),
            ("Q\n", "Q\n"),
            ("ab\nCD\n", "ba\nDC\n"),
            (" aB  \n\n", "  Ba \n\n"),
        ]
        for fixture, expected in boundaries:
            for solution in (reference, alternative):
                command = f"printf %s {shlex.quote(fixture)} > input.txt; {solution}"
                execution = asyncio.run(client.run_with_timeout(command, PROBLEM_ID))
                assert execution.status is ExecutionStatus.COMPLETED, execution
                assert execution.exit_code == 0, execution
                assert execution.stderr == "", execution
                assert execution.stdout == expected, execution
