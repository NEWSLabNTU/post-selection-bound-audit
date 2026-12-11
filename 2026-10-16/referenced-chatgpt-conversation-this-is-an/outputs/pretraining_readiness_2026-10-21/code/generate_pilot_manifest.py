#!/usr/bin/env python3
"""Generate the frozen cache-pilot recording manifest from registration CSVs."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


RULES = {
    "train_pool_v2": ("cache-pilot-v1|", 2),
    "development_v2_full": ("cache-pilot-dev-v1|", 1),
}


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--train", required=True, type=Path)
    parser.add_argument("--development", required=True, type=Path)
    parser.add_argument("--output-csv", required=True, type=Path)
    parser.add_argument("--output-json", required=True, type=Path)
    args = parser.parse_args()

    inputs = {
        "train_pool_v2": args.train,
        "development_v2_full": args.development,
    }
    selected: list[dict[str, str | int]] = []
    for split, path in inputs.items():
        salt, quota = RULES[split]
        rows = read_rows(path)
        by_city: dict[str, list[dict[str, str]]] = {}
        for row in rows:
            by_city.setdefault(row["city"], []).append(row)
        for city in sorted(by_city, key=lambda x: x.encode("utf-8")):
            candidates = by_city[city]
            candidates.sort(
                key=lambda r: (digest(salt + r["recording_id"]), r["recording_id"].encode("utf-8"))
            )
            for rank, row in enumerate(candidates[:quota], start=1):
                selected.append(
                    {
                        "source_split": split,
                        "city": city,
                        "rank_within_city": rank,
                        "quota": quota,
                        "vehicle_day": row["vehicle_day"],
                        "recording_id": row["recording_id"],
                        "archive": row["archive"],
                        "selection_key": salt + row["recording_id"],
                        "selection_sha256": digest(salt + row["recording_id"]),
                        "db_shards": int(row["db_shards"]),
                        "uncompressed_db_bytes": int(row["uncompressed_db_bytes"]),
                    }
                )

    fieldnames = list(selected[0])
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    with args.output_csv.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(selected)

    metadata = {
        "schema_version": "cache-pilot-manifest-v1",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "rule": {
            "train_pool_v2": "per city, first 2 by (SHA256('cache-pilot-v1|' + recording_id), recording_id UTF-8)",
            "development_v2_full": "per city, first 1 by (SHA256('cache-pilot-dev-v1|' + recording_id), recording_id UTF-8)",
        },
        "inputs": {k: {"path": str(v), "sha256": sha256_file(v)} for k, v in inputs.items()},
        "selected_rows": len(selected),
        "output_csv": str(args.output_csv),
        "output_csv_sha256": sha256_file(args.output_csv),
    }
    args.output_json.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
