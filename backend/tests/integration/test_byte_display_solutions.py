"""UTF-8のbyte表示で、別解と重複・文字単位・書式の誤解を実sandboxで区別する。"""

import asyncio

from soj_backend.judge import JudgeVerdict, ShellgeiJudge
from tests.integration.solution_support import (
    SOLUTION_MARKS,
    solution_client,
    solution_repository,
)
from soj_shared.models.execution import ExecutionStatus


pytestmark = SOLUTION_MARKS
PROBLEM_ID = "PRACTICE-od-01"


def test_byte_display_solutions_and_common_mistakes_in_real_sandboxes() -> None:
    # 参照解・10進byte経由の別解を受理し、正常終了する6種類の誤答を拒否する。
    repository = solution_repository()
    cases = [
        (
            "reference",
            repository.require(PROBLEM_ID).definition.reference_solution,
            True,
        ),
        (
            "decimal-bytes",
            "od -An -v -tu1 -w1 input.txt | awk '{printf \"%02x\\n\",$1}'",
            True,
        ),
        ("compressed-duplicates", "od -An -tx1 -w1 input.txt | tr -d ' '", False),
        (
            "removed-spaces",
            "tr -d ' ' < input.txt | od -An -v -tx1 -w1 | tr -d ' '",
            False,
        ),
        (
            "unicode-scalars",
            'while IFS= read -r -n1 character; do if [ -n "$character" ]; then '
            "printf '%02x\\n' \"'$character\"; else printf '0a\\n'; fi; done < input.txt",
            False,
        ),
        (
            "removed-newlines",
            "tr -d '\\n' < input.txt | od -An -v -tx1 -w1 | tr -d ' '",
            False,
        ),
        (
            "uppercase-hex",
            "od -An -v -tx1 -w1 input.txt | tr -d ' ' | tr 'a-f' 'A-F'",
            False,
        ),
        ("included-addresses", "od -v -tx1 -w1 input.txt | tr -d ' '", False),
    ]
    # この検査専用のownerに限定し、並行テストのsandboxを回収しない。
    judge = ShellgeiJudge(repository)
    with solution_client(repository) as client:
        for case_name, command, accepted in cases:
            execution = asyncio.run(client.run_with_timeout(command, PROBLEM_ID))
            context = (case_name, command, execution)
            assert execution.status is ExecutionStatus.COMPLETED, context
            assert execution.exit_code == 0, context
            assert execution.stderr == "", context
            expected = JudgeVerdict.ACCEPTED if accepted else JudgeVerdict.WRONG_ANSWER
            assert judge.judge(execution, PROBLEM_ID).verdict is expected, context
