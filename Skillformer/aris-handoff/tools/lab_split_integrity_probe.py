#!/usr/bin/env python3
"""Read-only integrity probe for the registered nuPlan extraction.

The script prints aggregate evidence only.  It never opens DB contents and never
writes to the server.  It is intended to be streamed to ``python3 -`` over SSH.
"""

from __future__ import annotations

raise SystemExit(
    "BLOCKED: retired executed probe; future remote access requires an explicitly approved, bounded replacement."
)

import csv
import hashlib
import json
import os
import re
from collections import Counter
from pathlib import Path


EXTRACTED = Path(
    "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2"
)
INPUTS = Path(
    "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/"
    "nuplan_v1.1_split_v2_manifest/runs/"
    "20261021T205755+0800_44b62882/inputs/split_registration_v2"
)
SPLITS = INPUTS / "splits"

EXPECTED_SHA256 = {
    "train_development_full_db_extraction_allowlist.csv":
        "88f62b030f7063cd8e61f05fe3235ac1eb98198f6a82f3596d1968d602945db6",
    "train_pool_v2_recordings.csv":
        "ce7d2a1fb5bc6c0a4f7a74d00ef5b7517b9f21d29268b4a678edc533c30f387b",
    "development_v2_full_recordings.csv":
        "8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df",
    "confirmation_recordings.csv":
        "e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494",
    "sealed20_recordings.csv":
        "39073622e59573db4c66c2eb2d596f9a5611c7f96e5ed4d354f97bb4ebd0d838",
}

RECORDING_FROM_DB = re.compile(r"^(?P<recording>.+)_\d{5}_\d{5}\.db$")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_rows(name: str) -> list[dict[str, str]]:
    with (SPLITS / name).open("r", encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def recording_ids(rows: list[dict[str, str]]) -> set[str]:
    return {row["recording_id"] for row in rows}


def sample(values: set[str], limit: int = 5) -> list[str]:
    return sorted(values)[:limit]


def main() -> None:
    output: dict[str, object] = {
        "probe": "lab_split_integrity_probe_v1",
        "mode": "read_only_metadata_no_db_open",
        "paths": {"extracted": str(EXTRACTED), "registration": str(INPUTS)},
    }

    hashes: dict[str, dict[str, object]] = {}
    for name, expected in EXPECTED_SHA256.items():
        actual = sha256(SPLITS / name)
        hashes[name] = {
            "expected": expected,
            "actual": actual,
            "match": actual == expected,
        }
    output["registered_file_hashes"] = hashes

    allow_rows = read_rows("train_development_full_db_extraction_allowlist.csv")
    role_rows = {
        "train_pool_v2": read_rows("train_pool_v2_recordings.csv"),
        "development_v2_full": read_rows("development_v2_full_recordings.csv"),
        "confirmation": read_rows("confirmation_recordings.csv"),
        "sealed20": read_rows("sealed20_recordings.csv"),
    }
    roles = {name: recording_ids(rows) for name, rows in role_rows.items()}

    allow_paths = [row["member_path"] for row in allow_rows]
    allow_set = set(allow_paths)
    allow_recordings = {row["recording_id"] for row in allow_rows}
    unsafe_registered_paths = {
        value
        for value in allow_set
        if Path(value).is_absolute() or ".." in Path(value).parts
    }

    actual_paths: list[str] = []
    actual_sizes: dict[str, int] = {}
    malformed_db_names: set[str] = set()
    actual_recordings: set[str] = set()
    for root, dirs, files in os.walk(EXTRACTED, followlinks=False):
        dirs.sort()
        files.sort()
        root_path = Path(root)
        for filename in files:
            if not filename.endswith(".db"):
                continue
            path = root_path / filename
            relative = path.relative_to(EXTRACTED).as_posix()
            actual_paths.append(relative)
            actual_sizes[relative] = path.stat().st_size
            match = RECORDING_FROM_DB.match(filename)
            if match is None:
                malformed_db_names.add(relative)
            else:
                actual_recordings.add(match.group("recording"))
    actual_set = set(actual_paths)

    registered_sizes = {
        row["member_path"]: int(row["uncompressed_db_bytes"])
        for row in allow_rows
    }
    common = allow_set & actual_set
    size_mismatches = {
        path for path in common if registered_sizes[path] != actual_sizes[path]
    }

    train_dev_union = roles["train_pool_v2"] | roles["development_v2_full"]
    role_pairs: dict[str, dict[str, object]] = {}
    role_names = list(roles)
    for index, left in enumerate(role_names):
        for right in role_names[index + 1 :]:
            overlap = roles[left] & roles[right]
            role_pairs[f"{left}__{right}"] = {
                "count": len(overlap),
                "sample_if_nonzero": sample(overlap),
            }

    missing = allow_set - actual_set
    extra = actual_set - allow_set
    output["counts"] = {
        "registered_allowlist_rows": len(allow_rows),
        "registered_allowlist_unique_paths": len(allow_set),
        "actual_db_files": len(actual_paths),
        "actual_unique_db_paths": len(actual_set),
        "registered_allowlist_recordings": len(allow_recordings),
        "actual_filename_derived_recordings": len(actual_recordings),
        "roles": {name: len(values) for name, values in roles.items()},
    }
    output["allowlist_vs_actual"] = {
        "missing_count": len(missing),
        "extra_count": len(extra),
        "duplicate_registered_path_count": len(allow_paths) - len(allow_set),
        "duplicate_actual_path_count": len(actual_paths) - len(actual_set),
        "size_mismatch_count": len(size_mismatches),
        "unsafe_registered_path_count": len(unsafe_registered_paths),
        "malformed_db_filename_count": len(malformed_db_names),
        "missing_sample_if_nonzero": sample(missing),
        "extra_sample_if_nonzero": sample(extra),
        "size_mismatch_sample_if_nonzero": sample(size_mismatches),
        "unsafe_path_sample_if_nonzero": sample(unsafe_registered_paths),
        "malformed_name_sample_if_nonzero": sample(malformed_db_names),
    }
    output["role_integrity"] = {
        "pairwise_recording_overlaps": role_pairs,
        "allowlist_equals_train_union_development": allow_recordings == train_dev_union,
        "actual_recordings_equal_allowlist_recordings": actual_recordings == allow_recordings,
        "allowlist_intersection_confirmation_count": len(
            allow_recordings & roles["confirmation"]
        ),
        "allowlist_intersection_sealed20_count": len(
            allow_recordings & roles["sealed20"]
        ),
        "actual_intersection_confirmation_count": len(
            actual_recordings & roles["confirmation"]
        ),
        "actual_intersection_sealed20_count": len(
            actual_recordings & roles["sealed20"]
        ),
    }
    output["by_registered_split"] = dict(
        sorted(Counter(row["split"] for row in allow_rows).items())
    )
    output["by_registered_archive"] = dict(
        sorted(Counter(row["archive"] for row in allow_rows).items())
    )

    output["all_mechanical_checks_pass"] = all(
        [
            all(item["match"] for item in hashes.values()),
            not missing,
            not extra,
            len(allow_paths) == len(allow_set),
            len(actual_paths) == len(actual_set),
            not size_mismatches,
            not unsafe_registered_paths,
            not malformed_db_names,
            allow_recordings == train_dev_union,
            actual_recordings == allow_recordings,
            all(item["count"] == 0 for item in role_pairs.values()),
        ]
    )
    print(json.dumps(output, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
