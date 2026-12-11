"""R03 v4 per-parent numeric store: one .npy group per parent, one manifest per role and kind.

Engineering change only (scale-up design 2026-10-29): records keep exactly the
values, shapes and validity rules of v3. Agents and lanes are zero-padded to the
registered caps (20 and 60) with explicit counts so each record unpacks to the
same arrays as the v3 JSON record. Files are written with allow_pickle=False
and hashed from the exact bytes written; inputs and targets live in separate
directory trees and manifests, so an input reader never receives a target path.
"""
from __future__ import annotations

import hashlib
import io
import json
import os
from pathlib import Path

import numpy as np

from formal_data_boundary_v3 import canonical, digest, read_verified, require

MANIFEST_SCHEMA = "skillformer_formal_manifest_v4"
MAX_AGENTS, MAX_LANES = 20, 60
INPUT_SPEC = {
    "record_id": ("<U64", ()), "anchor_timestamp_us": ("<i8", ()), "anchor_pose_timestamp_us": ("<i8", ()),
    "history_lidar_timestamps_us": ("<i8", (20,)), "history_pose_timestamps_us": ("<i8", (20,)),
    "ego_global_pose": ("<f8", (3,)), "agent_count": ("<i8", ()), "lane_count": ("<i8", ()),
    "agents": ("<f4", (MAX_AGENTS, 20, 9)), "agent_valid_mask": ("|b1", (MAX_AGENTS, 20)),
    "matrix": ("<f4", (MAX_LANES, 20, 32)), "map_valid_mask": ("|b1", (MAX_LANES, 20))}
TARGET_SPEC = {"record_id": ("<U64", ()), "xy": ("<f4", (30, 2)),
               "lidar_timestamps_us": ("<i8", (30,)), "pose_timestamps_us": ("<i8", (30,))}
SPECS = {"inputs": INPUT_SPEC, "targets": TARGET_SPEC}


def empty(spec, count):
    return {name: np.zeros((count,) + tail, dtype=dtype) for name, (dtype, tail) in spec.items()}


def pack_inputs(rows):
    """Rows are already validated v3 input records (float32 arrays, Python-int timestamps)."""
    out = empty(INPUT_SPEC, len(rows))
    for index, row in enumerate(rows):
        agents, matrix = np.asarray(row["agents"], np.float32), np.asarray(row["matrix"], np.float32)
        a, lanes = len(agents), len(matrix)
        require(1 <= a <= MAX_AGENTS and lanes <= MAX_LANES, "record exceeds the registered agent/lane caps")
        for name in ("record_id", "anchor_timestamp_us", "anchor_pose_timestamp_us", "history_lidar_timestamps_us",
                     "history_pose_timestamps_us", "ego_global_pose"):
            out[name][index] = row[name]
        out["agent_count"][index], out["lane_count"][index] = a, lanes
        out["agents"][index, :a] = agents
        out["agent_valid_mask"][index, :a] = np.asarray(row["agent_valid_mask"], bool)
        out["matrix"][index, :lanes] = matrix
        out["map_valid_mask"][index, :lanes] = np.asarray(row["map_valid_mask"], bool)
    return out


def pack_targets(rows):
    out = empty(TARGET_SPEC, len(rows))
    for index, row in enumerate(rows):
        for name in TARGET_SPEC:
            out[name][index] = row[name]
    return out


def unpack_input(arrays, index, parent):
    """One record as the v3 loader saw it, before validate_input_record."""
    a, lanes = int(arrays["agent_count"][index]), int(arrays["lane_count"][index])
    require(1 <= a <= MAX_AGENTS and 0 <= lanes <= MAX_LANES, "stored agent/lane count outside the caps")
    for name, count in (("agents", a), ("agent_valid_mask", a), ("matrix", lanes), ("map_valid_mask", lanes)):
        require(not np.any(arrays[name][index, count:]), "padding beyond the stored count must be zero")
    return {"record_id": str(arrays["record_id"][index]), "parent_log": parent,
            "anchor_timestamp_us": int(arrays["anchor_timestamp_us"][index]),
            "anchor_pose_timestamp_us": int(arrays["anchor_pose_timestamp_us"][index]),
            "history_lidar_timestamps_us": [int(v) for v in arrays["history_lidar_timestamps_us"][index]],
            "history_pose_timestamps_us": [int(v) for v in arrays["history_pose_timestamps_us"][index]],
            "ego_global_pose": np.array(arrays["ego_global_pose"][index], dtype=np.float64),
            "agents": arrays["agents"][index, :a], "agent_valid_mask": np.array(arrays["agent_valid_mask"][index, :a]),
            "matrix": arrays["matrix"][index, :lanes], "map_valid_mask": np.array(arrays["map_valid_mask"][index, :lanes])}


