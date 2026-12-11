"""同じrepositoryの成功PRから、GitHubが識別した検査済みarchiveだけをmainへ引き継ぐ。"""

import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from typing import Any
import zipfile


def api(path: str) -> Any:
    """実行元repository内のGitHub記録を読み、APIエラーを呼び出し元へ伝える。"""
    return json.loads(
        subprocess.check_output(["gh", "api", endpoint(path)], timeout=60)
    )


def endpoint(path: str) -> str:
    """workflowのrepositoryを固定してAPIパスを構成する。"""
    return f"repos/{os.environ['GITHUB_REPOSITORY']}/{path}"


def eligible_changes(before: str, sha: str) -> bool:
    """単一マージの差分を検査し、CI・配備・検証環境の変更は通常buildへ戻す。"""
    if not all(re.fullmatch(r"[0-9a-f]{40}", s) for s in (before, sha)):
        return False
    parent = subprocess.check_output(
        ["git", "rev-parse", f"{sha}^1"], text=True
    ).strip()
    if parent != before:
        return False
    files = (
        subprocess.check_output(
            ["git", "diff", "--no-renames", "--name-only", "-z", before, sha]
        )
        .decode()
        .rstrip("\0")
        .split("\0")
    )
    return all(
        path
        and not path.startswith(
            (".github/", "ci/", "deploy/", "backend/tests/", "backend/soj_tools/")
        )
        and Path(path).name
        not in {"Dockerfile", ".dockerignore", ".gitattributes", ".gitmodules"}
        and path
        not in {
            "pyproject.toml",
            "poetry.lock",
            "frontend/package.json",
            "frontend/vite.config.ts",
            "frontend/eslint.config.js",
        }
        and not path.startswith(
            ("docker-compose", "backend/soj_shared/", "backend/soj_runner/")
        )
        for path in files
    )


def unique_pr_history(repo: str, branch: str, number: int) -> bool:
    """runのPR関連がmerge後に消えた場合、head名の全PRとbase変更履歴をGitHub側で照合する。"""
    owner, name = repo.split("/")
    query = """
      query($owner:String!, $repo:String!, $branch:String!, $number:Int!) {
        repository(owner:$owner, name:$repo) {
          pullRequests(headRefName:$branch, first:2) { nodes { number } }
          pullRequest(number:$number) {
            timelineItems(first:1, itemTypes:[BASE_REF_CHANGED_EVENT]) { nodes { __typename } }
          }
        }
      }
    """
    result = json.loads(
        subprocess.check_output(
            [
                "gh",
                "api",
                "graphql",
                "-f",
                "query=" + query,
                "-f",
                "owner=" + owner,
                "-f",
                "repo=" + name,
                "-f",
                "branch=" + branch,
                "-F",
                f"number={number}",
            ],
            timeout=60,
        )
    )["data"]["repository"]
    return (
        result["pullRequests"]["nodes"] == [{"number": number}]
        and result["pullRequest"]["timelineItems"]["nodes"] == []
    )


def candidate(repo: str, before: str, sha: str) -> dict[str, Any] | None:
    """最新の成功PR run、GitHub管理のjob・artifact ID、merge treeと両親を照合する。"""
    prs = [
        pr
        for pr in api(f"commits/{sha}/pulls")
        if pr.get("merged_at")
        and pr["merge_commit_sha"] == sha
        and pr["base"]["ref"] == "main"
        and pr["base"]["repo"]["full_name"] == repo
        and pr["head"]["repo"]["full_name"] == repo
    ]
    if len(prs) != 1:
        return None
    pr = prs[0]
    head = pr["head"]["sha"]
    if not re.fullmatch(r"[0-9a-f]{40}", head):
        return None
    missing_link = False
    for workflow in ("fastapi_ci.yaml", "react_ci.yaml", "supply_chain.yaml"):
        runs = api(
            f"actions/workflows/{workflow}/runs?event=pull_request&head_sha={head}&per_page=1"
        )["workflow_runs"]
        if not runs:
            return None
        run = runs[0]
        if (
            run["head_sha"] != head
            or run["head_branch"] != pr["head"]["ref"]
            or run["head_repository"]["full_name"] != repo
            or run["path"] != f".github/workflows/{workflow}"
            or run["event"] != "pull_request"
            or run["conclusion"] != "success"
            or run["status"] != "completed"
            or run["updated_at"] > pr["merged_at"]
        ):
            return None
        links = run["pull_requests"]
        if links:
            if (
                len(links) != 1
                or links[0]["number"] != pr["number"]
                or links[0]["base"]["ref"] != "main"
                or links[0]["head"]["sha"] != head
            ):
                return None
        else:
            missing_link = True
    if missing_link and not unique_pr_history(repo, pr["head"]["ref"], pr["number"]):
        return None
    rid = int(run["id"])
    # 再実行時は別attemptのjobやartifactを混ぜずに通常の全検査を行う。
    if run["run_attempt"] != 1:
        return None
    jobs = api(f"actions/runs/{rid}/attempts/1/jobs?per_page=100")["jobs"]
    pattern = rf"Verified runtime PR {int(pr['number'])} ([0-9a-f]{{40}}) ([1-9][0-9]*)"
    receipts = [
        m
        for j in jobs
        if j["conclusion"] == "success" and (m := re.fullmatch(pattern, j["name"]))
    ]
    if len(receipts) != 1:
        return None
    tested, aid = receipts[0].groups()
    commit = api(f"git/commits/{tested}")
    tree = subprocess.check_output(
        ["git", "rev-parse", f"{sha}^{{tree}}"], text=True
    ).strip()
    if commit["tree"]["sha"] != tree or [p["sha"] for p in commit["parents"]] != [
        before,
        head,
    ]:
        return None
    art = api(f"actions/artifacts/{aid}")
    if (
        str(art["id"]) != aid
        or art["name"] != "runtime-reports"
        or art["expired"]
        or not 0 < art["size_in_bytes"] <= 4 * 1024**3
        or art["workflow_run"]["id"] != rid
        or not re.fullmatch(r"sha256:[0-9a-f]{64}", art["digest"])
    ):
        return None
    return {
        "run_id": rid,
        "artifact_id": int(aid),
        "digest": art["digest"],
        "tested_commit": tested,
        "tree": tree,
    }


