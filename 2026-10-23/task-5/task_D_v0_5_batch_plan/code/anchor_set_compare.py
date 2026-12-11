#!/usr/bin/env python3
"""Fail-closed identity-set comparison for Task D batch plans."""

from __future__ import annotations

import argparse
import csv
import gzip
import json
from collections import Counter
from pathlib import Path
from typing import Iterable, Mapping


IDENTITY_FIELDS = ("recording_id", "actual_anchor_timestamp_us")


def read_rows(path: Path) -> list[dict[str, str]]:
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def identity(row: Mapping[str, str]) -> tuple[str, int]:
    return row["recording_id"], int(row["actual_anchor_timestamp_us"])


def compare_rows(
    expected_rows: Iterable[Mapping[str, str]],
    observed_rows: Iterable[Mapping[str, str]],
) -> dict:
    expected = Counter(identity(row) for row in expected_rows)
    observed = Counter(identity(row) for row in observed_rows)
    missing = expected - observed
    extra = observed - expected
    expected_duplicates = sum(max(0, count - 1) for count in expected.values())
    observed_duplicates = sum(max(0, count - 1) for count in observed.values())
    result = {
        "status": "PASS" if not missing and not extra and not expected_duplicates and not observed_duplicates else "FAIL",
        "expected_rows": sum(expected.values()),
        "expected_unique_identities": len(expected),
        "observed_rows": sum(observed.values()),
        "observed_unique_identities": len(observed),
        "missing_rows": sum(missing.values()),
        "extra_rows": sum(extra.values()),
        "expected_duplicate_excess_rows": expected_duplicates,
        "observed_duplicate_excess_rows": observed_duplicates,
        "missing_examples": [list(key) + [count] for key, count in sorted(missing.items())[:20]],
        "extra_examples": [list(key) + [count] for key, count in sorted(extra.items())[:20]],
    }
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--expected", type=Path, required=True)
    parser.add_argument("--observed", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = compare_rows(read_rows(args.expected), read_rows(args.observed))
    rendered = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if result["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
