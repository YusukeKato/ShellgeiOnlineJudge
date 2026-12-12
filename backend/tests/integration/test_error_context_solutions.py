"""エラー前後の抽出で、自然な別解と文脈・境界の誤解を実sandboxで区別する。"""

import asyncio

from soj_backend.judge import JudgeVerdict, ShellgeiJudge
from tests.integration.solution_support import (
    SOLUTION_MARKS,
    solution_client,
    solution_repository,
)
from soj_shared.models.execution import ExecutionStatus


pytestmark = SOLUTION_MARKS
PROBLEM_ID = "STANDARD-00000061"


def test_error_context_solutions_and_common_mistakes_in_real_sandboxes() -> None:
    # 参照解・行番号集合の別解を受理し、文脈・境界・重複の扱いを取り違えた誤答を拒否する。
    repository = solution_repository()
    cases = [
        (repository.require(PROBLEM_ID).definition.reference_solution, True),
        (
            "awk '{line[NR]=$0;if($0~/^ERROR /)"
            "keep[NR-1]=keep[NR]=keep[NR+1]=1} "
            "END{for(i=1;i<=NR;i++)if(keep[i])print line[i]}' input.txt",
            True,
        ),
        ("grep '^ERROR ' input.txt", False),
        ("grep -C 1 '^ERROR ' input.txt", False),
        ("grep -C 1 --no-group-separator 'ERROR' input.txt", False),
        ("grep -C 1 --no-group-separator '^ERROR' input.txt", False),
        (
            repository.require(PROBLEM_ID).definition.reference_solution
            + " | awk '!seen[$0]++'",
            False,
        ),
        (
            "awk '{line[NR]=$0} END{for(i=1;i<=NR;i++)if(line[i]~/^ERROR /)"
            "for(j=i-1;j<=i+1;j++)if(j>=1&&j<=NR)print line[j]}' input.txt",
            False,
        ),
    ]
    # 並行したテストのsandboxを回収しないよう、今回だけのownerを付ける。
    judge = ShellgeiJudge(repository)
    with solution_client(repository) as client:
        for command, accepted in cases:
            execution = asyncio.run(client.run_with_timeout(command, PROBLEM_ID))
            context = (command, execution)
            assert execution.status is ExecutionStatus.COMPLETED, context
            assert execution.exit_code == 0, context
            assert execution.stderr == "", context
            expected = JudgeVerdict.ACCEPTED if accepted else JudgeVerdict.WRONG_ANSWER
            assert judge.judge(execution, PROBLEM_ID).verdict is expected, context
