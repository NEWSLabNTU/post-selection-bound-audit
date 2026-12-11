"""Local, metadata-only engineering validator for input-only A batches.

This validator never opens numeric arrays.  It uses the SHA-pinned parent
receipt tool (which, at issuance, enforced ``summary['A_future_read'] is
False``), recomputes the extractor grid from the pinned timeline, and requires
inputs-only provenance.  It does not perform K filtering or scientific work.

``A_future_read=False`` has the approved narrow meaning: no future coordinates,
headings, object data or targets were read.  It does not deny the disclosed
future lidar/ego-pose timestamp metadata used by timeline integrity and anchor
construction.  Cross-shard timestamp conflicts and non-integer timestamps may
abort a parent; a missing ego-pose row removes that frame from the timeline.
"""
from __future__ import annotations

import hashlib
import json
import os
import stat
import sys
import types
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
EXTRACTOR_V5_SHA256 = "32895ddfeed253cc9c068f03d71714968e9031f832a94f3bbabee506669a4a44"
SPEC_KEYS = frozenset({
    "schema", "contract_id", "batch_summary", "receipt_tool", "receipts",
    "created_at_utc",
})
ROW_KEYS = frozenset({"parent_log", "receipt", "timeline"})


class Refused(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True) + "\n").encode("ascii")


def read_pin(pin, what, *, canonical_required=True, max_bytes=32 << 20):
    require(isinstance(pin, dict) and set(pin) == {"path", "sha256"}
            and isinstance(pin["sha256"], str) and len(pin["sha256"]) == 64,
            what + " pin differs")
    path = Path(pin["path"])
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            what + " is not an absolute plain file")
    info = os.lstat(path)
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1
            and 0 < info.st_size <= max_bytes, what + " file identity/size differs")
    raw = path.read_bytes()
    require(digest(raw) == pin["sha256"], what + " SHA-256 differs")
    value = json.loads(raw)
    if canonical_required:
        require(canonical(value) == raw, what + " is not canonical JSON")
    return value, raw


def load_receipt_tool(pin):
    path = Path(pin["path"])
    raw = path.read_bytes()
    require(digest(raw) == pin["sha256"], "receipt tool SHA-256 differs")
    module = types.ModuleType("_skillformer_a_acceptance_receipt_tool")
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[module.__name__] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(module.__name__) is module:
            del sys.modules[module.__name__]
        raise
    require(callable(getattr(module, "load_receipt", None)),
            "receipt tool lacks load_receipt")
    return module


