#!/usr/bin/env python3
"""Collect lightweight notes from a folder of local papers and notes."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Iterable


SUPPORTED_SUFFIXES = {
    ".md",
    ".markdown",
    ".txt",
    ".rst",
    ".tex",
    ".pdf",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Inventory local papers or notes and emit a compact Markdown note sheet "
            "with quick text extraction when possible."
        )
    )
    parser.add_argument("folder", type=Path, help="Folder containing local papers or notes.")
    parser.add_argument(
        "--max-files",
        type=int,
        default=20,
        help="Maximum number of supported files to inspect.",
    )
    parser.add_argument(
        "--snippet-lines",
        type=int,
        default=6,
        help="Maximum number of non-empty snippet lines per file.",
    )
    return parser.parse_args()


def iter_supported_files(folder: Path) -> Iterable[Path]:
    for path in sorted(folder.rglob("*")):
        if path.is_file() and path.suffix.lower() in SUPPORTED_SUFFIXES:
            yield path


def read_text_file(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def read_pdf_file(path: Path) -> str:
    pdftotext = shutil.which("pdftotext")
    if pdftotext:
        result = subprocess.run(
            [pdftotext, "-layout", str(path), "-"],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout
    try:
        from pypdf import PdfReader  # type: ignore
    except Exception:
        return ""
    try:
        reader = PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    except Exception:
        return ""


def read_text(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        return read_pdf_file(path)
    return read_text_file(path)


def snippet(text: str, limit: int) -> list[str]:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines[:limit]


def count_words(text: str) -> int:
    return len([token for token in text.split() if token])


def main() -> int:
    args = parse_args()
    folder = args.folder.resolve()
    if not folder.is_dir():
        print(f"error: folder not found: {folder}", file=sys.stderr)
        return 2

    files = list(iter_supported_files(folder))[: args.max_files]
    if not files:
        print(f"# Local Paper Notes\n\nNo supported files found in `{folder}`.")
        return 0

    print("# Local Paper Notes\n")
    print(f"- folder: `{folder}`")
    print(f"- files inspected: `{len(files)}`\n")

    for path in files:
        text = read_text(path)
        rel_path = path.relative_to(folder)
        print(f"## {rel_path}\n")
        print(f"- type: `{path.suffix.lower() or 'unknown'}`")
        if text.strip():
            words = count_words(text)
            print(f"- extracted words: `{words}`")
            print("- snippet:")
            print("```text")
            for line in snippet(text, args.snippet_lines):
                print(line)
            print("```")
        else:
            print("- extracted words: `0`")
            print("- note: text extraction unavailable or empty")
        print()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
