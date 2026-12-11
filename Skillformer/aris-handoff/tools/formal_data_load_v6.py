"""R03 v6 loaders: v5 data checks plus a fail-closed extraction-completion gate.

Input readers receive only input manifests and never a target path; A has no
target capability; B fails before any file is opened. Every stored file is
SHA-checked against the authorized manifest before use, the manifest must come
from the same reviewed code and role controls as the loading request, and every
record is checked with the unchanged v3 validate_input_record. Two input readers:
iter_input_parents streams one parent at a time (K), and InputSequence gives
indexed access in the v3 canonical record-ID order (training), memory-mapping
only the two large arrays per parent and re-hashing them on recheck(). Before
any numeric group is opened, v6 requires the final canonical summary.json and
checks that it binds the authorized manifest and the extraction provenance.
The loader itself is separately SHA-pinned by the loading authorization so it
can safely authenticate immutable v5 extraction artifacts without rewriting
their already-published code/provenance hashes.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

from formal_data_boundary_v5 import (SHA, canonical, digest, read_verified, require, validate_frozen_roles,
                                     validate_tools)
from formal_data_load_v3 import AUTHORIZATION_KEYS, validate_input_record
from formal_data_store_v5 import MMAP_ARRAYS, load_group, read_manifest, recheck_identities, unpack_input, unpack_target
from formal_time_grid_v3 import validate_times

FUTURE_VALIDITY = {"A": "UNCHECKED_A_INPUT_ONLY", "D0": "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED",
                   "V0": "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED"}
DESCRIPTOR_MARGIN = 256
SUMMARY_SCHEMA = "skillformer_formal_extract_summary_v5"
SUMMARY_MAX_BYTES = 1 << 20
SUMMARY_KEYS = frozenset({
    "schema", "role", "parents", "records", "exclusions", "input_sha256", "code_sha256",
    "sampling_rule", "store", "numpy_version", "A_future_read", "B_access", "validation_scope",
    "processor_mapping", "map_scope", "target_validity_source", "actual_pose_nonoverlap",
    "inputs_manifest_sha256"})


def _completion_summary(root, role, manifest_data, manifest):
    """Require the final extraction summary and bind it to this manifest before arrays are opened."""
    path = Path(root) / "summary.json"
    require(not path.is_symlink() and path.is_file(), "successful extraction summary is missing")
    require(path.stat().st_size <= SUMMARY_MAX_BYTES, "extraction summary exceeds its size limit")
    data = path.read_bytes()
    summary = json.loads(data)
    expected = SUMMARY_KEYS | ({"targets_manifest_sha256"} if role in {"D0", "V0"} else set())
    require(isinstance(summary, dict) and set(summary) == expected, "extraction summary fields differ")
    require(canonical(summary) == data, "extraction summary is not canonical")
    require(summary["schema"] == SUMMARY_SCHEMA and summary["role"] == role,
            "extraction summary schema/role differs")
    require(type(summary["parents"]) is int and summary["parents"] == len(manifest["parents"])
            and type(summary["records"]) is int and summary["records"] == manifest["record_count"]
            and type(summary["exclusions"]) is int and summary["exclusions"] >= 0,
            "extraction summary counts differ from the manifest")
    require(summary["input_sha256"] == manifest["control_sha256"]
            and summary["code_sha256"] == manifest["code_sha256"],
            "extraction summary provenance differs from the manifest")
    for key in ("sampling_rule", "store", "numpy_version", "processor_mapping", "map_scope",
                "target_validity_source", "actual_pose_nonoverlap"):
        require(summary[key] == manifest[key], "extraction summary differs from the manifest: " + key)
    require(summary["A_future_read"] is False and summary["B_access"] is False
            and summary["validation_scope"] == "extraction only; no training or final G1 authorization",
            "extraction summary completion flags differ")
    require(all(isinstance(summary[name], str) and SHA.fullmatch(summary[name]) is not None
                for name in expected if name.endswith("_manifest_sha256")),
            "extraction summary manifest SHA-256 is invalid")
    key = manifest["kind"] + "_manifest_sha256"
    require(summary[key] == digest(manifest_data), "extraction summary does not bind the authorized manifest")
    return summary


def authenticated_manifest(control_data, control_hashes, *, role, authorization_key, kind):
    """Authenticate the v5 artifact, this v6 loader, and the final completion summary."""
    require(role in {"D0", "V0", "A"}, "B file loading is unavailable")
    require(kind in {"inputs", "targets"} and (kind == "inputs" or role in {"D0", "V0"}),
            "A/B target loading is unavailable")
    require(authorization_key in AUTHORIZATION_KEYS, "engineering permission cannot authorize formal loading")
    require(not (authorization_key == "input_only_K" and kind == "targets"), "K has no target-file capability")
    roles = validate_frozen_roles(control_data, control_hashes)
    require(digest(control_data["request"]) == control_hashes["request"], "request bytes changed")
    policy, request = (json.loads(control_data[name]) for name in ("policy", "request"))
    auth = policy.get(authorization_key, {})
    require(auth.get("authorized") is True and auth.get("request_sha256") == control_hashes["request"],
            "exact file-loading request is not authorized")
    require(auth.get("control_sha256") == {key: control_hashes[key] for key in ("freeze", "parents", "contract")},
            "file-loading authorization has different role controls")
    expiry = datetime.fromisoformat(auth.get("expires_at", ""))
    require(expiry.tzinfo is not None and datetime.now(timezone.utc) < expiry, "file-loading authorization expired")
    require(role in auth.get("roles", []), "role is not authorized for file loading")
    validate_tools(request, auth)
    loader_sha = auth.get("loader_sha256", "")
    require(isinstance(loader_sha, str) and SHA.fullmatch(loader_sha) is not None,
            "exact reviewed v6 loader SHA-256 is required")
    read_verified(Path(__file__).resolve(), loader_sha)
    artifact = request["data_artifacts"][role][kind]
    parents = artifact.get("parent_logs", [])
    require(parents and len(set(parents)) == len(parents) and parents == sorted(parents),
            "artifact parents missing/duplicated")
    require(all(roles.get(parent) == role for parent in parents), "artifact claims B/unlisted/out-of-role parent")
    path = Path(artifact["path"])
    require(path.is_absolute() and path.name == kind + "_manifest.json", "manifest path must be explicit and absolute")
    manifest_data = read_verified(path, artifact["sha256"])
    manifest = read_manifest(manifest_data, kind, role, control_hashes, parents, request["code_sha256"])
    require(manifest["future_validity"] == FUTURE_VALIDITY[role], "manifest validity provenance differs")
    _completion_summary(path.parent, role, manifest_data, manifest)
    return path.parent, manifest


def _input_group(root, entry, mmap):
    arrays, identities = load_group(root / entry["directory"], entry["files"], "inputs", mmap=mmap)
    require(len(arrays["record_id"]) == entry["records"], "stored records differ from the manifest")
    exclusions = entry["exclusions"]
    require(isinstance(exclusions, dict) and set(exclusions) == {"path", "sha256"}
            and exclusions["path"] == "exclusions/" + entry["parent_log"] + ".json", "exclusion entry differs")
    read_verified(root / exclusions["path"], exclusions["sha256"])
    return arrays, identities


def _validated_rows(arrays, parent):
    rows = [validate_input_record(unpack_input(arrays, index, parent), {parent})
            for index in range(len(arrays["record_id"]))]
    keys = [row["record_id"] for row in rows]
    require(keys == sorted(keys) and len(set(keys)) == len(keys), "parent records must be unique and ID-ordered")
    return rows


def iter_input_parents(control_data, control_hashes, *, role, authorization_key):
    """Yield (parent, validated rows) one parent at a time; nothing else stays in memory."""
    root, manifest = authenticated_manifest(control_data, control_hashes, role=role,
                                            authorization_key=authorization_key, kind="inputs")
    for entry in manifest["parents"]:
        arrays, _ = _input_group(root, entry, mmap=False)
        yield entry["parent_log"], _validated_rows(arrays, entry["parent_log"])


def ensure_descriptors(mapped_files):
    """Raise this process's soft open-file limit if the maps need it; refuse if the hard limit is too low."""
    try:
        import resource
    except ImportError:
        return None  # Windows: no per-process descriptor limit applies to file mappings here.
    needed = mapped_files + DESCRIPTOR_MARGIN
    soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
    if soft != resource.RLIM_INFINITY and soft < needed:
        require(hard == resource.RLIM_INFINITY or hard >= needed,
                "open-file hard limit %s is below the %s descriptors the memory maps need" % (hard, needed))
        resource.setrlimit(resource.RLIMIT_NOFILE, (needed, hard))
    return resource.getrlimit(resource.RLIMIT_NOFILE)


