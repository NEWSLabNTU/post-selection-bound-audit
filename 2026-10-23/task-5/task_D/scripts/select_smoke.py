#!/usr/bin/env python3
"""Select and freeze Task D's no-replacement smoke cohort.

The source must be the exact locked B manifest. Rows are kept in the order B
published; this script does not re-rank, re-sample or replace failures.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def read_rows(path: Path) -> list[dict]:
    if path.suffix.lower() == ".csv":
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            return list(csv.DictReader(handle))
    raw = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(raw, list):
        return raw
    for key in ("anchors", "rows", "items", "candidates"):
        if isinstance(raw.get(key), list):
            return raw[key]
    raise ValueError("locked manifest must be CSV or JSON with anchors/rows/items/candidates")


def identity(row: dict) -> tuple[str, int]:
    try:
        return str(row["recording_id"]), int(row["actual_anchor_timestamp_us"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("every row needs recording_id and integer actual_anchor_timestamp_us") from exc


def canonical_sha256(value: object) -> str:
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--locked-manifest", type=Path, required=True)
    parser.add_argument("--expected-sha256", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--count", type=int, default=16)
    args = parser.parse_args()

    observed = sha256_file(args.locked_manifest)
    if observed != args.expected_sha256.lower():
        raise RuntimeError(f"locked manifest hash mismatch: observed={observed}")
    rows = read_rows(args.locked_manifest)
    if len(rows) < args.count:
        raise RuntimeError(f"locked manifest has {len(rows)} rows, fewer than smoke count {args.count}")
    identities = [identity(row) for row in rows]
    if len(set(identities)) != len(identities):
        raise RuntimeError("locked manifest contains duplicate identity keys")

    n = len(rows)
    positions = [((2 * i + 1) * n) // (2 * args.count) for i in range(args.count)]
    if len(set(positions)) != args.count:
        raise AssertionError("integer selection positions are not unique")
    selected = []
    for smoke_ordinal, source_ordinal in enumerate(positions):
        selected.append({
            "smoke_ordinal": smoke_ordinal,
            "locked_manifest_ordinal": source_ordinal,
            "identity": {
                "recording_id": identities[source_ordinal][0],
                "actual_anchor_timestamp_us": identities[source_ordinal][1],
            },
            "source_row": rows[source_ordinal],
        })
    result = {
        "schema": "task-d-smoke-selection-v0.1",
        "locked_manifest": str(args.locked_manifest),
        "locked_manifest_sha256": observed,
        "locked_manifest_rows": n,
        "selection_rule": f"floor((2*i+1)*N/(2*{args.count})), i=0..{args.count - 1}",
        "failure_replacement": "FORBIDDEN",
        "selected": selected,
    }
    result["selection_sha256"] = canonical_sha256(result)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "output": str(args.output),
        "selected": len(selected),
        "positions": positions,
        "selection_sha256": result["selection_sha256"],
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

