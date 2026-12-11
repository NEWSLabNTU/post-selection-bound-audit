"""Static controls shared by the replay worker, gate and readback."""
import json
import re
from pathlib import PurePosixPath

START, END, TOTAL, SIZE = 14400, 14676, 19200, 32
SEEDS = (1001, 1002, 1003)
CAP = 8 << 20
LIMITS = {"seconds": 3600, "output_bytes": CAP, "gpu_memory_cap_mib": 7168}
FILES = {"replay/diag.json": 64 << 10, "replay/steps.jsonl": CAP}
SCOPE = "read only the pinned raw replay snapshot and selected D0 training rows; diagnostic replay only, no retry"
RETURN_SCOPE = "read replay/diag.json and replay/steps.jsonl as optional raw diagnostic bytes (8 MiB combined)"
SOURCE_TASK = "a4_raw_diag_task_20261106_v2"
ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
SNAPSHOT = ROOT + "/" + SOURCE_TASK + "/progress/last_validation_state.pt"
SNAPSHOT_CAP = 128 << 20
SNAPSHOT_SCOPE = "stat and SHA-256 the fixed source raw validation snapshot after upload; read only"
BATCH_SHA = "af58078f32164c24dcd10ee7d8d88a0261c435d2a813ed76b0cdbd7aaf8a849b"
REFERENCE_SHA = "399dc4ad8d12e317993dab320fc0daeeada8c8bfc0c611e8fc2ee38c9c1ffd1f"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def valid_sha(value):
    return isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value) is not None and value != "0" * 64


def validate(request, bundle_root):
    replay = request.get("diag_replay")
    require(isinstance(replay, dict)
            and set(replay) == {"snapshot", "snapshot_upload", "batches", "reference", "start_step", "end_step"},
            "explicit replay scope required")
    require(request.get("calibration_stage") == "raw" and request.get("diagnostic_observation") is True
            and request.get("not_confirmatory") is True and request.get("limits") == LIMITS,
            "replay is restricted to the separately approved raw diagnostic")
    spec = request["training"]
    require(spec["kind"] == "s6" and spec["head"] == "raw_waypoint" and spec["q"] == "full"
            and spec["seed"] == SEEDS[0] and spec["updates"] == TOTAL and spec["learning_rate"] == 3e-4
            and spec["resume"] is False, "registered raw configuration differs")
    require(replay["start_step"] == START and replay["end_step"] == END, "replay window differs")
    snap = replay["snapshot"]
    require(isinstance(snap, dict) and set(snap) == {"path", "sha256"}
            and snap["path"] == SNAPSHOT and valid_sha(snap["sha256"]),
            "snapshot must be pinned by its actual SHA before approval")
    source = replay["snapshot_upload"]
    require(isinstance(source, dict) and set(source) == {"entry", "plan_sha256", "receipt_sha256", "evidence"}
            and source["entry"] == "a4_raw_replay_bundle_20261107_v2"
            and valid_sha(source["plan_sha256"]) and valid_sha(source["receipt_sha256"]),
            "snapshot upload receipt binding required")
    validate_snapshot(source["evidence"])
    require(source["evidence"]["sha256"] == snap["sha256"], "snapshot upload SHA differs")
    bundle = PurePosixPath(bundle_root)
    for key, name, sha in (("batches", "replay_batches.jsonl", BATCH_SHA),
                           ("reference", "replay_reference.jsonl", REFERENCE_SHA)):
        require(replay[key] == {"path": str(bundle / name), "sha256": sha}, "replay evidence pin differs")
    return replay


def validate_snapshot(value):
    require(isinstance(value, dict) and set(value) == {"path", "sha256", "size_bytes", "mtime_ns"}
            and value["path"] == SNAPSHOT and valid_sha(value["sha256"])
            and type(value["size_bytes"]) is int and 0 < value["size_bytes"] <= SNAPSHOT_CAP
            and type(value["mtime_ns"]) is int and value["mtime_ns"] > 0, "snapshot receipt evidence differs")
    return value


def parse_batches(raw):
    rows = [json.loads(line) for line in raw.splitlines()]
    require([r["step"] for r in rows] == list(range(START + 1, END + 1)), "replay batch range differs")
    for row in rows:
        require(set(row) == {"step", "d0_indices", "record_ids"}
                and len(row["d0_indices"]) == len(row["record_ids"]) == SIZE
                and all(type(i) is int and 0 <= i < 60830 for i in row["d0_indices"])
                and all(valid_sha(value) for value in row["record_ids"]), "replay batch contents differ")
    return rows


def parse_reference(raw):
    rows = [json.loads(line) for line in raw.splitlines()]
    ref = {r["step"]: r for r in rows if START < r["step"] <= END}
    require(set(ref) == {14500, 14600, END}, "original overlap records differ")
    return ref
