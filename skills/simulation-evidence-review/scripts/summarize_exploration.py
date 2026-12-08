#!/usr/bin/env python3
"""Inventory CSV/JSON exploration artifacts without simulator-specific metrics."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path, help="Directories or recognized artifact files.")
    parser.add_argument("--submitted-name", default="submitted.csv")
    parser.add_argument("--summary-name", default="summary.json")
    parser.add_argument("--seeds-name", default="seed_outcomes.csv")
    parser.add_argument("--objective", help="CSV column / JSON key to rank; requires --direction.")
    parser.add_argument("--direction", choices=("min", "max"))
    parser.add_argument("--metric", action="append", default=[], help="Summary JSON key to display; repeatable.")
    parser.add_argument("--detail", action="append", default=[], help="Best-row CSV column to display; repeatable.")
    parser.add_argument("--status-column", default="status")
    parser.add_argument("--completed-value", action="append", help="Completed status; repeatable, case-insensitive.")
    parser.add_argument("--success-column", help="Optional seed outcome column; counted only for completed records.")
    parser.add_argument("--success-value", action="append", help="Success value; repeatable, case-insensitive.")
    args = parser.parse_args()
    if bool(args.objective) != bool(args.direction):
        parser.error("--objective and --direction must be supplied together")
    if args.success_value and not args.success_column:
        parser.error("--success-value requires --success-column")
    names = [args.submitted_name, args.summary_name, args.seeds_name]
    if len(set(names)) != 3:
        parser.error("artifact filenames must be distinct")
    if any(not name or name in {".", ".."} or "/" in name or "\\" in name for name in names):
        parser.error("artifact names must be filenames, not paths")
    args.completed_value = args.completed_value or ["done", "completed", "complete"]
    args.success_value = args.success_value or ["1", "true", "yes"]
    return args


def discover(paths: list[Path], names: tuple[str, ...]) -> list[Path]:
    """Include nested evaluations and deduplicate overlapping input paths."""
    found: set[Path] = set()
    for raw in paths:
        path = raw.resolve()
        if path.is_file():
            if path.name not in names:
                raise ValueError(f"unrecognized artifact: {path}; configure its filename option")
            found.add(path.parent)
        elif path.is_dir():
            matches = {item.parent for item in path.rglob("*") if item.is_file() and item.name in names}
            if not matches:
                raise ValueError(f"no exploration artifacts found in {path}")
            found.update(matches)
        else:
            raise ValueError(f"path does not exist: {path}")
    return sorted(found)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or any(not field for field in reader.fieldnames):
            raise ValueError(f"CSV needs a nonempty header: {path}")
        if len(set(reader.fieldnames)) != len(reader.fieldnames):
            raise ValueError(f"duplicate CSV columns: {path}")
        rows = list(reader)
        if any(None in row or any(value is None for value in row.values()) for row in rows):
            raise ValueError(f"CSV row width differs from header: {path}")
        return rows


def normalized(value: str) -> str:
    return value.strip().casefold()


def summarize(directory: Path, args: argparse.Namespace) -> str:
    lines = [f"## {directory}"]
    submitted = directory / args.submitted_name
    summary = directory / args.summary_name
    seeds = directory / args.seeds_name

    if submitted.is_file():
        rows = read_csv(submitted)
        lines.append(f"- submitted rows: {len(rows)}")
        if args.objective:
            candidates = []
            for index, row in enumerate(rows, start=2):
                try:
                    score = float(row.get(args.objective, ""))
                except ValueError:
                    continue
                if math.isfinite(score):
                    candidates.append((score, index, row))
            lines.append(f"- finite objective rows: {len(candidates)}; missing/invalid/nonfinite: {len(rows) - len(candidates)}")
            if candidates:
                choose = min if args.direction == "min" else max
                score, index, row = choose(candidates, key=lambda item: item[0])
                lines.append(f"- best {args.objective} ({args.direction}): {score:g} (CSV record {index}, header is record 1)")
                lines.append("- ranking includes submitted rows regardless of completion; verify status before drawing conclusions")
                for key in args.detail:
                    lines.append(f"  - {key}: {row.get(key, '[missing]')}")
            else:
                lines.append(f"- no finite values for objective {args.objective!r}; no winner selected")

    if summary.is_file():
        with summary.open(encoding="utf-8-sig") as handle:
            data = json.load(handle)
        if not isinstance(data, dict):
            raise ValueError(f"summary must be a JSON object: {summary}")
        keys = list(dict.fromkeys(([args.objective] if args.objective else []) + args.metric))
        if not keys:
            keys = sorted(data)
        lines.append("- summary (reported values; completion not inferred):")
        for key in keys:
            value = json.dumps(data[key], ensure_ascii=True) if key in data else "[missing]"
            lines.append(f"  - {key}: {value}")

    if seeds.is_file():
        rows = read_csv(seeds)
        completed_labels = {normalized(value) for value in args.completed_value}
        complete = [row for row in rows if normalized(row.get(args.status_column, "")) in completed_labels]
        missing_status = sum(not row.get(args.status_column, "").strip() for row in rows)
        lines.extend([
            f"- seed outcomes: {len(rows)}",
            f"- completed seeds: {len(complete)}",
            f"- other or missing status: {len(rows) - len(complete)} (missing: {missing_status})",
        ])
        if args.success_column:
            success_labels = {normalized(value) for value in args.success_value}
            successes = sum(normalized(row.get(args.success_column, "")) in success_labels for row in complete)
            missing = sum(not row.get(args.success_column, "").strip() for row in complete)
            lines.append(f"- successful completed seeds ({args.success_column}): {successes}/{len(complete)}")
            lines.append(f"- completed seeds missing success value: {missing} (unknown, not failures)")
    return "\n".join(lines)


def main() -> int:
    args = parse_args()
    try:
        directories = discover(args.paths, (args.submitted_name, args.summary_name, args.seeds_name))
        reports = [summarize(directory, args) for directory in directories]
    except (OSError, ValueError, csv.Error) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print("\n\n".join(reports))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
