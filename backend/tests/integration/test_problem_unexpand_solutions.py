"""unexpandの回答例・別解を実sandboxで検証する。"""

import asyncio
import shlex

from soj_backend.judge import JudgeVerdict, ShellgeiJudge
from tests.integration.solution_support import (
    SOLUTION_MARKS,
    solution_client,
    solution_repository,
)
from soj_shared.models.execution import ExecutionResult, ExecutionStatus
from tests.test_unexpand_problem import PROBLEM_ID, visible_indents

pytestmark = SOLUTION_MARKS


def test_unexpand_solutions() -> None:
    """公開入力と8境界で本文・端数の保持を調べ、幅や変換範囲を誤る4解を実judgeで区別する。"""
    repository = solution_repository()
    reference = repository.require(PROBLEM_ID).definition.reference_solution
    alternative = (
        "awk '{match($0,/^ */); n=4*int(RLENGTH/4); "
        'for(i=0;i<n;i+=4)printf "\\t"; '
        "print substr($0,n+1)}' input.txt | cat -T"
    )
    mistakes = (
        "unexpand input.txt | cat -T",
        "unexpand -t 4 input.txt | cat -T",
        r"sed 's/    /\t/g' input.txt | cat -T",
        r"sed 's/^    /\t/' input.txt | cat -T",
    )
    boundaries = (
        "",
        "alpha    beta\n",
        "   alpha\n",
        "     alpha  beta\n",
        "            alpha\n",
        "\n    a\n\n",
        "      \n",
        "    literal ^I\n",
    )
    judge = ShellgeiJudge(repository)

    def run(command: str) -> ExecutionResult:
        """隔離したrequestでcommandを実行し、正常終了時の出力と判定に使う実行結果を返す。"""
        execution = asyncio.run(client.run_with_timeout(command, PROBLEM_ID))
        assert execution.status is ExecutionStatus.COMPLETED, execution
        assert execution.exit_code == 0 and execution.stderr == "", execution
        assert not execution.truncated and not execution.timed_out, execution
        return execution

    with solution_client(repository) as client:
        for solution in (reference, alternative):
            execution = run(solution)
            assert execution.stdout == repository.require(PROBLEM_ID).expected_output
            assert judge.judge(execution, PROBLEM_ID).verdict is JudgeVerdict.ACCEPTED
            for fixture in boundaries:
                execution = run(
                    f"printf %s {shlex.quote(fixture)} > input.txt && {solution}"
                )
                assert execution.stdout == visible_indents(fixture), (solution, fixture)
        for mistake in mistakes:
            assert (
                judge.judge(run(mistake), PROBLEM_ID).verdict
                is JudgeVerdict.WRONG_ANSWER
            )