class InputSequence:
    """All validated records of a role, indexed in the v3 canonical record-ID order."""

    def __init__(self, control_data, control_hashes, *, role, authorization_key):
        root, manifest = authenticated_manifest(control_data, control_hashes, role=role,
                                                authorization_key=authorization_key, kind="inputs")
        self.role, self.parents = role, [entry["parent_log"] for entry in manifest["parents"]]
        self.descriptor_limit = ensure_descriptors(len(MMAP_ARRAYS) * len(self.parents))
        self._groups, self._identities, index = [], [], []
        for number, entry in enumerate(manifest["parents"]):
            arrays, identities = _input_group(root, entry, mmap=True)
            rows = _validated_rows(arrays, entry["parent_log"])  # One full validation pass, then discarded.
            index.extend((row["record_id"], number, position) for position, row in enumerate(rows))
            del rows
            self._groups.append(arrays)
            self._identities.append((root / entry["directory"], identities))
        index.sort()
        require(len({key for key, _, _ in index}) == len(index), "duplicate input record ID")
        self.record_ids = [key for key, _, _ in index]
        self._index = [(number, position) for _, number, position in index]

    def __len__(self):
        return len(self._index)

    def __getitem__(self, item):
        if isinstance(item, slice):
            return [self[i] for i in range(*item.indices(len(self)))]
        number, position = self._index[item]
        return validate_input_record(unpack_input(self._groups[number], position, self.parents[number]),
                                     {self.parents[number]})

    def __iter__(self):
        return (self[i] for i in range(len(self)))

    def mapped_arrays(self):
        return sum(isinstance(array, np.memmap) for group in self._groups for array in group.values())

    def timing(self, item):
        number, position = self._index[item]
        arrays = self._groups[number]
        return {"record_id": self.record_ids[item], "parent_log": self.parents[number],
                "anchor_timestamp_us": int(arrays["anchor_timestamp_us"][position]),
                "anchor_pose_timestamp_us": int(arrays["anchor_pose_timestamp_us"][position]),
                "history_lidar_timestamps_us": [int(v) for v in arrays["history_lidar_timestamps_us"][position]],
                "history_pose_timestamps_us": [int(v) for v in arrays["history_pose_timestamps_us"][position]]}

    def recheck(self):
        for directory, identities in self._identities:
            recheck_identities(directory, identities)

    def close(self):
        """Release the memory maps; required before the files can be deleted on Windows."""
        self._groups = []


