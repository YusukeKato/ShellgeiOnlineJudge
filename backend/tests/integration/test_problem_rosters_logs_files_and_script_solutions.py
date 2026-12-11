"""テキスト問題の回答例・別解と典型的な誤答を実sandboxで判定する。"""

import asyncio
import os
from uuid import uuid4

import pytest

from soj_backend.judge import JudgeVerdict, ShellgeiJudge
from soj_runner.container_manager import ContainerManager
from soj_runner.run_shellgei import ShellgeiDockerClient
from soj_shared.models.execution import ExecutionStatus
from soj_shared.problem_repository import build_problem_repository
from tests.test_rosters_logs_files_and_script import PROBLEMS

pytestmark = [
    pytest.mark.docker,
    pytest.mark.skipif(
        os.getenv("SOJ_RUN_DOCKER_TESTS") != "1",
        reason="rootless Docker検査の明示指定が必要",
    ),
]


@pytest.mark.parametrize(
    ("problem_id", "alternative", "mistake", "setup", "expected"),
    [
        (
            "STANDARD-00000077",
            'awk \'sub(/\\\\$/,""){s=s $0; next} {print ++n, s $0; s=""}\' input.txt',
            "nl -w1 -s' ' input.txt",
            "printf %s 'A \\\nB\nC\\D\n' > input.txt",
            "1 A B\n2 C\\D\n",
        ),
        (
            "PRACTICE-truncate-01",
            "while IFS= read -r label; do\n  printf '%s\\0\\0\\0\\0' \"$label\" | head -c 4 | basenc --base16\ndone < input.txt",
            "while IFS= read -r label; do printf '%-4.4s' \"$label\" | basenc --base16; done < input.txt",
            "printf %s '\n A \n' > input.txt",
            "00000000\n20412000\n",
        ),
        (
            "STANDARD-00000078",
            'awk \'{\n  for (i=length($0); i>0; i--) {\n    c=substr($0,i,1)\n    printf "%s", (c=="<" ? ">" : c==">" ? "<" : c)\n  }\n  print ""\n}\' input.txt',
            "rev input.txt",
            "printf %s '<\n^\nv\n' > input.txt",
            ">\n^\nv\n",
        ),
        (
            "PRACTICE-diff-01",
            "set -o pipefail\n{ diff input.txt revised.txt || [ \"$?\" -eq 1 ]; } |\n  sed -n -e 's/^< /- /p' -e 's/^> /+ /p'",
            "diff --old-line-format='- %L' --new-line-format='' --unchanged-line-format='' input.txt revised.txt || [ \"$?\" -eq 1 ]",
            "printf %s '' > input.txt && printf %s 'Solo\n' > revised.txt",
            "+ Solo\n",
        ),
        (
            "STANDARD-00000079",
            'paste input.txt mask.txt |\n  awk \'{\n    for (i = 1; i <= length($2); i++)\n      if (substr($2, i, 1) == "#") printf "%s", substr($1, i, 1)\n  } END {print ""}\'',
            "tr -d '\\n' < input.txt",
            "printf %s 'AB\n' > input.txt && printf %s '..\n' > mask.txt",
            "\n",
        ),
        (
            "PRACTICE-grep-05",
            "awk 'FILENAME == ARGV[1] {wanted[$0] = 1; next} $0 in wanted' picks.txt input.txt",
            'grep -Ff picks.txt input.txt || [ "$?" -eq 1 ]',
            "printf %s '001\n1\n001\n' > input.txt && printf %s '001\n' > picks.txt",
            "001\n001\n",
        ),
        (
            "STANDARD-00000080",
            'awk \'\n  NR == 1 { w = $1; next }\n  { gsub(/ /, ""); s = s $0 }\n  END {\n    gsub(/0/, ".", s)\n    gsub(/1/, "#", s)\n    for (i = 1; i <= length(s); i += w)\n      print substr(s, i, w)\n  }\n\' input.txt',
            "tail -n +2 input.txt | tr -d ' ' | tr 01 '.#'",
            "printf %s '1\n10' > input.txt",
            "#\n.\n",
        ),
        (
            "PRACTICE-xargs-01",
            "grep -oE '\"[^\"]*\"|[a-z]+' input.txt | tr -d '\"' | sed 's/.*/[&]/'",
            "tr ' ' '\\n' < input.txt",
            'printf %s \'"" " " ""\n\' > input.txt',
            "[]\n[ ]\n[]\n",
        ),
        (
            "STANDARD-00000081",
            "awk 'NR==1{s=$0;next} {s=substr(s,1,$1) $2 substr(s,$1+length($2)+1)} END{print s}' input.txt",
            "head -n1 input.txt",
            "printf %s 'ABCD\n0 ....\n2 EF\n' > input.txt",
            "..EF\n",
        ),
        (
            "STANDARD-00000082",
            "while IFS= read -r id; do\n  printf '%s' \"$id\" | basenc --base16 -d | base64 -w0 | tr -- '+/' '-_' | tr -d '='\n  printf '\\n'\ndone < input.txt",
            'while IFS= read -r id; do printf %s "$id" | basenc --base16 -d | base64 -w0; echo; done < input.txt',
            "printf %s '000A\nFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF\n' > input.txt",
            "AAo\n_________________________________________________________________________________w\n",
        ),
        (
            "PRACTICE-realpath-02",
            'awk \'{n=split("/book/ja/guide",b,"/"); m=split($0,a,"/"); if($0=="/")m=1; i=2; while(i<=n && i<=m && a[i]==b[i])i++; s=""; for(j=i;j<=n;j++)s=s "../"; for(j=i;j<=m;j++)s=s a[j] "/"; sub(/\\/$/,"",s); print s=="" ? "." : s}\' input.txt',
            'while IFS= read -r p; do basename -- "$p"; done < input.txt',
            "printf %s '/\n/book/ja/guide\n' > input.txt",
            "../../..\n.\n",
        ),
        (
            "PRACTICE-uniq-03",
            "awk 'NR == 1 || $2 != prev {print} {prev = $2}' input.txt",
            "uniq input.txt",
            r"printf '09:00 RUN\n09:01 RUN\n09:02 RUN\n' > input.txt",
            "09:00 RUN\n",
        ),
        (
            "PRACTICE-uniq-03",
            "awk 'NR == 1 || $2 != prev {print} {prev = $2}' input.txt",
            "awk '!seen[$2]++' input.txt",
            r"printf '09:00 RUN\n09:01 STOP\n09:02 RUN\n' > input.txt",
            "09:00 RUN\n09:01 STOP\n09:02 RUN\n",
        ),
        (
            "STANDARD-00000084",
            """awk '{s=""; for(i=1;i<=length($0);i++){
                c=substr($0,i,1)
                if(c=="#") s=substr(s,1,length(s)-1); else s=s c
            } print s}' input.txt""",
            "tr -d '#' < input.txt",
            r"printf '###\n\nA #B\nz##x\nA\nA\n' > input.txt",
            "\n\nAB\nx\nA\nA\n",
        ),
        (
            "STANDARD-00000083",
            "awk '{a[$1]=$2; if(NR==1||$1<lo)lo=$1; if(NR==1||$1>hi)hi=$1} END {for(t=lo;t<=hi;t++){if(t in a){l=t;r=t+1;while(r<=hi && !(r in a))r++; print t,a[t]} else print t,(a[l]*(r-t)+a[r]*(t-l))/(r-l)}}' input.txt",
            "sort -k1,1n input.txt",
            "printf %s '3 0\n0 9\n' > input.txt",
            "0 9\n1 6\n2 3\n3 0\n",
        ),
        (
            "PRACTICE-date-01",
            "xargs -I@ date -u -d @ '+%G-W%V-%u' < input.txt",
            "date -u -f input.txt '+%Y-W%V-%u'",
            r"printf '2024-02-29\n2016-01-03\n2024-02-29\n' > input.txt",
            "2024-W09-4\n2015-W53-7\n2024-W09-4\n",
        ),
        (
            "PRACTICE-numfmt-01",
            "awk '/Ki$/ {print ($0+0)*1024; next} /K$/ {print ($0+0)*1000; next} {print $0+0}' input.txt",
            "awk '/Ki?$/ {print ($0+0)*1024; next} {print $0+0}' input.txt",
            ": > input.txt",
            "",
        ),
        (
            "STANDARD-00000076",
            "awk 'FILENAME==ARGV[1] {b[++n]=$0; next} {print; print b[n--]}' backs.txt input.txt",
            r"paste -d '\n' input.txt backs.txt",
            ": > input.txt && : > backs.txt",
            "",
        ),
        (
            "PRACTICE-umask-01",
            "read -r mask < input.txt && printf 'memo.txt %03o\\narchive %03o\\n' "
            '"$((0666 & ~8#$mask))" "$((0777 & ~8#$mask))"',
            "read -r mask < input.txt && printf 'memo.txt %03o\\narchive %03o\\n' "
            '"$((0666 - 8#$mask))" "$((0777 - 8#$mask))"',
            "echo 777 > input.txt",
            "memo.txt 000\narchive 000\n",
        ),
        (
            "PRACTICE-wc-04",
            "expand -t 8 input.txt | awk '{if (length > w) w=length} END {print w+0}'",
            "awk 'length > w {w=length} END {print w+0}' input.txt",
            ": > input.txt",
            "0\n",
        ),
        (
            "PRACTICE-cat-05",
            "awk 'length($0) || !empty {print} {empty = (length($0) == 0)}' input.txt",
            "uniq input.txt",
            r"printf '\n\nA\n \n\n\nB\n\n\n' > input.txt",
            "\nA\n \n\nB\n\n",
        ),
        (
            "STANDARD-00000075",
            "awk -F- '{for (p=$1; p<=$2; p++) print p}' input.txt",
            "tr '-' ' ' < input.txt | xargs -n 2 seq | sort -nu",
            r"printf '5-5\n4-6\n' > input.txt",
            "5\n4\n5\n6\n",
        ),
        (
            "PRACTICE-comm-01",
            "awk 'FILENAME==ARGV[1]{seen[$0]=1;next} $0 in seen' second.txt input.txt | sort -u",
            "comm -12 <(sort input.txt) <(sort second.txt)",
            ": > second.txt",
            "",
        ),
        (
            "STANDARD-00000073",
            """awk '{for(i=1;i<=NF;i++)printf "%c",strtonum("0x"$i)}' input.txt | sed -n 's/^WARN //p'""",
            r"tr -d ' \n' < input.txt | basenc --base16 -d | sed -n 's/.*WARN //p'",
            r"printf '57 41\n52 4E 20 20 78 0A\n' > input.txt",
            " x\n",
        ),
        (
            "PRACTICE-test-01",
            ': > data/empty.txt; while IFS= read -r f || [ -n "$f" ]; do '
            'if n=$(stat -c %s -- "$f" 2>/dev/null); then case "$n" in 0) s=EMPTY;; *) s=DATA;; esac; '
            'else s=MISSING; fi; printf \'%s %s\\n\' "$f" "$s"; done < input.txt',
            "sed 's/$/ DATA/' input.txt",
            "printf 'data/blank note.txt' > input.txt",
            "data/blank note.txt DATA\n",
        ),
        (
            "STANDARD-00000074",
            "LC_ALL=C awk '/^@@ / {print n+0, substr($0,4)} {n+=length($0)+1}' input.txt",
            "grep -n '^@@ ' input.txt | sed 's/:@@ / /'",
            r"printf '猫\n\n@@ A\n@@ A\n' > input.txt",
            "5 A\n10 A\n",
        ),
    ],
)
def test_public_and_boundary(
    problem_id: str, alternative: str, mistake: str, setup: str, expected: str
) -> None:
    """公開例を両解法で採点し、重複・警告位置・欠落・行番号・権限の誤解と追加境界を確認する。"""
    repo = build_problem_repository(
        PROBLEMS / "v3", PROBLEMS / "image", PROBLEMS / "v3/manifest.json"
    )
    record = repo.require(problem_id)
    manager = ContainerManager(pool_size=1, owner_id=f"soj-problem-{uuid4().hex}")
    client = ShellgeiDockerClient(
        container_manager=manager, max_concurrent=1, problem_repository=repo
    )
    judge = ShellgeiJudge(repo)
    try:
        manager.initialize_pool()
        for command in (record.definition.reference_solution, alternative, mistake):
            result = asyncio.run(client.run_with_timeout(command, problem_id))
            assert result.status is ExecutionStatus.COMPLETED
            assert result.exit_code == 0 and result.stderr == ""
            assert not result.timed_out and not result.truncated
            if command == mistake:
                assert (
                    judge.judge(result, problem_id).verdict is JudgeVerdict.WRONG_ANSWER
                )
                continue
            assert result.stdout == record.expected_output
            assert judge.judge(result, problem_id).verdict is JudgeVerdict.ACCEPTED
            boundary = asyncio.run(
                client.run_with_timeout(setup + "; " + command, problem_id)
            )
            assert boundary.status is ExecutionStatus.COMPLETED
            assert boundary.exit_code == 0 and boundary.stderr == ""
            assert not boundary.timed_out and not boundary.truncated
            assert boundary.stdout == expected
    finally:
        try:
            manager.shutdown_pool()
        finally:
            client.close()