def extract_candidate(archive: Path, dest: Path, evidence: dict[str, Any]) -> None:
    """GitHubのdigestを検証し、固定名の2ファイルだけを取り出してbuild入力と照合する。"""
    with archive.open("rb") as stream:
        if (
            "sha256:" + hashlib.file_digest(stream, "sha256").hexdigest()
            != evidence["digest"]
        ):
            raise ValueError("artifact digest mismatch")
    with zipfile.ZipFile(archive) as z:
        for name, limit in (
            ("build-record.json", 1024**2),
            ("runtime.tar", 4 * 1024**3),
        ):
            if (
                z.namelist().count(name) != 1
                or not 0 < z.getinfo(name).file_size <= limit
            ):
                raise ValueError(f"unexpected archive member: {name}")
            with z.open(name) as src, (dest / name).open("xb") as out:
                shutil.copyfileobj(src, out)
    record = json.loads((dest / "build-record.json").read_text())
    if (
        record["source_commit"] != evidence["tested_commit"]
        or record["worktree_dirty"] is not False
        or record["frontend_build_inputs"] != frontend_inputs()
    ):
        raise ValueError("build record or frontend inputs differ")
    with (dest / "runtime.tar").open("rb") as stream:
        if (
            hashlib.file_digest(stream, "sha256").hexdigest()
            != record["files"]["runtime.tar"]
        ):
            raise ValueError("runtime archive hash mismatch")


def frontend_inputs() -> dict[str, str]:
    """frontendのbuild日と公開リンクを記録し、PRとmainで違う場合は再buildする。"""
    return {
        k: os.environ.get(k, "")
        for k in (
            "VITE_UPDATE_DATE",
            "VITE_X_URL",
            "VITE_GITHUB_REPO_URL",
            "VITE_GITHUB_AUTHOR_URL",
            "VITE_BLOG_URL",
            "VITE_MIXI2_URL",
        )
    }


def main() -> None:
    """読取専用で候補を準備し、候補不明・取得失敗の場合は後続の通常buildを選ぶ。"""
    sha = os.environ["GITHUB_SHA"]
    temp = Path(os.environ["RUNNER_TEMP"])
    if (
        os.environ["GITHUB_EVENT_NAME"] != "push"
        or os.environ["GITHUB_REF"] != "refs/heads/main"
    ):
        return
    try:
        before = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())["before"]
        if not eligible_changes(before, sha):
            print("Full verification: CI, deployment, or verification inputs changed.")
            return
        evidence = candidate(os.environ["GITHUB_REPOSITORY"], before, sha)
        if not evidence:
            print("Full verification: no matching tested merge tree and artifact.")
            return
        with tempfile.TemporaryDirectory(dir=temp) as work:
            dest = Path(work) / "candidate"
            dest.mkdir()
            archive = Path(work) / "reports.zip"
            with archive.open("wb") as out:
                subprocess.run(
                    [
                        "gh",
                        "api",
                        endpoint(f"actions/artifacts/{evidence['artifact_id']}/zip"),
                    ],
                    stdout=out,
                    check=True,
                    timeout=180,
                )
            extract_candidate(archive, dest, evidence)
            (dest / "promotion.json").write_text(json.dumps(evidence))
            dest.rename(temp / "reviewed-runtime")
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        subprocess.SubprocessError,
        zipfile.BadZipFile,
    ) as exc:
        print(f"Full verification: candidate unavailable ({type(exc).__name__}).")
        return
    with Path(os.environ["GITHUB_OUTPUT"]).open("a") as out:
        out.write("reused=true\n")
    print(
        f"Verified PR artifact {evidence['artifact_id']} from run {evidence['run_id']}."
    )


if __name__ == "__main__":
    if sys.argv[1:] == ["inputs"]:
        with Path(os.environ["GITHUB_ENV"]).open("a") as env:
            env.write(
                "SOJ_FRONTEND_BUILD_INPUTS="
                + json.dumps(frontend_inputs(), ensure_ascii=True)
                + "\n"
            )
    else:
        main()
