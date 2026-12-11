"""Shared read-only input loading and pure five-file index assembly/sizing.

No RPC, SQLite or filesystem writes. Pure functions accept already loaded data.
"""
from __future__ import annotations

import hashlib
import json
import os
import pickle
from pathlib import Path

from reservation_semantics_v1 import reservation_for_logical_limit

INDEX_FILES = ("dataset_summary.pkl", "dataset_mapping.pkl", "scene_manifest.json",
               "conversion_binding.json", "production_manifest.json")
INDEX_POLICY = "five-file-rounded-plus-margin-v1"


class IndexRejected(RuntimeError):
    pass


def identity(row):
    return str(row["recording_id"]), int(row["actual_anchor_timestamp_us"])


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def ordered_names_sha256(names):
    return digest(encoded(list(names)))


def read_recording_inputs(completed, expected_tree_hashes=None):
    """Read only the explicitly listed recording roots; hash all files once.

    The whole-tree algorithm equals the existing writer's sha256_manifest.
    expected_tree_hashes is used by index-only for original ledger commits.
    """
    snapshots = []
    for record in completed:
        root = Path(record["output_root"])
        if not root.is_dir() or any(p.is_symlink() for p in (root, *root.parents)):
            raise IndexRejected("source recording root missing/symlink")
        entries = list(root.rglob("*"))
        if any(p.is_symlink() or not (p.is_dir() or p.is_file()) for p in entries):
            raise IndexRejected("source recording contains symlink/special entry")
        hashes, objects = {}, {}
        tree_hash = hashlib.sha256()
        for path in sorted(p for p in entries if p.is_file()):
            name = path.relative_to(root).as_posix()
            tree_hash.update(name.encode() + b"\0")
            file_hash = hashlib.sha256()
            saved = bytearray() if name in ("production_manifest.json", "dataset_summary.pkl", "dataset_mapping.pkl") else None
            with path.open("rb") as handle:
                for block in iter(lambda: handle.read(1 << 20), b""):
                    tree_hash.update(block)
                    file_hash.update(block)
                    if saved is not None:
                        saved.extend(block)
            hashes[name] = file_hash.hexdigest()
            if saved is not None:
                objects[name] = bytes(saved)
        if expected_tree_hashes is not None and tree_hash.hexdigest() != expected_tree_hashes[str(root)]:
            raise IndexRejected("source recording tree differs from original committed hash")
        snapshots.append({"receipt": record, "manifest": json.loads(objects["production_manifest.json"]),
            "summary": pickle.loads(objects["dataset_summary.pkl"]),
            "mapping": pickle.loads(objects["dataset_mapping.pkl"]), "file_hashes": hashes})
    return snapshots


