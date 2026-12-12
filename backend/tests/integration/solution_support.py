"""個別解答テストの実行条件と、テストごとの専用プールの寿命を一箇所で管理する。"""

import os
from collections.abc import Iterator
from contextlib import contextmanager
from functools import cache
from pathlib import Path
from uuid import uuid4

import pytest

from soj_runner.container_manager import ContainerManager
from soj_runner.run_shellgei import ShellgeiDockerClient
from soj_shared.problem_repository import ProblemRepository, build_problem_repository

SOLUTION_MARKS = [
    pytest.mark.docker,
    pytest.mark.skipif(
        os.getenv("SOJ_RUN_DOCKER_TESTS") != "1",
        reason="rootless Docker 検査の明示指定が必要",
    ),
]


@cache
def solution_repository() -> ProblemRepository:
    """不変の問題定義だけをプロセス内で再利用する。実行状態は共有しない。"""
    root = Path(__file__).resolve().parents[3] / "problems"
    return build_problem_repository(
        root / "v3", root / "image", root / "v3/manifest.json"
    )


@contextmanager
def solution_client(repository: ProblemRepository) -> Iterator[ShellgeiDockerClient]:
    """明示的に有効化した検査だけを実行し、初期化や破棄の失敗時にも後処理を試みる。"""
    if os.getenv("SOJ_RUN_DOCKER_TESTS") != "1" or not os.getenv("DOCKER_HOST"):
        raise RuntimeError("explicit Docker opt-in and DOCKER_HOST required")
    manager = ContainerManager(pool_size=1, owner_id=f"soj-solution-{uuid4().hex}")
    client = ShellgeiDockerClient(
        container_manager=manager, max_concurrent=1, problem_repository=repository
    )
    try:
        manager.initialize_pool()
        yield client
    finally:
        try:
            manager.shutdown_pool()
        finally:
            client.close()
