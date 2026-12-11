#!/usr/bin/env python3
"""Emit selected small manifest records without writing to the server."""

from __future__ import annotations

raise SystemExit(
    "BLOCKED: retired executed probe; future remote access requires an explicitly approved, bounded replacement."
)

import hashlib
import json
from pathlib import Path


RUN = Path(
    "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/"
    "nuplan_v1.1_split_v2_manifest/runs/20261021T205755+0800_44b62882"
)
NAMES = [
    "authorization_record.json",
    "client_record.json",
    "preflight.json",
    "runtime_review.json",
    "result.json",
    "final_inventory.json",
    "REPORT.md",
]
MAX_BYTES = 256 * 1024


def main() -> None:
    records: list[dict[str, object]] = []
    for name in NAMES:
        path = RUN / name
        item: dict[str, object] = {"name": name, "exists": path.is_file()}
        if path.is_file():
            payload = path.read_bytes()
            item.update(
                {
                    "bytes": len(payload),
                    "sha256": hashlib.sha256(payload).hexdigest(),
                    "content": (
                        payload.decode("utf-8", errors="replace")
                        if len(payload) <= MAX_BYTES
                        else "OMITTED_OVER_SIZE_LIMIT"
                    ),
                }
            )
        records.append(item)
    print(json.dumps({"mode": "read_only", "records": records}, ensure_ascii=False))


if __name__ == "__main__":
    main()
