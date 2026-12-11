"""Fail-closed validation of the local, non-executable K real-input bundle."""
from __future__ import annotations

import hashlib
import importlib
import json
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
BUNDLE = HERE / "STABLE_BUNDLE_V2"
FILES = BUNDLE / "files"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def raw(path):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), "missing/symlink: " + str(path))
    return path.read_bytes()


def sha(path):
    return hashlib.sha256(raw(path)).hexdigest()


def main():
    summary = json.loads(raw(BUNDLE / "SUMMARY.json"))
    finalization = json.loads(raw(BUNDLE / "FINALIZATION_INPUTS_V1.json"))
    template = json.loads(raw(BUNDLE / "K_CONTROL_POLICY_AUTHORIZATION_TEMPLATE_V1.json"))
    require(summary["status"] == "PASS_LOCAL_STABLE_INPUTS_ONLY"
            and summary["server_connected"] is False
            and summary["numeric_arrays_opened"] is False
            and summary["real_policy_modified"] is False
            and summary["K_computed"] is False
            and summary["K_frozen"] is False,
            "summary boundary differs")
    require(finalization["status"] == "LOCAL_STABLE_INPUTS_READY_NOT_AUTHORIZED_NOT_EXECUTABLE"
            and template["status"] == "TEMPLATE_ONLY_NOT_AUTHORIZATION",
            "non-executable status differs")
    stable = finalization["stable_upload_files"]
    require(len(stable) == summary["stable_upload_file_count"], "file count differs")
    for name, item in stable.items():
        path = Path(item["path"])
        require(path.name == name and sha(path) == item["sha256"]
                and path.stat().st_size == item["size_bytes"],
                "stable file pin differs: " + name)
    request = json.loads(raw(FILES / "K_control_request_v1.json"))
    require(template["input_only_K_template"]["request_sha256"] ==
            sha(FILES / "K_control_request_v1.json"), "request template pin differs")
    require(request["data_artifacts"]["D0"]["inputs"]["parent_logs"] ==
            sorted(request["data_artifacts"]["D0"]["inputs"]["parent_logs"])
            and request["data_artifacts"]["A"]["inputs"]["parent_logs"] ==
            sorted(request["data_artifacts"]["A"]["inputs"]["parent_logs"]),
            "role parent order differs")

    # Exercise the reviewed adapter on the exact saved full timelines.  Only
    # timeline metadata is parsed; no numeric array or DB path is opened.
    sys.path.insert(0, str(FILES))
    for name in ("formal_a_lidar_filter_v4", "formal_k_a_filter_integration_v2"):
        sys.modules.pop(name, None)
    adapter = importlib.import_module("formal_k_a_filter_integration_v2")
    binding = json.loads(raw(FILES / "A_filter_binding_v1.json"))
    timelines, provenance = adapter.prepare_binding(
        binding,
        a_manifest_sha256=sha(FILES / "A_role_catalog.json"),
        frozen_a_parents=binding["a_parent_logs"],
        timeline_entries=[{
            "payload": json.loads(raw(FILES / f"timeline_full_run01_b{i}of4.json")),
            "sha256": binding["timeline_payload_sha256"][i - 1],
        } for i in range(1, 5)],
        matching_rule_sha256_actual=sha(FILES / "A_LIDAR_FILTER_MATCHING_RULE_V3.md"),
    )
    require(sorted(timelines) == binding["a_parent_logs"]
            and provenance["selected_frozen_a_record_count"] == 45
            and provenance["non_a_records_retained"] == 0,
            "real A timeline adapter result differs")

    missing_raw = raw(FILES / "missing_ego_pose_gate_report_v1.json")
    missing = json.loads(missing_raw)
    compact = json.dumps(missing, sort_keys=True, ensure_ascii=True,
                         allow_nan=False, separators=(",", ":")).encode()
    require(missing_raw == compact and missing["missing_count"] == 0
            and missing["parents_scanned"] == 352
            and len(missing["scope"]) == 352,
            "missing-pose gate projection differs")
    comparison_raw = raw(FILES / "anchor_comparison_gate_projection_v1.json")
    comparison = json.loads(comparison_raw)
    compact = json.dumps(comparison, sort_keys=True, ensure_ascii=True,
                         allow_nan=False, separators=(",", ":")).encode()
    require(comparison_raw == compact and comparison["difference_count"] == 28770
            and comparison["comparison_complete"] is True,
            "anchor comparison projection differs")
    print(json.dumps({
        "status": "PASS",
        "stable_files": len(stable),
        "D0_parents": len(request["data_artifacts"]["D0"]["inputs"]["parent_logs"]),
        "A_parents": len(request["data_artifacts"]["A"]["inputs"]["parent_logs"]),
        "A_timelines": len(timelines),
        "max_records": finalization["max_records"],
        "K_frozen": False,
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError, ImportError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        raise SystemExit(2)
