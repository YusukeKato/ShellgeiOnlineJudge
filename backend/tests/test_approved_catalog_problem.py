"""テキスト問題の公開fixtureから回答例とは独立に想定出力を確認する。"""

import base64
import posixpath
import shlex
from difflib import SequenceMatcher
from itertools import groupby
from pathlib import Path

import pytest

from soj_shared.problem_repository import ProblemRepository, build_problem_repository


@pytest.fixture(scope="module")
def catalog() -> ProblemRepository:
    """manifestと対応画像を含めて公開カタログを読み込む。"""
    problems = Path(__file__).resolve().parents[2] / "problems"
    return build_problem_repository(
        problems / "v3", problems / "image", problems / "v3/manifest.json"
    )


def test_cue_sheet_and_map(catalog: ProblemRepository) -> None:
    """折り返し後の指示に番号を振り、案内図は反対端の位置と矢印の向きを確認する。"""
    cues = catalog.require("STANDARD-00000077")
    lines = cues.input_text.replace("\\\n", "").splitlines()
    assert cues.expected_output == "".join(
        f"{i} {line}\n" for i, line in enumerate(lines, start=1)
    )

    mirror = catalog.require("STANDARD-00000078")
    for original, reflected in zip(
        mirror.input_text.splitlines(), mirror.expected_output.splitlines(), strict=True
    ):
        assert len(original) == len(reflected)
        for column, symbol in enumerate(original):
            assert reflected[-1 - column] == {"<": ">", ">": "<"}.get(symbol, symbol)


def test_auxiliary_files(catalog: ProblemRepository) -> None:
    """追加fixtureを日英画面に示し、差分・窓の位置・放送順を入力と照合する。"""
    program = catalog.require("PRACTICE-diff-01")
    windows = catalog.require("STANDARD-00000079")
    radio = catalog.require("PRACTICE-grep-05")
    for record in (program, windows, radio):
        for name, content in record.fixtures:
            if name != "input.txt":
                for statement in (
                    record.definition.statement.ja,
                    record.definition.statement.en,
                ):
                    assert name in statement and content.rstrip("\n") in statement

    before = program.input_text.splitlines()
    after = dict(program.fixtures)["revised.txt"].splitlines()
    changes: list[str] = []
    for tag, i, j, k, m in SequenceMatcher(None, before, after).get_opcodes():
        if tag != "equal":
            changes.extend("- " + line for line in before[i:j])
            changes.extend("+ " + line for line in after[k:m])
    assert program.expected_output == "".join(s + "\n" for s in changes)

    mask = dict(windows.fixtures)["mask.txt"]
    message = "".join(
        letter
        for letter, mark in zip(windows.input_text, mask, strict=True)
        if mark == "#"
    )
    assert windows.expected_output == message + "\n"
    wanted = set(dict(radio.fixtures)["picks.txt"].splitlines())
    assert radio.expected_output == "".join(
        s + "\n" for s in radio.input_text.splitlines() if s in wanted
    )


def test_display_and_audio(catalog: ProblemRepository) -> None:
    """表示をビット列へ戻し、各拍は最後に適用される録音から個別に復元する。"""
    display = catalog.require("STANDARD-00000080")
    width, *bits = display.input_text.splitlines()
    rows = display.expected_output.splitlines()
    assert all(len(r) == int(width) for r in rows)
    assert "".join(rows).translate(str.maketrans(".#", "01")) == "".join(
        "".join(bits).split()
    )

    tape = catalog.require("STANDARD-00000081")
    melody, *commands = tape.input_text.splitlines()
    edits = [(int(pos), notes) for pos, notes in (c.split() for c in commands)]
    final = [
        next(
            (
                notes[i - pos]
                for pos, notes in reversed(edits)
                if pos <= i < pos + len(notes)
            ),
            original,
        )
        for i, original in enumerate(melody)
    ]
    assert tape.expected_output == "".join(final) + "\n"


def test_binary_records_and_paths(catalog: ProblemRepository) -> None:
    """4バイト化・URL用ID・相対パスをPythonの独立した表現で検算する。"""
    labels = catalog.require("PRACTICE-truncate-01")
    assert labels.expected_output == "".join(
        s.encode("ascii")[:4].ljust(4, b"\0").hex().upper() + "\n"
        for s in labels.input_text.splitlines()
    )
    images = catalog.require("STANDARD-00000082")
    for raw, encoded in zip(
        images.input_text.splitlines(), images.expected_output.splitlines(), strict=True
    ):
        assert "=" not in encoded and "+" not in encoded and "/" not in encoded
        assert base64.urlsafe_b64decode(
            encoded + "=" * (-len(encoded) % 4)
        ) == bytes.fromhex(raw)
    links = catalog.require("PRACTICE-realpath-02")
    assert links.expected_output == "".join(
        posixpath.relpath(path, "/book/ja/guide") + "\n"
        for path in links.input_text.splitlines()
    )


def test_labels_and_lighting(catalog: ProblemRepository) -> None:
    """空文字・内部空白を含むラベルと、記録点を含む全秒の補間値を検査する。"""
    swatches = catalog.require("PRACTICE-xargs-01")
    assert swatches.expected_output == "".join(
        f"[{s}]\n" for s in shlex.split(swatches.input_text)
    )
    lights = catalog.require("STANDARD-00000083")
    points: dict[int, int] = {}
    for row in lights.input_text.splitlines():
        time, brightness = map(int, row.split())
        points[time] = brightness
    seconds = range(min(points), max(points) + 1)
    for line, t in zip(lights.expected_output.splitlines(), seconds, strict=True):
        second, level = map(int, line.split())
        assert second == t
        if t in points:
            assert level == points[t]
        else:
            left = max(key for key in points if key < t)
            right = min(key for key in points if key > t)
            assert (right - left) * level == (right - t) * points[left] + (
                t - left
            ) * points[right]


def test_device_state_runs(catalog: ProblemRepository) -> None:
    """時刻を除いて連続区間を作り、再登場した状態も各区間の先頭行に残す。"""
    record = catalog.require("PRACTICE-uniq-03")
    runs = groupby(record.input_text.splitlines(), key=lambda line: line.split()[1])
    assert record.expected_output == "".join(next(run) + "\n" for _, run in runs)


def test_backspaced_lines(catalog: ProblemRepository) -> None:
    """各行で入力を最初から再生し、全消去した行の改行も想定出力に残ることを検査する。"""
    record = catalog.require("STANDARD-00000084")
    lines = []
    for line in record.input_text.splitlines():
        typed: list[str] = []
        for key in line:
            if key != "#":
                typed.append(key)
            elif typed:
                typed.pop()
        lines.append("".join(typed))
    assert record.expected_output == "".join(line + "\n" for line in lines)
