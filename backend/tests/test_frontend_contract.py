"""画面の検証関数と同じ JSON を Python の公開型でも照合する。"""

import json
from pathlib import Path

from soj_backend.models.public_api import PublicApiErrorV3, SubmitSolutionResponseV3


def test_frontend_submission_examples_match_public_models() -> None:
    """公開成功・エラー応答の必須項目、入れ子、列挙値が画面のサンプルと一致する。"""
    root = Path(__file__).resolve().parents[2]
    examples = json.loads(
        (root / "frontend/src/api/submission.fixture.json").read_text()
    )
    response = SubmitSolutionResponseV3.model_validate_json(
        json.dumps(examples["response"])
    )
    error = PublicApiErrorV3.model_validate_json(json.dumps(examples["error"]))
    assert response.model_dump(mode="json") == examples["response"]
    assert error.model_dump(mode="json") == examples["error"]