def extractor_grid(timeline_pin, parent):
    timeline, _ = read_pin(timeline_pin, "timeline evidence", canonical_required=False)
    rows = [row for row in timeline.get("recordings", [])
            if row.get("recording_id") == parent]
    require(len(rows) == 1, "timeline does not contain exactly one parent row")
    value = rows[0].get("timeline", {})
    origin = value.get("origin_us")
    last = value.get("last_frame_us")
    require(type(origin) is int and type(last) is int and last >= origin,
            "timeline origin/last-frame identity differs")
    return ((last - origin) // 5_000_000) + 1, origin, last


def validate_a_receipt(value, parent, grid_count):
    require(value.get("status") == "ENGINEERING_ACCEPTED"
            and value.get("role") == "A"
            and value.get("parent_log") == parent,
            "A receipt identity/status differs")
    require(type(value.get("records")) is int and value["records"] >= 0
            and type(value.get("exclusion_count")) is int
            and value["exclusion_count"] >= 0
            and value["records"] + value["exclusion_count"] == grid_count,
            "A records plus exclusions do not equal the extractor grid")
    require(set(value.get("manifests", {})) == {"inputs"},
            "A receipt is not inputs-only or exposes a targets manifest")
    require(value.get("code_sha256", {}).get("formal_data_extract_v5.py")
            == EXTRACTOR_V5_SHA256,
            "A receipt does not pin the approved inputs-only extractor v5")
    require(value.get("provenance", {}).get("target_validity_source")
            == "UNCHECKED_A_INPUT_ONLY",
            "A future-validity provenance differs")
    require(value.get("numeric_arrays_read_by_receipt") is False
            and value.get("arrays_checked") is False
            and value.get("scientific_conclusion") is False,
            "A receipt claims array access or a scientific conclusion")
    artifacts = value.get("numeric_artifacts")
    require(isinstance(artifacts, list)
            and all("/inputs/" in row.get("path", "").replace("\\", "/")
                    for row in artifacts),
            "A receipt contains a non-input numeric artifact")


def validate(spec_path, spec_sha, output):
    spec, _ = read_pin({"path": str(Path(spec_path)), "sha256": spec_sha},
                       "A acceptance spec")
    require(set(spec) == SPEC_KEYS
            and spec["schema"] == "skillformer_a_batch_acceptance_spec_v1"
            and spec["contract_id"] == CONTRACT
            and isinstance(spec["receipts"], list) and spec["receipts"],
            "A acceptance spec identity differs")
    tool = load_receipt_tool(spec["receipt_tool"])
    summary, _ = read_pin(spec["batch_summary"], "A batch summary")
    require(summary.get("schema") == "skillformer_scaleout_batch_driver_summary_v6"
            and summary.get("role") == "A"
            and summary.get("status")
                == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED"
            and summary.get("reason") is None
            and summary.get("retry_performed") is False
            and summary.get("automatic_cleanup_performed") is False,
            "A batch summary identity/status differs")
    parents = []
    results = []
    for row in spec["receipts"]:
        require(isinstance(row, dict) and set(row) == ROW_KEYS,
                "A receipt row fields differ")
        parent = row["parent_log"]
        require(parent not in parents, "A receipt parent is duplicated")
        receipt, raw = tool.load_receipt(row["receipt"]["path"],
                                         row["receipt"]["sha256"])
        require(digest(raw) == row["receipt"]["sha256"],
                "A receipt SHA-256 differs after tool validation")
        grid_count, origin, last = extractor_grid(row["timeline"], parent)
        validate_a_receipt(receipt, parent, grid_count)
        parents.append(parent)
        results.append({
            "parent_log": parent,
            "records": receipt["records"],
            "exclusions": receipt["exclusion_count"],
            "extractor_grid": grid_count,
            "timeline_origin_us": origin,
            "timeline_last_frame_us": last,
            "inputs_only": True,
            "targets_manifest_absent_from_receipt": True,
            "targets_absence_basis": (
                "pinned extractor-v5 role-A branch plus a new output root; "
                "the acceptance receipt did not enumerate the remote directory"
            ),
            "A_future_read_enforced_by_pinned_receipt_tool_at_issuance": True,
            "future_validity": "UNCHECKED_A_INPUT_ONLY",
        })
    require(summary.get("planned_parents") == parents
            and summary.get("accepted_parents") == parents
            and [event.get("parent_log") for event in summary.get("events", [])]
                == parents,
            "A batch actual parent order differs")
    result = {
        "schema": "skillformer_a_batch_acceptance_validation_v1",
        "contract_id": CONTRACT,
        "status": "A_INPUT_ONLY_BATCH_ENGINEERING_ACCEPTED_LOCAL_ONLY",
        "parents": results,
        "batch_summary_sha256": spec["batch_summary"]["sha256"],
        "receipt_tool_sha256": spec["receipt_tool"]["sha256"],
        "extractor_v5_sha256": EXTRACTOR_V5_SHA256,
        "A_future_read_field_meaning": (
            "no future coordinates, headings, object data or targets were read; "
            "future timestamp metadata is disclosed and not denied"
        ),
        "timestamp_method_disclosure": {
            "future_lidar_timestamps_are_structural_timeline_inputs": True,
            "future_ego_pose_timestamps_may_be_read_for_integrity_and_time_grid": True,
            "cross_shard_timestamp_conflict_may_abort_parent": True,
            "non_integer_timestamp_may_abort_parent": True,
            "missing_ego_pose_row_removes_frame_from_timeline": True,
        },
        "numeric_arrays_opened": False,
        "server_connected": False,
        "K_filter_run": False,
        "scientific_analysis": False,
        "authorizes_next_batch": False,
        "created_at_utc": spec["created_at_utc"],
    }
    output = Path(output)
    require(output.is_absolute() and output.suffix == ".json"
            and output.parent.is_dir() and not os.path.lexists(output),
            "output must be a new absolute JSON file")
    with open(output, "xb") as handle:
        handle.write(canonical(result))
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 3,
                "usage: validate_a_batch_acceptance_v1.py SPEC SPEC_SHA OUTPUT")
        value = validate(argv[0], argv[1], argv[2])
    except (Refused, RuntimeError, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": value["status"],
                      "parent_count": len(value["parents"])}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
