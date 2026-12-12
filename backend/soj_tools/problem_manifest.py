#!/usr/bin/env python3
import argparse
import hashlib
from pathlib import Path
import re
from typing import Sequence

from soj_shared.problem_schema import load_problem_definition
from soj_shared.problem_repository import (
    build_problem_manifest,
    build_problem_repository,
    collect_problem_records,
    render_problem_manifest,
)


def create_preview(definitions: Path, images: Path, problem_id: str) -> None:
    """新規テキスト問題に限り、既知の共通白画像を既存ファイルを上書きせず複製する。"""
    if not re.fullmatch(r"[A-Z]+-[A-Za-z0-9-]+", problem_id):
        raise ValueError("invalid problem ID")
    definition = load_problem_definition(definitions / f"{problem_id}.yaml")
    if definition.judge.type != "text":
        raise ValueError("image problems require their own preview")
    preview = (images / "STANDARD-00000001.jpg").read_bytes()
    if (
        hashlib.sha256(preview).hexdigest()
        != "09e52e7828168b7b468b82488f0809eb53aa9311a14b3ce75d7a355b0e58e0a6"
    ):
        raise ValueError("review the shared blank preview before copying")
    with (images / f"{problem_id}.jpg").open("xb") as target:
        target.write(preview)


def maintain(root: Path, action: str, new: str | None, query: str | None) -> None:
    """sync だけが書き込みを行う。検索時も問題データと manifest の対応を確認する。"""
    definitions = root / "problems/v3"
    images = root / "problems/image"
    manifest = definitions / "manifest.json"
    if action == "sync":
        if new is not None:
            create_preview(definitions, images, new)
        main([str(definitions), str(images), "--output", str(manifest)])
    repo = build_problem_repository(definitions, images, manifest)
    if query is None:
        print(repo.problem_count, repo.revision)
        return
    notes = (root / "docs/problem-design-notes.md").read_text(encoding="utf-8")
    sections = re.split(r'<a id="note-([a-z0-9-]+)"></a>', notes)
    by_id = dict(zip(sections[1::2], sections[2::2], strict=True))
    for pid, record in sorted(repo.records.items()):
        problem = record.definition
        note = by_id.get(pid.lower(), "")
        if (
            query.casefold()
            in "\n".join(
                (
                    pid,
                    problem.title.ja,
                    problem.title.en,
                    problem.reference_solution,
                    note,
                )
            ).casefold()
        ):
            print(pid, problem.title.ja, problem.reference_solution.partition("\n")[0])
            if query == pid:
                print(note.strip())


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """command line引数を解析し、対象directoryと出力方法をnamespaceで返す。"""
    parser = argparse.ArgumentParser(
        description="Generate the checked-in problem data manifest."
    )
    parser.add_argument("definition_directory", type=Path)
    parser.add_argument("image_directory", type=Path)
    parser.add_argument(
        "--output",
        type=Path,
        help="Write the manifest to this path instead of standard output.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    """問題dataを検証してmanifestを生成し、fileまたは標準出力へ書いて終了codeを返す。"""
    args = parse_args(argv)
    records = collect_problem_records(
        args.definition_directory,
        args.image_directory,
    )
    rendered = render_problem_manifest(build_problem_manifest(records))
    if args.output is None:
        print(rendered, end="")
    else:
        args.output.write_text(rendered, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
