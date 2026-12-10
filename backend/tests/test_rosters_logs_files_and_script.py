"""公開入力から、シェルの回答例とは独立に想定出力を求める。"""

from datetime import date
from fractions import Fraction
from pathlib import Path

from soj_shared.problem_repository import build_problem_repository

PROBLEMS = Path(__file__).resolve().parents[2] / "problems"


def test_public_problem_outputs() -> None:
    """集合積、復号したログ、ファイルサイズ、見出しのバイト位置を公開fixtureと照合する。"""
    repo = build_problem_repository(
        PROBLEMS / "v3", PROBLEMS / "image", PROBLEMS / "v3/manifest.json"
    )
    roster = repo.require("PRACTICE-comm-01")
    second = dict(roster.fixtures)["second.txt"]
    for statement in (roster.definition.statement.ja, roster.definition.statement.en):
        assert second in statement
    names = set(roster.input_text.splitlines()).intersection(second.splitlines())
    assert roster.expected_output == "".join(name + "\n" for name in sorted(names))

    warnings = repo.require("STANDARD-00000073")
    log = bytes.fromhex(warnings.input_text).decode("ascii")
    messages = [line[5:] for line in log.splitlines() if line.startswith("WARN ")]
    assert warnings.expected_output == "".join(message + "\n" for message in messages)

    paths = repo.require("PRACTICE-test-01")
    sizes = {name: len(content.encode()) for name, content in paths.fixtures}
    assert "data/missing.txt" not in sizes and "data/empty.txt" not in sizes
    sizes["data/empty.txt"] = 0
    rows = []
    for path in paths.input_text.splitlines():
        status = "MISSING" if path not in sizes else "DATA" if sizes[path] else "EMPTY"
        rows.append(f"{path} {status}\n")
    assert paths.expected_output == "".join(rows)

    script = repo.require("STANDARD-00000074")
    raw = script.input_text.encode()
    offsets = [0, *(i + 1 for i, byte in enumerate(raw) if byte == 10)]
    headings = []
    for offset in offsets:
        if raw.startswith(b"@@ ", offset):
            name = raw[offset + 3 :].split(b"\n", 1)[0].decode()
            headings.append(f"{offset} {name}\n")
    assert script.expected_output == "".join(headings)


def test_event_notes_and_print_ranges() -> None:
    """公開の進行メモは空行だけを畳み、印刷範囲は順序と重複を保って両端まで展開する。"""
    repo = build_problem_repository(
        PROBLEMS / "v3", PROBLEMS / "image", PROBLEMS / "v3/manifest.json"
    )
    notes = repo.require("PRACTICE-cat-05")
    lines = notes.input_text.splitlines()
    assert notes.expected_output == "".join(
        line + "\n" for i, line in enumerate(lines) if line or i == 0 or lines[i - 1]
    )
    pages = repo.require("STANDARD-00000075")
    expanded: list[int] = []
    for interval in pages.input_text.splitlines():
        first, last = map(int, interval.split("-"))
        expanded.extend(range(first, last + 1))
    assert pages.expected_output == "".join(f"{page}\n" for page in expanded)


def test_umask_public_example() -> None:
    """027では所有者を保ち、グループ書込みとその他の全権限だけを除く。"""
    repo = build_problem_repository(
        PROBLEMS / "v3", PROBLEMS / "image", PROBLEMS / "v3/manifest.json"
    )
    record = repo.require("PRACTICE-umask-01")
    assert record.input_text == "027\n"
    # 手計算した rw-r----- と rwxr-x--- を、公開する8進表記と照合する。
    assert record.expected_output == "memo.txt 640\narchive 750\n"


def test_duplex_scan_reading_order() -> None:
    """紙ごとの表裏から公開入力と想定出力を照合し、裏面の内容が日英の問題文で読めることを確認する。"""
    repo = build_problem_repository(
        PROBLEMS / "v3", PROBLEMS / "image", PROBLEMS / "v3/manifest.json"
    )
    record = repo.require("STANDARD-00000076")
    sheets = [("North gate", "Fares"), ("Map", "Notes"), ("Notes", "Index")]
    backs = "".join(back + "\n" for _, back in reversed(sheets))
    assert record.input_text == "".join(front + "\n" for front, _ in sheets)
    assert dict(record.fixtures)["backs.txt"] == backs
    assert record.expected_output == "".join(
        f"{front}\n{back}\n" for front, back in sheets
    )
    for statement in (record.definition.statement.ja, record.definition.statement.en):
        assert backs in statement


def test_numfmt_public_example() -> None:
    """接尾辞を分けて容量を分数で換算し、公開例の全行が順序・重複を含めて一致することを確認する。"""
    repo = build_problem_repository(
        PROBLEMS / "v3", PROBLEMS / "image", PROBLEMS / "v3/manifest.json"
    )
    record = repo.require("PRACTICE-numfmt-01")
    sizes = []
    for label in record.input_text.splitlines():
        number = label.removesuffix("Ki").removesuffix("K")
        multiplier = {"": 1, "K": 1000, "Ki": 1024}[label[len(number) :]]
        size = Fraction(number) * multiplier
        assert size.denominator == 1
        sizes.append(str(size))
    assert record.expected_output == "\n".join(sizes) + "\n"


def test_date_public_example() -> None:
    """年末の日付が翌年の週に、年始の日付が前年の週に入る公開例をPythonのISO暦で照合する。"""
    repo = build_problem_repository(
        PROBLEMS / "v3", PROBLEMS / "image", PROBLEMS / "v3/manifest.json"
    )
    record = repo.require("PRACTICE-date-01")
    expected = []
    for line in record.input_text.splitlines():
        year, week, weekday = date.fromisoformat(line).isocalendar()
        expected.append(f"{year:04d}-W{week:02d}-{weekday}\n")
    assert record.expected_output == "".join(expected)
