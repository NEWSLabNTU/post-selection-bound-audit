#!/usr/bin/env python3
"""Emit registered split identity/stratum rows; never opens nuPlan DB files."""

from __future__ import annotations

raise SystemExit(
    "BLOCKED: retired executed probe; future remote access requires an explicitly approved, bounded replacement."
)

import csv
import json
from pathlib import Path


SPLITS = Path(
    "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/"
    "nuplan_v1.1_split_v2_manifest/runs/"
    "20261021T205755+0800_44b62882/inputs/"
    "split_registration_v2/splits"
)
FILES = {
    "train_pool_v2": "train_pool_v2_recordings.csv",
    "development_v2_full": "development_v2_full_recordings.csv",
}
FIELDS = ("split", "vehicle_day", "recording_id", "archive", "city")


def main() -> None:
    roles: dict[str, list[dict[str, str]]] = {}
    for role, filename in FILES.items():
        with (SPLITS / filename).open(
            "r", encoding="utf-8-sig", newline=""
        ) as stream:
            roles[role] = [
                {field: row[field] for field in FIELDS}
                for row in csv.DictReader(stream)
            ]
    print(json.dumps({"mode": "read_only_registered_csv", "roles": roles}))


if __name__ == "__main__":
    main()
