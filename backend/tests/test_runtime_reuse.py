"""PRの検査証跡、artifact改変、通常経路への切り替えを検証する。"""

import hashlib
import json
from pathlib import Path
import subprocess
from typing import Any
import zipfile

import pytest

from ci import reuse_runtime as reuse


def test_only_recorded_tree_head_and_artifact_can_be_reused(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """GitHubの三つのCI、完了ジョブ、両親・tree・artifactの取り違えを検出する。"""
    repo, base, head, tested, merged, tree = (
        "org/soj",
        "a" * 40,
        "b" * 40,
        "c" * 40,
        "d" * 40,
        "e" * 40,
    )
    pr: dict[str, Any] = {
        "number": 4,
        "merged_at": "2026-12-11T02:00:00Z",
        "merge_commit_sha": merged,
        "base": {"ref": "main", "repo": {"full_name": repo}},
        "head": {"sha": head, "ref": "feature", "repo": {"full_name": repo}},
    }
    jobs = [{"conclusion": "success", "name": f"Verified runtime PR 4 {tested} 32"}]
    commit: dict[str, Any] = {
        "parents": [{"sha": base}, {"sha": head}],
        "tree": {"sha": tree},
    }
    artifact: dict[str, Any] = {
        "id": 32,
        "name": "runtime-reports",
        "expired": False,
        "size_in_bytes": 1024,
        "workflow_run": {"id": 1},
        "digest": "sha256:" + "0" * 64,
    }
    responses: dict[str, Any] = {
        f"commits/{merged}/pulls": [pr],
        "actions/runs/1/attempts/1/jobs?per_page=100": {"jobs": jobs},
        f"git/commits/{tested}": commit,
        "actions/artifacts/32": artifact,
    }
    for wf in ("fastapi_ci.yaml", "react_ci.yaml", "supply_chain.yaml"):
        responses[
            f"actions/workflows/{wf}/runs?event=pull_request&head_sha={head}&per_page=1"
        ] = {
            "workflow_runs": [
                {
                    "id": 1,
                    "head_sha": head,
                    "head_branch": "feature",
                    "pull_requests": [
                        {"number": 4, "base": {"ref": "main"}, "head": {"sha": head}}
                    ],
                    "head_repository": {"full_name": repo},
                    "path": ".github/workflows/" + wf,
                    "event": "pull_request",
                    "conclusion": "success",
                    "status": "completed",
                    "run_attempt": 1,
                    "updated_at": "2026-12-11T01:59:00Z",
                }
            ]
        }
    monkeypatch.setattr(reuse, "api", responses.__getitem__)
    monkeypatch.setattr(subprocess, "check_output", lambda *a, **kw: tree)
    result = reuse.candidate(repo, base, merged)
    assert result is not None and result["artifact_id"] == 32
    for obj, key, bad in (
        (pr["head"]["repo"], "full_name", "other/fork"),
        (artifact, "expired", True),
        (artifact["workflow_run"], "id", 99),
        (jobs[0], "conclusion", "skipped"),
        (commit["tree"], "sha", base),
        (commit, "parents", [{"sha": head}, {"sha": base}]),
    ):
        with monkeypatch.context() as change:
            change.setitem(obj, key, bad)
            assert reuse.candidate(repo, base, merged) is None

    supply_run = responses[
        f"actions/workflows/supply_chain.yaml/runs?event=pull_request&head_sha={head}&per_page=1"
    ]["workflow_runs"][0]
    # merge後の関連配列が空なら一意な履歴だけを許可し、明示的不一致は救済しない。
    supply_run["pull_requests"] = []
    monkeypatch.setattr(reuse, "unique_pr_history", lambda *args: False)
    assert reuse.candidate(repo, base, merged) is None
    monkeypatch.setattr(reuse, "unique_pr_history", lambda *args: True)
    assert reuse.candidate(repo, base, merged) is not None
    supply_run["pull_requests"] = [
        {"number": 999, "base": {"ref": "main"}, "head": {"sha": head}}
    ]
    assert reuse.candidate(repo, base, merged) is None


def test_archive_and_build_inputs_are_verified(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """正しいarchiveだけを取り出し、外部digestの不一致とbuild日変更を拒否する。"""
    payload = b"test image bytes"
    monkeypatch.setenv("VITE_UPDATE_DATE", "2026-12-11")
    rec = {
        "source_commit": "a" * 40,
        "worktree_dirty": False,
        "frontend_build_inputs": reuse.frontend_inputs(),
        "files": {"runtime.tar": hashlib.sha256(payload).hexdigest()},
    }
    artifact = tmp_path / "reports.zip"
    with zipfile.ZipFile(artifact, "w") as z:
        z.writestr("build-record.json", json.dumps(rec))
        z.writestr("runtime.tar", payload)
    ev = {
        "tested_commit": rec["source_commit"],
        "digest": "sha256:" + hashlib.sha256(artifact.read_bytes()).hexdigest(),
    }
    dest = tmp_path / "ok"
    dest.mkdir()
    reuse.extract_candidate(artifact, dest, ev)
    assert (dest / "runtime.tar").read_bytes() == payload
    with pytest.raises(ValueError, match="digest mismatch"):
        reuse.extract_candidate(
            artifact, tmp_path, {**ev, "digest": "sha256:" + "b" * 64}
        )
    monkeypatch.setenv("VITE_UPDATE_DATE", "2026-12-12")
    with pytest.raises(ValueError, match="inputs differ"):
        reuse.extract_candidate(artifact, tmp_path, ev)


@pytest.mark.parametrize(
    ("path", "allowed"),
    [
        ("problems/v3/item.yaml", True),
        (".github/workflows/deploy.yaml", False),
        ("ci/deploy.py", False),
        ("deploy/production.py", False),
        ("backend/Dockerfile", False),
        ("backend/tests/test_ci_policy.py", False),
    ],
)
def test_changes_fall_back_for_verification_inputs(
    path: str, allowed: bool, monkeypatch: pytest.MonkeyPatch
) -> None:
    """CI・配備手順の変更と複数pushは必ず通常の全検査に戻す。"""
    base, sha = "a" * 40, "b" * 40
    monkeypatch.setattr(
        subprocess,
        "check_output",
        lambda cmd, **kw: base if cmd[1] == "rev-parse" else path.encode() + b"\0",
    )
    assert reuse.eligible_changes(base, sha) is allowed
    assert not reuse.eligible_changes("d" * 40, sha)
