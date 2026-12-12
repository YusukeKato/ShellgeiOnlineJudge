"""SOJ の保守入口。リポジトリ直下で poetry run python tools/soj.py を使う。"""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "backend")]


def changed_paths() -> list[str]:
    """main分岐点からの差分と未追跡ファイルを合わせる。取得失敗時は全検査。"""
    try:
        paths: list[str] = []
        for command in (
            [
                "diff",
                "--name-only",
                "--no-renames",
                "-z",
                "--merge-base",
                "origin/main",
            ],
            ["ls-files", "-z", "--others", "--exclude-standard"],
        ):
            data = subprocess.check_output(["git", *command])
            paths.extend(os.fsdecode(p) for p in data.split(b"\0") if p)
        return paths
    except subprocess.CalledProcessError:
        return []


def check_plan(paths: list[str]) -> tuple[bool, bool]:
    """限定できるときだけ Python・frontend の片方に絞り、共通部と未知の変更は両方検査。"""
    if paths and all(
        p.startswith("frontend/src/") and not p.startswith("frontend/src/api/")
        for p in paths
    ):
        return False, True
    if paths and all(
        p.startswith(("problems/", "backend/tests/problem_cases/")) for p in paths
    ):
        return True, False
    return True, True


def check(changed: bool) -> None:
    """最初の失敗で止める。Dockerを暗黙に起動せず、統合検査は別途明示して行う。"""
    python, frontend = check_plan(changed_paths() if changed else [])
    if python:
        for args in (
            ["ruff", "check", "."],
            ["ruff", "format", "--check", "."],
            ["mypy", "."],
            ["pytest", "-m", "not docker"],
        ):
            subprocess.run([sys.executable, "-m", *args], check=True)
    if frontend:
        for task in ("format:check", "lint", "typecheck", "test", "build"):
            subprocess.run(["yarn", task], cwd=ROOT / "frontend", check=True)
    print("Docker・統合検査は別途実施してください。docs/DEVELOPMENT.md を参照。")


def main() -> int:
    """指定した保守操作だけを実行し、検証失敗を終了コードに反映する。"""
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("version", help="製品の正本バージョン")
    sub.add_parser("check", help="Docker不要の基本検査").add_argument(
        "--changed", action="store_true"
    )
    sub.add_parser("status", help="CI と配備を一度照合").add_argument("--pr", type=int)
    deps = sub.add_parser("dependencies", help="OSパッケージの固定と整合性")
    deps.add_argument("action", choices=["check"])
    deps.add_argument("--alpine", action="store_true", help="公式の配布一覧にも照合")
    problems = sub.add_parser("problems", help="解答を実行せずにカタログを管理")
    actions = problems.add_subparsers(dest="action", required=True)
    actions.add_parser("check")
    actions.add_parser("find").add_argument(
        "query", help="問題ID・題名・回答例・設計記録を検索"
    )
    actions.add_parser("sync", help="manifestを更新").add_argument(
        "--new", help="指定した新規テキスト問題の白画像も作成"
    )
    args = parser.parse_args()
    os.chdir(ROOT)
    if args.command == "version":
        print(
            json.loads(Path("backend/soj_shared/version.json").read_text())["version"]
        )
    elif args.command == "check":
        check(args.changed)
    elif args.command == "dependencies":
        from ci.packages import check_dependencies

        return check_dependencies(args.alpine)
    elif args.command == "status":
        from tools.workflow_status import status

        return status(args.pr)
    else:
        from soj_tools.problem_manifest import maintain

        maintain(
            ROOT, args.action, getattr(args, "new", None), getattr(args, "query", None)
        )
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
    except (ValueError, OSError, RuntimeError) as error:
        sys.exit(str(error))
