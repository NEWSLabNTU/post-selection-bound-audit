#!/usr/bin/env python3
"""Prove the comparator rejects one missing and one duplicated identity."""

from __future__ import annotations

import argparse
import csv
import gzip
import json
from pathlib import Path

from anchor_set_compare import compare_rows


def write_csv(path: Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    with gzip.open(args.manifest, "rt", encoding="utf-8-sig", newline="") as handle:
        source = list(csv.DictReader(handle))[:4]
    fields = ["recording_id", "actual_anchor_timestamp_us"]
    source = [{field: row[field] for field in fields} for row in source]
    missing = source[1:]
    duplicated = source + [dict(source[0])]
    fixtures = args.output_dir / "fixtures"
    write_csv(fixtures / "expected.csv", source, fields)
    write_csv(fixtures / "candidate_missing_one.csv", missing, fields)
    write_csv(fixtures / "candidate_duplicate_one.csv", duplicated, fields)
    missing_result = compare_rows(source, missing)
    duplicate_result = compare_rows(source, duplicated)
    result = {
        "status": "PASS" if (
            missing_result["status"] == "FAIL"
            and missing_result["missing_rows"] == 1
            and duplicate_result["status"] == "FAIL"
            and duplicate_result["observed_duplicate_excess_rows"] == 1
            and duplicate_result["extra_rows"] == 1
        ) else "FAIL",
        "missing_one_case": missing_result,
        "duplicate_one_case": duplicate_result,
        "meaning": "PASS means the comparator itself reported both intentionally injected differences",
    }
    (args.output_dir / "comparator_negative_test.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