def load_targets(control_data, control_hashes, *, role, authorization_key, inputs):
    """D0/V0 only; returns float32 targets aligned to inputs.record_ids, with the v3 timing checks."""
    require(role in {"D0", "V0"}, "targets are available only to D0/V0")
    require(isinstance(inputs, InputSequence) and inputs.role == role, "targets need this role's input sequence")
    root, manifest = authenticated_manifest(control_data, control_hashes, role=role,
                                            authorization_key=authorization_key, kind="targets")
    require([entry["parent_log"] for entry in manifest["parents"]] == inputs.parents, "input/target parents differ")
    rows = {}
    for entry in manifest["parents"]:
        arrays, _ = load_group(root / entry["directory"], entry["files"], "targets")
        require(len(arrays["record_id"]) == entry["records"], "stored targets differ from the manifest")
        for index in range(len(arrays["record_id"])):
            row = unpack_target(arrays, index)
            require(row["record_id"] not in rows, "target identity is duplicated")
            require(row["xy"].shape == (30, 2) and np.isfinite(row["xy"]).all(), "target must be finite 30x2 meters")
            rows[row["record_id"]] = row
    require(set(rows) == set(inputs.record_ids), "target/input valid-record sets differ")
    previous_end = {}
    timings = [inputs.timing(i) for i in range(len(inputs))]
    for timing in sorted(timings, key=lambda row: (row["parent_log"], row["anchor_timestamp_us"])):
        target = rows[timing["record_id"]]
        anchor = {"timestamp_us": timing["anchor_timestamp_us"], "pose_timestamp_us": timing["anchor_pose_timestamp_us"]}
        history = [{"timestamp_us": lidar, "pose_timestamp_us": pose} for lidar, pose in
                   zip(timing["history_lidar_timestamps_us"], timing["history_pose_timestamps_us"])]
        future = [{"timestamp_us": lidar, "pose_timestamp_us": pose} for lidar, pose in
                  zip(target["lidar_timestamps_us"], target["pose_timestamps_us"])]
        reason = validate_times(anchor, history, future, previous_end.get(timing["parent_log"]))
        require(reason is None, reason)
        previous_end[timing["parent_log"]] = future[-1]["pose_timestamp_us"]
    return np.stack([rows[key]["xy"] for key in inputs.record_ids]) if rows else np.zeros((0, 30, 2), np.float32)