def aggregate_index_payloads(batch_id, batch_rows, snapshots, index_root, plan_sha256, spec_sha256):
    """Pure in-memory assembly. Preserve frozen order and original metadata.

    Pickle bytes may vary with set iteration; semantic equality and explicit key
    order are required, not equality to an earlier serialization's byte hash.
    """
    source_ids = [identity(row) for row in batch_rows]
    if not source_ids or len(set(source_ids)) != len(source_ids):
        raise IndexRejected("empty/duplicate frozen batch identity")
    grouped = {}
    for row in batch_rows:
        grouped.setdefault(str(row["recording_id"]), []).append(identity(row))
    if [x["receipt"]["recording_id"] for x in snapshots] != list(grouped):
        raise IndexRejected("source recording order/completeness mismatch")
    by_id, names, completed = {}, set(), []
    for snapshot in snapshots:
        receipt, manifest = snapshot["receipt"], snapshot["manifest"]
        summary, mapping = snapshot["summary"], snapshot["mapping"]
        published = manifest["published"]
        if [identity(row) for row in published] != grouped[receipt["recording_id"]]:
            raise IndexRejected("source recording identity order/completeness mismatch")
        if list(summary) != [r["export_name"] for r in published] or list(mapping) != list(summary):
            raise IndexRejected("recording summary/mapping key order mismatch")
        for row in published:
            key, name = identity(row), row["export_name"]
            if key in by_id or name in names:
                raise IndexRejected("duplicate published identity/export across recordings")
            if Path(name).name != name or name in (".", "..") or mapping[name] != "scenarios":
                raise IndexRejected("unexpected recording mapping")
            if snapshot["file_hashes"].get("scenarios/" + name) != row["sha256"]:
                raise IndexRejected("published scene hash mismatch")
            path = Path(receipt["output_root"]) / "scenarios" / name
            by_id[key] = (row, path, summary[name])
            names.add(name)
        completed.append(receipt)
    if set(by_id) != set(source_ids):
        raise IndexRejected("batch identity closure mismatch")
    summary, mapping, scenes, bound = {}, {}, [], []
    for source in batch_rows:
        row, path, metadata = by_id[identity(source)]
        name = row["export_name"]
        if row["scenario_id"] != str(source["start_token"]):
            raise IndexRejected("scenario-to-start-token mapping mismatch")
        summary[name] = metadata
        mapping[name] = Path(os.path.relpath(path.parent, index_root)).as_posix()
        scenes.append({**row, "path": str(path)})
        bound.append({**source, "scenario_id": row["scenario_id"], "export_name": name})
    manifest = {"schema": "task-c-recording-batch-manifest-v1", "batch_id": batch_id,
                "plan_sha256": plan_sha256, "dispatch_spec_sha256": spec_sha256,
                "identity_count": len(scenes), "scenes": scenes, "recording_commits": completed}
    return {"dataset_summary.pkl": pickle.dumps(summary, protocol=pickle.HIGHEST_PROTOCOL),
            "dataset_mapping.pkl": pickle.dumps(mapping, protocol=pickle.HIGHEST_PROTOCOL),
            "scene_manifest.json": encoded({"batch_id": batch_id, "scenes": scenes}),
            "conversion_binding.json": encoded({"schema": "task-d-train-c-bound-v0.1", "batch_id": batch_id, "rows": bound}),
            "production_manifest.json": encoded(manifest)}


def index_reservation(payloads, *, maximum_reservation_bytes, allocation_quantum=4096, artifact_margin=65536):
    """Pure reservation-domain result: directory + SUM(each rounded file+margin).

    Writer margins are transient per authorization, NOT cumulative actual usage.
    Summing all five margins is the explicitly selected conservative policy.
    No final/recursive application of the shared logical sizing function.
    """
    if list(payloads) != list(INDEX_FILES) or any(type(v) is not bytes for v in payloads.values()):
        raise IndexRejected("exact ordered five byte payloads required")
    if (allocation_quantum, artifact_margin) != (4096, 65536):
        raise IndexRejected("registered 4 KiB/64 KiB policy required")
    if type(maximum_reservation_bytes) is not int or maximum_reservation_bytes <= 0:
        raise IndexRejected("explicit positive integer maximum_reservation_bytes required")
    files = []
    for name, data in payloads.items():
        size = reservation_for_logical_limit(logical_limit_bytes=len(data),
            allocation_quantum_bytes=allocation_quantum, artifact_margin_bytes=artifact_margin)
        files.append({"name": name, "payload_sha256": digest(data), **size.as_dict()})
    required = allocation_quantum + sum(x["reservation_bytes"] for x in files)
    if required > maximum_reservation_bytes:
        raise IndexRejected(f"INDEX_MAX_BEFORE_RESERVE: required={required} maximum={maximum_reservation_bytes}")
    return {"policy": INDEX_POLICY, "files": files, "directory_allowance_bytes": allocation_quantum,
            "required_reservation_bytes": required, "maximum_reservation_bytes": maximum_reservation_bytes,
            "logical_payload_bytes": sum(len(v) for v in payloads.values()),
            "physical_upper_bound_claim": False}
