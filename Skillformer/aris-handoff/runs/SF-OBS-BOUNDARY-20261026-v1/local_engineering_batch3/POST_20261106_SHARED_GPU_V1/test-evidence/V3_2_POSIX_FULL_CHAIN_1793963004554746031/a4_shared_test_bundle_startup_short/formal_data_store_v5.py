"""R03 v5 per-parent numeric store: one .npy group per parent, one manifest per role and kind.

Engineering change only (scale-up design 2026-10-29): records keep exactly the
values, shapes and validity rules of v3. Agents and lanes are zero-padded to the
registered caps (20 and 60) with explicit counts so each record unpacks to the
same arrays as the v3 JSON record. Files are written with allow_pickle=False and
hashed from the exact bytes written; inputs and targets live in separate
directory trees and manifests, so an input reader never receives a target path.

v5 (review 062): only the two large arrays (agents, matrix) are memory-mapped, so
a parent holds two file descriptors; mapped files are pinned by size, mtime,
ctime, inode and device and re-hashed on recheck; manifests are checked for their
exact fields, store, code and control hashes; directory symlinks are refused.
"""
from __future__ import annotations

import hashlib
import io
import json
import os
from pathlib import Path

import numpy as np

from formal_data_boundary_v3 import canonical, digest, read_verified, require

MANIFEST_SCHEMA = "skillformer_formal_manifest_v5"
STORE = "per_parent_npy_v5"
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
MMAP_ARRAYS = frozenset({"agents", "matrix"})
MANIFEST_KEYS = frozenset({"schema", "kind", "role", "parents", "record_count", "freeze_sha256", "control_sha256",
                           "sampling_rule", "code_sha256", "store", "future_validity", "numpy_version",
                           "processor_mapping", "map_scope", "target_validity_source", "actual_pose_nonoverlap"})
ENTRY_KEYS = {"inputs": frozenset({"parent_log", "records", "directory", "files", "exclusions"}),
              "targets": frozenset({"parent_log", "records", "directory", "files"})}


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
    return info.st_size, info.st_mtime_ns, info.st_ctime_ns, info.st_ino, info.st_dev


def _plain_directory(directory):
    """The group directory and its kind directory must not be links; links above the store are allowed."""
    directory = Path(directory)
    for item in (directory, directory.parent):
        real, expected = os.path.realpath(item), os.path.join(os.path.realpath(item.parent), item.name)
        require(not item.is_symlink() and os.path.normcase(real) == os.path.normcase(expected),
                "stored group directory must be a plain directory, not a link")
    require(directory.is_dir(), "stored group directory is missing")
    return directory


def load_group(directory, files, kind, mmap=False):
    """Verify every file's SHA-256 before use; with mmap, only agents/matrix are mapped and pinned."""
    spec = SPECS[kind]
    require(isinstance(files, dict) and set(files) == set(spec), "manifest file list differs from the store spec")
    directory = _plain_directory(directory)
    arrays, identities = {}, {}
    for name in sorted(spec):
        path = directory / (name + ".npy")
        require(not path.is_symlink() and path.is_file(), "stored array must be a regular file: " + name)
        if mmap and name in MMAP_ARRAYS:
            before = _identity(path)
            require(_stream_digest(path) == files[name], "stored array SHA-256 mismatch: " + name)
            array = np.load(path, mmap_mode="r", allow_pickle=False)
            require(_identity(path) == before, "stored array changed while it was verified: " + name)
            identities[name] = (before, files[name])
        else:
            array = np.load(io.BytesIO(read_verified(path, files[name])), allow_pickle=False)
        dtype, tail = spec[name]
        require(array.dtype == np.dtype(dtype) and array.shape[1:] == tail, "stored array dtype/shape differs: " + name)
        arrays[name] = array
    count = len(arrays["record_id"])
    require(all(len(array) == count for array in arrays.values()), "stored arrays disagree on record count")
    return arrays, identities


def recheck_identities(directory, identities):
    """Mapped files must still be the verified bytes: identity and a fresh SHA-256."""
    for name, (identity, sha) in identities.items():
        path = Path(directory) / (name + ".npy")
        require(_identity(path) == identity, "stored array changed after loading: " + name)
        require(_stream_digest(path) == sha, "stored array content changed after loading: " + name)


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


def read_manifest(data, kind, role, control_hashes, parents, code_sha256):
    manifest = json.loads(data)
    require(isinstance(manifest, dict) and set(manifest) == MANIFEST_KEYS, "manifest fields differ from the v5 store")
    require(manifest["schema"] == MANIFEST_SCHEMA and manifest["kind"] == kind and manifest["role"] == role
            and manifest["store"] == STORE, "manifest schema/kind/role/store differs")
    require(manifest["freeze_sha256"] == control_hashes["freeze"] and manifest["sampling_rule"] == "nearest_grid_v3",
            "manifest freeze/sampling rule differs")
    require(all(manifest["control_sha256"].get(key) == control_hashes[key] for key in ("freeze", "parents", "contract")),
            "manifest was produced under different role controls")
    require(manifest["code_sha256"] == code_sha256, "manifest was produced by different reviewed code")
    entries = manifest["parents"]
    require([entry.get("parent_log") for entry in entries] == sorted(parents),
            "manifest must list exactly the approved parents in sorted order")
    for entry in entries:
        require(set(entry) == ENTRY_KEYS[kind] and entry["directory"] == kind + "/" + entry["parent_log"]
                and type(entry["records"]) is int and entry["records"] >= 0, "manifest parent entry differs")
    require(manifest["record_count"] == sum(entry["records"] for entry in entries), "manifest record count differs")
    return manifest
