"""realpathの字句的正規化、別解・誤答・境界をrootless sandboxで検査する。"""

import asyncio
import posixpath
import shlex

from soj_backend.judge import JudgeVerdict, ShellgeiJudge
from tests.integration.solution_support import (
    SOLUTION_MARKS,
    solution_client,
    solution_repository,
)
from soj_shared.models.execution import ExecutionStatus

pytestmark = SOLUTION_MARKS
PROBLEM_ID = "PRACTICE-realpath-01"


def test_realpath_solutions_mistakes_and_boundaries_in_real_sandboxes() -> None:
    """パス全体の正規化と、順序・重複・スペース・実体を調べない挙動を確認する。"""
    repository = solution_repository()
    record = repository.require(PROBLEM_ID)
    reference = record.definition.reference_solution
    alternative = 'awk -F/ \'{n=0;for(i=1;i<=NF;i++){if($i==""||$i==".")continue;if($i==".."){if(n)n--}else a[++n]=$i}printf "/";for(i=1;i<=n;i++)printf "%s%s",a[i],i<n?"/":"\\n";if(!n)print ""}\' input.txt'
    cases = [
        ("reference", reference, JudgeVerdict.ACCEPTED),
        ("awk_alternative", alternative, JudgeVerdict.ACCEPTED),
        ("unchanged", "cat input.txt", JudgeVerdict.WRONG_ANSWER),
        (
            "collapse_slashes_only",
            "sed -E 's:/+:/:g' input.txt",
            JudgeVerdict.WRONG_ANSWER,
        ),
        ("delete_all_dots", r"sed 's/\.//g' input.txt", JudgeVerdict.WRONG_ANSWER),
        (
            "basename_only",
            'while IFS= read -r p; do basename -- "$p"; done < input.txt',
            JudgeVerdict.WRONG_ANSWER,
        ),
        ("split_spaces", "realpath -ms -- $(cat input.txt)", JudgeVerdict.WRONG_ANSWER),
        ("sort_unique", reference + " | sort -u", JudgeVerdict.WRONG_ANSWER),
        (
            "require_existing",
            reference.replace("-ms", "-es"),
            JudgeVerdict.EXECUTION_FAILURE,
        ),
    ]
    judge = ShellgeiJudge(repository)
    with solution_client(repository) as client:
        for label, command, verdict in cases:
            execution = asyncio.run(client.run_with_timeout(command, PROBLEM_ID))
            context = (label, command, execution)
            assert execution.status is ExecutionStatus.COMPLETED, context
            assert not execution.timed_out and not execution.truncated, context
            assert judge.judge(execution, PROBLEM_ID).verdict is verdict, context
            if verdict is JudgeVerdict.ACCEPTED:
                assert execution.exit_code == 0 and execution.stderr == "", context
                assert execution.stdout == record.expected_output, context
        boundaries = [
            "",
            "/\n/../../\n",
            "/data/release notes/../team notes/result.txt",
            "/a//b/./\n",
            "/a..b/.../file.v1\n",
            "/a/./b\n/a/b\n",
            "/data/-n/./name\n",
        ]
        for fixture in boundaries:
            expected = "".join(
                posixpath.normpath(p) + "\n" for p in fixture.splitlines()
            )
            for solution in (reference, alternative):
                command = f"printf %s {shlex.quote(fixture)} > input.txt; {solution}"
                execution = asyncio.run(client.run_with_timeout(command, PROBLEM_ID))
                context = (fixture, solution, execution)
                assert execution.status is ExecutionStatus.COMPLETED, context
                assert execution.exit_code == 0 and execution.stderr == "", context
                assert execution.stdout == expected, context
        for solution, expected in [
            (reference, "/work/answer.txt\n"),
            (reference.replace("-ms", "-m"), "/answer.txt\n"),
        ]:
            # 各提出で作る専用symlinkにより、字句処理と実体解決の違いを区別する。
            command = (
                "ln -s /tmp /work/alias; "
                "printf '%s\\n' /work/alias/../answer.txt > input.txt; " + solution
            )
            execution = asyncio.run(client.run_with_timeout(command, PROBLEM_ID))
            assert execution.status is ExecutionStatus.COMPLETED, execution
            assert execution.exit_code == 0 and execution.stderr == "", execution
            assert execution.stdout == expected, execution