def unpack_target(arrays, index):
    return {"record_id": str(arrays["record_id"][index]), "xy": np.array(arrays["xy"][index], dtype=np.float32),
            "lidar_timestamps_us": [int(v) for v in arrays["lidar_timestamps_us"][index]],
            "pose_timestamps_us": [int(v) for v in arrays["pose_timestamps_us"][index]]}


def npy_bytes(array):
    buffer = io.BytesIO()
    np.save(buffer, array, allow_pickle=False)
    return buffer.getvalue()


def write_group(directory, arrays, kind):
    spec = SPECS[kind]
    require(set(arrays) == set(spec), "array group fields differ from the store spec")
    count = len(arrays["record_id"])
    for name, (dtype, tail) in spec.items():
        require(arrays[name].dtype == np.dtype(dtype) and arrays[name].shape == (count,) + tail,
                "array dtype/shape differs from the store spec: " + name)
    directory = Path(directory)
    directory.mkdir(parents=False, exist_ok=False)
    files = {}
    for name in sorted(spec):
        data = npy_bytes(arrays[name])
        with open(directory / (name + ".npy"), "xb") as handle:
            handle.write(data)
        files[name] = digest(data)
    return files


def _stream_digest(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 22), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def _identity(path):
    info = os.lstat(path)
    return info.st_size, info.st_mtime_ns, info.st_ino


def load_group(directory, files, kind, mmap=False):
    """Verify every file's SHA-256 before use; mmap groups also pin size/mtime/inode."""
    spec = SPECS[kind]
    require(isinstance(files, dict) and set(files) == set(spec), "manifest file list differs from the store spec")
    arrays, identities = {}, {}
    for name in sorted(spec):
        path = Path(directory) / (name + ".npy")
        require(not path.is_symlink() and path.is_file(), "stored array must be a regular file: " + name)
        if mmap:
            before = _identity(path)
            require(_stream_digest(path) == files[name], "stored array SHA-256 mismatch: " + name)
            array = np.load(path, mmap_mode="r", allow_pickle=False)
            require(_identity(path) == before, "stored array changed while it was verified: " + name)
            identities[name] = before
        else:
            array = np.load(io.BytesIO(read_verified(path, files[name])), allow_pickle=False)
        dtype, tail = spec[name]
        require(array.dtype == np.dtype(dtype) and array.shape[1:] == tail, "stored array dtype/shape differs: " + name)
        arrays[name] = array
    count = len(arrays["record_id"])
    require(all(len(array) == count for array in arrays.values()), "stored arrays disagree on record count")
    return arrays, identities


def recheck_identities(directory, identities):
    for name, expected in identities.items():
        require(_identity(Path(directory) / (name + ".npy")) == expected, "stored array changed after loading: " + name)


def manifest_bytes(kind, role, common, parents):
    """parents: sorted list of {parent_log, records, files[, exclusions_sha256]}; paths are fixed by kind/parent."""
    entries = []
    for entry in parents:
        row = {"parent_log": entry["parent_log"], "records": entry["records"],
               "directory": kind + "/" + entry["parent_log"], "files": entry["files"]}
        if kind == "inputs":
            row["exclusions"] = {"path": "exclusions/" + entry["parent_log"] + ".json",
                                 "sha256": entry["exclusions_sha256"]}
        entries.append(row)
    return canonical(dict(common, schema=MANIFEST_SCHEMA, kind=kind, role=role, parents=entries,
                          record_count=sum(entry["records"] for entry in parents)))


def read_manifest(data, kind, role, freeze_sha256, parents):
    manifest = json.loads(data)
    require(isinstance(manifest, dict) and manifest.get("schema") == MANIFEST_SCHEMA and manifest.get("kind") == kind
            and manifest.get("role") == role, "manifest schema/kind/role differs")
    require(manifest.get("freeze_sha256") == freeze_sha256 and manifest.get("sampling_rule") == "nearest_grid_v3",
            "manifest freeze/sampling rule differs")
    entries = manifest.get("parents", [])
    require([entry.get("parent_log") for entry in entries] == sorted(parents),
            "manifest must list exactly the approved parents in sorted order")
    for entry in entries:
        require(entry.get("directory") == kind + "/" + entry["parent_log"] and type(entry.get("records")) is int
                and entry["records"] >= 0, "manifest parent entry differs")
    require(manifest.get("record_count") == sum(entry["records"] for entry in entries), "manifest record count differs")
    return manifest
