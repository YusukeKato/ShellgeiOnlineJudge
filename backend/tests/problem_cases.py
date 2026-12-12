"""問題ID別の追加ケース。読込・検証では解答を一切実行しない。"""

from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field
from soj_shared.problem_schema import load_yaml_mapping

CASES = Path(__file__).parent / "problem_cases"


class SolutionCase(BaseModel):
    """公開入力での別解・誤答と、追加境界の準備・独立に求めた出力。"""

    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)
    alternative: str = Field(min_length=1)
    mistake: str = Field(min_length=1)
    setup: str = Field(min_length=1)
    expected: str


class ProblemCases(BaseModel):
    """ファイルごとに少なくとも一組の検証を必須にする。"""

    model_config = ConfigDict(extra="forbid", strict=True)
    cases: list[SolutionCase] = Field(min_length=1)


def load_cases(path: Path) -> list[SolutionCase]:
    """空リストやキーの誤りを検査収集時に拒否し、ファイル名を診断に含める。"""
    try:
        data = load_yaml_mapping(path.read_text(encoding="utf-8"), source=str(path))
        cases = ProblemCases.model_validate(data).cases
        if any(c.alternative == c.mistake for c in cases):
            raise ValueError("missing case or indistinguishable commands")
        return cases
    except ValueError as error:
        raise ValueError(f"{path}: {error}") from error
