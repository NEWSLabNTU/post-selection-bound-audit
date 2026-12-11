#!/usr/bin/env python3
"""Cheap full-batch identity closure check; no trajectory or target data access."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Mapping


def identity(row: Mapping[str, Any]) -> tuple[str, int]:
    return str(row["recording_id"]), int(row["actual_anchor_timestamp_us"])


def _rows(value: Any) -> list[Mapping[str, Any]]:
    if isinstance(value, list):
        rows = value
    elif isinstance(value, dict):
        keys = [k for k in ("identities", "rows", "anchors", "entries", "candidates") if k in value]
        if len(keys) != 1:
            raise ValueError("document must expose exactly one identity array")
        rows = value[keys[0]]
    else:
        raise ValueError("identity document must be an array or object")
    if any(not isinstance(row, dict) for row in rows):
        raise ValueError("identity rows must be objects")
    return rows


def compare_identities(expected_rows: Iterable[Mapping[str, Any]],
                       published_rows: Iterable[Mapping[str, Any]], *,
                       outputs_committed: bool = False) -> dict[str, Any]:
    expected = [identity(row) for row in expected_rows]
    published = [identity(row) for row in published_rows]
    expected_counts = Counter(expected)
    published_counts = Counter(published)
    expected_unique = set(expected_counts)
    published_unique = set(published_counts)
    missing = sorted(expected_unique - published_unique)
    extra = sorted(published_unique - expected_unique)
    duplicate_expected = sorted((key, count) for key, count in expected_counts.items() if count != 1)
    duplicate_published = sorted((key, count) for key, count in published_counts.items() if count != 1)
    errors = []
    if not expected:
        errors.append("EXPECTED_IDENTITY_SET_EMPTY")
    if not published:
        errors.append("PUBLISHED_IDENTITY_SET_EMPTY")
    if missing:
        errors.append("MISSING_IDENTITIES")
    if extra:
        errors.append("EXTRA_IDENTITIES")
    if duplicate_expected:
        errors.append("EXPECTED_IDENTITIES_NOT_UNIQUE")
    if duplicate_published:
        errors.append("PUBLISHED_IDENTITIES_NOT_UNIQUE")
    if len(expected) != len(published):
        errors.append("IDENTITY_ROW_COUNT_MISMATCH")
    if outputs_committed is not True:
        errors.append("OUTPUTS_NOT_COMMITTED")
    return {
        "schema": "task-c-cheap-identity-check-v1",
        "status": "PASS" if not errors else "FAIL",
        "expected_count": len(expected),
        "published_count": len(published),
        "expected_unique_count": len(expected_unique),
        "published_unique_count": len(published_unique),
        "missing_count": len(missing),
        "extra_count": len(extra),
        "duplicate_expected_count": len(duplicate_expected),
        "duplicate_published_count": len(duplicate_published),
        "missing_preview": [list(x) for x in missing[:10]],
        "extra_preview": [list(x) for x in extra[:10]],
        "duplicate_expected_preview": [[*key, count] for key, count in duplicate_expected[:10]],
        "duplicate_published_preview": [[*key, count] for key, count in duplicate_published[:10]],
        "outputs_committed": outputs_committed is True,
        "errors": errors,
    }


def load_rows(path: Path) -> list[Mapping[str, Any]]:
    return _rows(json.loads(path.read_text(encoding="utf-8")))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--expected", type=Path, required=True)
    parser.add_argument("--published", type=Path, required=True)
    parser.add_argument("--outputs-committed", action="store_true", required=True)
    args = parser.parse_args()
    result = compare_identities(load_rows(args.expected), load_rows(args.published),
                                outputs_committed=args.outputs_committed)
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if result["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
