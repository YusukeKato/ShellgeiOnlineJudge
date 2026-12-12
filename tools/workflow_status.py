"""一度の照会で対象SHAと最新試行を表示する。マージや再実行は行わない。"""

from typing import Any

from ci.deploy import DEPLOY_RECORD_STEP, WORKFLOWS, api

REPO = "YusukeKato/ShellgeiOnlineJudge"
BASE = f"repos/{REPO}"


def latest_runs(
    runs: list[dict[str, Any]], sha: str, event: str
) -> dict[str, dict[str, Any]]:
    """異なるSHA・イベント・リポジトリの結果、過去の成功を採用しない。"""
    result: dict[str, dict[str, Any]] = {}
    for run in sorted(runs, key=lambda r: (r["id"], r["run_attempt"])):
        if (
            run["head_sha"] != sha
            or run["event"] != event
            or (run.get("head_repository") or {}).get("full_name") != REPO
            or (event == "push" and run["head_branch"] != "main")
        ):
            continue
        result[run["path"]] = run
    return result


def status(pr: int | None) -> int:
    """ログを取得せず、未完了・失敗・未配備を非ゼロで返す。PRの署名はmainのみ。"""
    workflows: tuple[str, ...]
    if pr is None:
        sha = api(f"{BASE}/git/ref/heads/main")["object"]["sha"]
        event = "push"
        workflows = (*WORKFLOWS, "deploy.yaml")
    else:
        sha = api(f"{BASE}/pulls/{pr}")["head"]["sha"]
        event = "pull_request"
        workflows = WORKFLOWS
        print("Attest reviewed main artifacts は main push 専用です。")
    print(sha)
    runs = latest_runs(
        api(f"{BASE}/actions/runs?event={event}&head_sha={sha}&per_page=100")[
            "workflow_runs"
        ],
        sha,
        event,
    )
    complete = True
    for name in workflows:
        run = runs.get(f".github/workflows/{name}")
        if not run:
            print(name, "missing")
            complete = False
            continue
        print(
            name,
            run["id"],
            run["run_attempt"],
            run["status"],
            run["conclusion"],
            run["html_url"],
        )
        if run["status"] != "completed" or run["conclusion"] != "success":
            complete = False
        elif name == "deploy.yaml":
            jobs = api(
                f"{BASE}/actions/runs/{run['id']}/attempts/{run['run_attempt']}/jobs"
            )["jobs"]
            deployed = any(
                job["name"] == "deploy"
                and job["conclusion"] == "success"
                and any(
                    s["name"] == DEPLOY_RECORD_STEP and s["conclusion"] == "success"
                    for s in job["steps"]
                )
                for job in jobs
            )
            print(
                "production update confirmed"
                if deployed
                else "no confirmed production update"
            )
            complete &= deployed
    return int(not complete)
