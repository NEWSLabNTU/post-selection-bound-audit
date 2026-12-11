"""D-owned expectation builder. It validates a chosen sample; it never selects it."""
from __future__ import annotations

import collections
import csv
import gzip
import hashlib
import json
from pathlib import Path


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def build_expectations(*, a_list: Path, a_sha256: str, sample: dict,
                       batch_id: str, batch_identities: set[tuple[str, int]]) -> dict:
    """Return complete A identities with dynamic counts; reject ambiguous input."""
    if file_sha256(a_list) != a_sha256:
        raise ValueError("frozen A list hash mismatch")
    if sample.get("batch_id") != batch_id:
        raise ValueError("sample belongs to another batch")
    rows = sample.get("anchors")
    if not isinstance(rows, list) or not rows:
        raise ValueError("sample must contain explicitly selected frozen anchors")
    keys = [(str(row["recording_id"]), int(row["actual_anchor_timestamp_us"]))
            for row in rows]
    if len(set(keys)) != len(keys) or not set(keys) <= batch_identities:
        raise ValueError("duplicate sample identity or identity outside this batch")
    wanted = set(keys)
    matched = {}
    with gzip.open(a_list, "rt", encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            key = (str(row["recording_id"]), int(row["actual_anchor_timestamp_us"]))
            if key not in wanted:
                continue
            if key in matched:
                raise ValueError("duplicate anchor in frozen A list")
            ids = json.loads(row["eligible_vehicle_track_ids_json"])
            if len(ids) != int(row["eligible_vehicle_target_count"]):
                raise ValueError("A target count does not match its complete target list")
            if len(set(ids)) != len(ids):
                raise ValueError("A contains duplicate target identities")
            matched[key] = [str(item) for item in ids]
    if set(matched) != wanted:
        raise ValueError("sample identity absent from frozen A list")
    targets = []
    for row, key in zip(rows, keys):
        if "eligible_vehicle_track_ids_json" in row:
            if json.loads(row["eligible_vehicle_track_ids_json"]) != matched[key]:
                raise ValueError("sample targets differ from frozen A")
        targets.extend((key[0], key[1], target) for target in matched[key])
    counts = collections.Counter(targets)
    if any(value != 1 for value in counts.values()):
        raise ValueError("duplicate complete expected identity")
    return {
        "batch_id": batch_id,
        "a_sha256": a_sha256,
        "anchor_count": len(keys),
        "target_count": len(targets),
        "expected_ego_training_targets": sum("ego" in matched[key] for key in keys),
        "scene_sdc_mappings_expected": len(keys),
        "training_identities": sorted(targets),
        "sample_identities": keys,
        "selection_performed": False,
    }
