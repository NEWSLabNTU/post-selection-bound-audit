"""Create a fail-closed engineering receipt for one accepted parent extraction.

Version 3 accepts the supervisor v5 writer's real indented JSON format after an
exact SHA check, and pins plus validates the actual stat/map report files.  It
still never opens a numeric ``.npy`` array.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import stat
import sys
from datetime import datetime, timezone
from pathlib import Path

CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
SHA = re.compile(r"[0-9a-f]{64}")
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
SPEC_MAX_BYTES = 1 << 20
JSON_MAX_BYTES = 8 << 20
STDERR_MAX_BYTES = 8 << 20
SPEC_KEYS = frozenset({"schema", "contract_id", "role", "parent_log", "attempt_id",
                       "role_output_dir", "evidence", "expected_limits", "stat_report",
                       "map_report", "control_sha256", "acceptance_decision"})
EVIDENCE_KEYS = frozenset({"supervisor_receipt", "stdout", "stderr", "gnu_time", "exit_code"})
PIN_KEYS = frozenset({"path", "sha256"})
LIMIT_KEYS = frozenset({"shard_bytes", "map_bytes", "read_bytes", "rchar", "output_bytes"})
DECISION_KEYS = frozenset({"schema", "contract_id", "role", "parent_log", "attempt_id", "decision",
                           "stderr_disposition", "arrays_checked", "review_reference"})
SUMMARY_COMMON_KEYS = frozenset({"schema", "role", "parents", "records", "exclusions", "input_sha256",
                                 "code_sha256", "sampling_rule", "store", "numpy_version", "A_future_read",
                                 "B_access", "validation_scope", "processor_mapping", "map_scope",
                                 "target_validity_source", "actual_pose_nonoverlap", "inputs_manifest_sha256"})
MANIFEST_KEYS = frozenset({"schema", "kind", "role", "parents", "record_count", "freeze_sha256",
                           "control_sha256", "sampling_rule", "code_sha256", "store", "future_validity",
                           "numpy_version", "processor_mapping", "map_scope", "target_validity_source",
                           "actual_pose_nonoverlap"})
INPUT_ENTRY_KEYS = frozenset({"parent_log", "records", "directory", "files", "exclusions"})
TARGET_ENTRY_KEYS = frozenset({"parent_log", "records", "directory", "files"})
INPUT_ARRAYS = frozenset({"record_id", "anchor_timestamp_us", "anchor_pose_timestamp_us",
                          "history_lidar_timestamps_us", "history_pose_timestamps_us", "ego_global_pose",
                          "agent_count", "lane_count", "agents", "agent_valid_mask", "matrix",
                          "map_valid_mask"})
TARGET_ARRAYS = frozenset({"record_id", "xy", "lidar_timestamps_us", "pose_timestamps_us"})


class Refused(ValueError):
    """Evidence is incomplete or differs from the pinned acceptance spec."""


def require(condition, message):
    if not condition:
        raise Refused(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def valid_sha(value):
    return isinstance(value, str) and SHA.fullmatch(value) is not None


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def plain_file(path, what, max_bytes, expected_sha=None, single_link=True):
    path = Path(path)
    require(path.is_absolute() and not path.is_symlink(), what + " must be an absolute non-symlink file")
    try:
        info = os.lstat(path)
    except OSError as exc:
        raise Refused(what + " is unavailable: " + str(exc)) from exc
    require(stat.S_ISREG(info.st_mode) and (not single_link or info.st_nlink == 1),
            what + (" must be a single-link regular file" if single_link else " must be a regular file"))
    require(info.st_size <= max_bytes, what + " exceeds its size limit")
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise Refused(what + " could not be read: " + str(exc)) from exc
    if expected_sha is not None:
        require(valid_sha(expected_sha) and digest(raw) == expected_sha, what + " SHA-256 differs")
    return raw


def json_pin(pin, what, max_bytes=JSON_MAX_BYTES, canonical_required=True):
    require(isinstance(pin, dict) and set(pin) == PIN_KEYS, what + " pin fields differ")
    raw = plain_file(pin["path"], what, max_bytes, pin["sha256"])
    value = json.loads(raw)
    if canonical_required:
        require(canonical(value) == raw, what + " is not canonical JSON")
    return value, raw


def artifact_identity(path, expected_sha):
    """Metadata-only identity: deliberately does not open the numeric array."""
    path = Path(path)
    require(not path.is_symlink(), "numeric artifact is a symlink")
    info = os.lstat(path)
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
            "numeric artifact must start single-linked")
    require(valid_sha(expected_sha), "numeric artifact manifest SHA-256 is invalid")
    return {"path": str(path), "size_bytes": info.st_size, "mtime_ns": info.st_mtime_ns,
            "device": info.st_dev, "inode": info.st_ino, "hard_links_at_receipt": info.st_nlink,
            "content_sha256_from_manifest": expected_sha, "content_rehashed_by_receipt": False}


def validate_spec(spec):
    require(isinstance(spec, dict) and set(spec) == SPEC_KEYS, "spec fields differ")
    require(spec["schema"] == "skillformer_parent_receipt_spec_v3"
            and spec["contract_id"] == CONTRACT, "spec schema/contract differs")
    require(spec["role"] in {"D0", "V0", "A"} and PARENT.fullmatch(spec["parent_log"] or ""),
            "spec role/parent differs or is B")
    require(isinstance(spec["attempt_id"], str) and spec["attempt_id"], "attempt ID is missing")
    role_dir = Path(spec["role_output_dir"])
    require(role_dir.is_absolute() and role_dir.name == spec["role"] and not role_dir.is_symlink()
            and role_dir.is_dir(), "role output directory differs")
    require(isinstance(spec["evidence"], dict) and set(spec["evidence"]) == EVIDENCE_KEYS,
            "evidence pins differ")
    require(all(isinstance(pin, dict) and set(pin) == PIN_KEYS and valid_sha(pin.get("sha256"))
                for pin in spec["evidence"].values()), "evidence pin is invalid")
    limits = spec["expected_limits"]
    require(isinstance(limits, dict) and set(limits) == LIMIT_KEYS
            and all(type(value) is int and value > 0 for value in limits.values()), "limit fields differ")
    require(limits["read_bytes"] == limits["shard_bytes"] + limits["map_bytes"] + (2 << 30),
            "physical read limit formula differs")
    require(limits["rchar"] == 4 * (limits["shard_bytes"] + limits["map_bytes"]) + (512 << 20),
            "rchar limit formula differs")
    require(all(isinstance(spec[name], dict) and set(spec[name]) == PIN_KEYS
                and valid_sha(spec[name].get("sha256")) for name in ("stat_report", "map_report")),
            "stat/map evidence pins differ")
    require(isinstance(spec["control_sha256"], dict)
            and set(spec["control_sha256"]) == {"policy", "freeze", "parents", "request", "contract"}
            and all(valid_sha(value) for value in spec["control_sha256"].values()),
            "control SHA-256 bindings differ")
    require(isinstance(spec["acceptance_decision"], dict)
            and set(spec["acceptance_decision"]) == PIN_KEYS
            and valid_sha(spec["acceptance_decision"].get("sha256")), "acceptance decision pin differs")
    return role_dir


def validate_decision(spec, stderr_bytes):
    decision, raw = json_pin(spec["acceptance_decision"], "acceptance decision")
    require(isinstance(decision, dict) and set(decision) == DECISION_KEYS,
            "acceptance decision fields differ")
    require(decision["schema"] == "skillformer_parent_engineering_acceptance_decision_v1"
            and decision["contract_id"] == CONTRACT and decision["role"] == spec["role"]
            and decision["parent_log"] == spec["parent_log"]
            and decision["attempt_id"] == spec["attempt_id"] and decision["decision"] == "PASS",
            "acceptance decision identity/result differs")
    require(decision["stderr_disposition"] in {"EMPTY", "REVIEWED_NONFATAL"}
            and decision["stderr_disposition"] == ("EMPTY" if not stderr_bytes else "REVIEWED_NONFATAL"),
            "stderr disposition differs from the preserved file")
    require(type(decision["arrays_checked"]) is bool
            and isinstance(decision["review_reference"], str) and decision["review_reference"],
            "acceptance decision detail differs")
    return decision, digest(raw)


def load_supervisor_receipt(pin):
    """Load supervisor v5 by exact SHA; its writer intentionally uses indent=2."""
    value, raw = json_pin(pin, "supervisor receipt", canonical_required=False)
    require(isinstance(value, dict), "supervisor receipt is not a JSON object")
    return value, raw


def validate_supervisor(value, limits):
    require(isinstance(value, dict) and value.get("schema") == "skillformer_proc_io_supervisor_receipt_v5",
            "supervisor receipt schema differs")
    require(value.get("status") == "completed" and value.get("leader_exit_code") == 0
            and value.get("group_clear") is True and value.get("final_measurement_complete") is True
            and value.get("final_measurement_error") is False and value.get("errors") == []
            and value.get("monitor_error") is None and value.get("early_stop_trigger") is None
            and value.get("final_limit_trigger") is None, "supervisor did not complete cleanly")
    require(value.get("retry_performed") is False and value.get("partial_output_deleted") is False,
            "retry/cleanup differs")
    require(value.get("shard_bytes") == limits["shard_bytes"]
            and value.get("map_bytes") == limits["map_bytes"]
            and value.get("limits") == {key: limits[key] for key in ("output_bytes", "rchar", "read_bytes")},
            "supervisor limits differ from the spec")
    cumulative = value.get("final_cumulative", {})
    require(all(type(cumulative.get(key)) is int and cumulative[key] >= 0
                for key in ("rchar", "read_bytes", "wchar", "write_bytes")), "final I/O totals differ")
    require(cumulative["rchar"] <= limits["rchar"] and cumulative["read_bytes"] <= limits["read_bytes"]
            and type(value.get("final_output_bytes")) is int
            and value["final_output_bytes"] <= limits["output_bytes"], "a final resource limit was exceeded")
    records = value.get("final_records")
    require(isinstance(records, list) and records and all(row.get("exit_code") == 0 for row in records),
            "a final process record failed")
    leader_pid = value.get("leader_pid")
    require(sum(row.get("pid") == leader_pid for row in records) == 1,
            "leader final record is missing/duplicated")
    return cumulative, records


def validate_engineering_reports(spec):
    stat_report, _ = json_pin(spec["stat_report"], "stat report", canonical_required=False)
    map_report, _ = json_pin(spec["map_report"], "map report", canonical_required=False)
    require(stat_report.get("schema") == "skillformer_parent_shard_stat_report_v3"
            and stat_report.get("contract_id") == CONTRACT and stat_report.get("data_opened") is False
            and stat_report.get("map_content_opened") is False
            and stat_report.get("directory_listed") is False, "stat report identity/scope differs")
    require(map_report.get("schema") == "skillformer_server_parent_map_report_v4"
            and map_report.get("contract_id") == CONTRACT and map_report.get("role") == "D0"
            and map_report.get("aligned_by_precommitted_rule") is True,
            "map report identity/alignment differs")
    parent_rows = [row for row in stat_report.get("parents", [])
                   if row.get("parent_log") == spec["parent_log"]]
    require(len(parent_rows) == 1, "stat report does not uniquely contain the receipt parent")
    parent = parent_rows[0]
    require(parent.get("role") == spec["role"] and isinstance(parent.get("city"), str)
            and parent["city"] and isinstance(parent.get("archive"), str),
            "stat report parent role/city/archive differs")
    db_files = parent.get("db_files")
    require(isinstance(db_files, list) and len(db_files) == parent.get("shard_count")
            and all(type(row.get("size_bytes")) is int and row["size_bytes"] >= 0 for row in db_files)
            and sum(row["size_bytes"] for row in db_files) == parent.get("total_size_bytes")
            == spec["expected_limits"]["shard_bytes"], "stat shard sum differs from shard_bytes")
    map_value = map_report.get("map")
    require(isinstance(map_value, dict) and map_report.get("city") == parent["city"]
            and isinstance(map_value.get("location"), str) and map_value["location"]
            and isinstance(map_value.get("version"), str) and map_value["version"]
            and map_value.get("size_bytes") == spec["expected_limits"]["map_bytes"],
            "map report city/version/size differs")
    stat_maps = [row for row in stat_report.get("map_files", [])
                 if row.get("location") == map_value["location"] and row.get("version") == map_value["version"]]
    require(len(stat_maps) == 1 and stat_maps[0].get("size_bytes") == spec["expected_limits"]["map_bytes"],
            "stat map size/version differs from map_bytes or map report")
    for report, what in ((stat_report, "stat"), (map_report, "map")):
        parents_pin = report.get("parents_csv")
        require(isinstance(parents_pin, dict) and parents_pin.get("sha256")
                == spec["control_sha256"]["parents"], what + " report parents.csv binding differs")
    return {"city": parent["city"], "archive": parent["archive"],
            "map_location": map_value["location"], "map_version": map_value["version"],
            "shard_bytes": parent["total_size_bytes"], "map_bytes": map_value["size_bytes"],
            "aligned_by_precommitted_rule": True}


def validate_summary_and_manifests(spec, role_dir, stdout_raw):
    summary_raw = plain_file(role_dir / "summary.json", "summary", JSON_MAX_BYTES)
    summary = json.loads(summary_raw)
    expected_summary = SUMMARY_COMMON_KEYS | ({"targets_manifest_sha256"} if spec["role"] in {"D0", "V0"} else set())
    require(isinstance(summary, dict) and set(summary) == expected_summary and canonical(summary) == summary_raw,
            "summary fields/canonical bytes differ")
    require(stdout_raw == summary_raw, "captured stdout is not the final canonical summary")
    require(summary["schema"] == "skillformer_formal_extract_summary_v5"
            and summary["role"] == spec["role"] and summary["parents"] == 1
            and type(summary["records"]) is int and summary["records"] >= 0
            and type(summary["exclusions"]) is int and summary["exclusions"] >= 0,
            "summary identity/counts differ")
    require(summary["A_future_read"] is False and summary["B_access"] is False
            and summary["validation_scope"] == "extraction only; no training or final G1 authorization",
            "summary boundary flags differ")
    require(summary["input_sha256"] == spec["control_sha256"],
            "summary control SHA-256 bindings differ from the receipt spec")
    require(isinstance(summary["code_sha256"], dict) and summary["code_sha256"]
            and all(isinstance(name, str) and name and valid_sha(value)
                    for name, value in summary["code_sha256"].items()),
            "summary code SHA-256 bindings differ")
    manifests, artifacts = {}, []
    for kind in (("inputs", "targets") if spec["role"] in {"D0", "V0"} else ("inputs",)):
        raw = plain_file(role_dir / (kind + "_manifest.json"), kind + " manifest", JSON_MAX_BYTES)
        manifest = json.loads(raw)
        require(isinstance(manifest, dict) and set(manifest) == MANIFEST_KEYS and canonical(manifest) == raw,
                kind + " manifest fields/canonical bytes differ")
        require(manifest["schema"] == "skillformer_formal_manifest_v5" and manifest["kind"] == kind
                and manifest["role"] == spec["role"] and manifest["store"] == "per_parent_npy_v5"
                and manifest["parents"] and len(manifest["parents"]) == 1,
                kind + " manifest identity differs")
        entry = manifest["parents"][0]
        expected_entry = INPUT_ENTRY_KEYS if kind == "inputs" else TARGET_ENTRY_KEYS
        require(set(entry) == expected_entry and entry["parent_log"] == spec["parent_log"]
                and entry["records"] == summary["records"] and manifest["record_count"] == summary["records"]
                and entry["directory"] == kind + "/" + spec["parent_log"],
                kind + " parent entry differs")
        require(manifest["control_sha256"] == summary["input_sha256"]
                and manifest["freeze_sha256"] == summary["input_sha256"]["freeze"]
                and manifest["code_sha256"] == summary["code_sha256"], kind + " provenance differs")
        expected_validity = "UNCHECKED_A_INPUT_ONLY" if spec["role"] == "A" \
            else "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED"
        require(manifest["future_validity"] == expected_validity,
                kind + " future-validity provenance differs")
        for key in ("sampling_rule", "store", "numpy_version", "processor_mapping", "map_scope",
                    "target_validity_source", "actual_pose_nonoverlap"):
            require(manifest[key] == summary[key], kind + " summary provenance differs: " + key)
        expected_arrays = INPUT_ARRAYS if kind == "inputs" else TARGET_ARRAYS
        require(isinstance(entry["files"], dict) and set(entry["files"]) == expected_arrays,
                kind + " array list differs")
        group = role_dir / entry["directory"]
        require(group.is_dir() and not group.is_symlink(), kind + " group directory differs")
        for name in sorted(expected_arrays):
            artifacts.append(artifact_identity(group / (name + ".npy"), entry["files"][name]))
        manifest_sha = digest(raw)
        require(summary[kind + "_manifest_sha256"] == manifest_sha,
                "summary does not bind the " + kind + " manifest")
        manifests[kind] = {"path": str(role_dir / (kind + "_manifest.json")),
                           "sha256": manifest_sha, "value": manifest, "entry": entry}
    exclusion_pin = manifests["inputs"]["entry"]["exclusions"]
    require(isinstance(exclusion_pin, dict) and set(exclusion_pin) == {"path", "sha256"}
            and exclusion_pin["path"] == "exclusions/" + spec["parent_log"] + ".json"
            and valid_sha(exclusion_pin["sha256"]), "exclusion pin differs")
    exclusion_path = role_dir / exclusion_pin["path"]
    exclusion_raw = plain_file(exclusion_path, "exclusions", JSON_MAX_BYTES, exclusion_pin["sha256"])
    exclusions = json.loads(exclusion_raw)
    require(canonical(exclusions) == exclusion_raw and exclusions.get("parent_log") == spec["parent_log"]
            and isinstance(exclusions.get("exclusions"), list)
            and len(exclusions["exclusions"]) == summary["exclusions"],
            "exclusions differ from the summary")
    info = os.lstat(exclusion_path)
    exclusion_identity = {"path": str(exclusion_path), "sha256": exclusion_pin["sha256"],
                          "count": len(exclusions["exclusions"]), "size_bytes": info.st_size,
                          "mtime_ns": info.st_mtime_ns, "device": info.st_dev, "inode": info.st_ino,
                          "hard_links_at_receipt": info.st_nlink}
    return summary, manifests, artifacts, exclusion_identity


def parse_gnu_time(raw):
    text = raw.decode("utf-8")
    max_rss = re.findall(r"Maximum resident set size \(kbytes\):\s*(\d+)", text)
    wall = re.findall(r"Elapsed \(wall clock\) time \(h:mm:ss or m:ss\):\s*([^\r\n]+)", text)
    exit_status = re.findall(r"Exit status:\s*(-?\d+)", text)
    require(len(max_rss) == len(wall) == len(exit_status) == 1 and int(exit_status[0]) == 0,
            "GNU time evidence is incomplete or failed")
    return {"max_rss_kib": int(max_rss[0]), "wall_clock_text": wall[0].strip(), "exit_status": 0}


def run(spec_path, spec_sha, output):
    spec_raw = plain_file(spec_path, "receipt spec", SPEC_MAX_BYTES, spec_sha)
    spec = json.loads(spec_raw)
    require(canonical(spec) == spec_raw, "receipt spec is not canonical JSON")
    role_dir = validate_spec(spec)
    raws = {}
    for name, pin in spec["evidence"].items():
        limit = STDERR_MAX_BYTES if name == "stderr" else JSON_MAX_BYTES
        raws[name] = plain_file(pin["path"], name, limit, pin["sha256"])
    supervisor, _ = load_supervisor_receipt(spec["evidence"]["supervisor_receipt"])
    exit_text = raws["exit_code"].decode("ascii").strip()
    require(exit_text == "0", "extraction exit code is not zero")
    decision, decision_sha = validate_decision(spec, raws["stderr"])
    cumulative, process_records = validate_supervisor(supervisor, spec["expected_limits"])
    engineering_evidence = validate_engineering_reports(spec)
    summary, manifests, artifacts, exclusions = validate_summary_and_manifests(spec, role_dir, raws["stdout"])
    gnu = parse_gnu_time(raws["gnu_time"])
    records = summary["records"]
    leader_pid = supervisor["leader_pid"]
    leader = next(row for row in process_records if row["pid"] == leader_pid)
    other_rchar = sum(row["proc_io"]["rchar"] for row in process_records if row["pid"] != leader_pid)
    other_read = sum(row["proc_io"]["read_bytes"] for row in process_records if row["pid"] != leader_pid)
    receipt = {"schema": "skillformer_parent_engineering_receipt_v2", "contract_id": CONTRACT,
               "status": "ENGINEERING_ACCEPTED", "role": spec["role"],
               "parent_log": spec["parent_log"], "attempt_id": spec["attempt_id"],
               "spec_sha256": spec_sha, "acceptance_decision_sha256": decision_sha,
               "acceptance_review_reference": decision["review_reference"],
               "stderr_disposition": decision["stderr_disposition"],
               "stderr": {"path": spec["evidence"]["stderr"]["path"],
                          "sha256": spec["evidence"]["stderr"]["sha256"],
                          "bytes": len(raws["stderr"]), "nonempty": bool(raws["stderr"])},
               "arrays_checked": decision["arrays_checked"],
               "numeric_arrays_read_by_receipt": False, "scientific_conclusion": False,
               "stat_report": spec["stat_report"], "map_report": spec["map_report"],
               "engineering_evidence": engineering_evidence,
               "role_output_dir": str(role_dir), "summary_sha256": digest(canonical(summary)),
               "manifests": {kind: {"path": row["path"], "sha256": row["sha256"]}
                             for kind, row in manifests.items()},
               "exclusions": exclusions, "records": records, "exclusion_count": summary["exclusions"],
               "control_sha256": summary["input_sha256"], "code_sha256": summary["code_sha256"],
               "provenance": {key: summary[key] for key in ("sampling_rule", "store", "numpy_version",
                              "processor_mapping", "map_scope", "target_validity_source",
                              "actual_pose_nonoverlap")},
               "numeric_artifacts": artifacts, "limits": spec["expected_limits"],
               "resource": {"rchar": cumulative["rchar"], "read_bytes": cumulative["read_bytes"],
                            "write_bytes": cumulative["write_bytes"],
                            "output_bytes": supervisor["final_output_bytes"],
                            "rchar_limit_ratio": cumulative["rchar"] / spec["expected_limits"]["rchar"],
                            "read_limit_ratio": cumulative["read_bytes"] / spec["expected_limits"]["read_bytes"],
                            "output_limit_ratio": supervisor["final_output_bytes"]
                                                  / spec["expected_limits"]["output_bytes"],
                            "rchar_per_record": cumulative["rchar"] / records if records else None,
                            "read_bytes_per_record": cumulative["read_bytes"] / records if records else None,
                            "leader_rchar": leader["proc_io"]["rchar"],
                            "leader_read_bytes": leader["proc_io"]["read_bytes"],
                            "other_process_rchar": other_rchar,
                            "other_process_read_bytes": other_read,
                            "max_rss_kib": max(row["wait4"]["ru_maxrss_kib"] for row in process_records),
                            "gnu_time": gnu, "processes": process_records},
               "evidence_sha256": {name: pin["sha256"] for name, pin in spec["evidence"].items()},
               "recorded_at_utc": datetime.now(timezone.utc).isoformat()}
    output = Path(output)
    require(output.is_absolute() and output.suffix == ".json" and output.parent.is_dir()
            and not os.path.lexists(output), "output must be a new absolute JSON path")
    with open(output, "xb") as handle:
        handle.write(canonical(receipt))
    return receipt


def load_receipt(path, expected_sha):
    raw = plain_file(path, "parent receipt", JSON_MAX_BYTES, expected_sha)
    value = json.loads(raw)
    require(canonical(value) == raw and value.get("schema") == "skillformer_parent_engineering_receipt_v2"
            and value.get("status") == "ENGINEERING_ACCEPTED", "parent receipt differs")
    return value, raw


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 3, "usage: formal_parent_receipt_v3.py SPEC SPEC_SHA256 OUTPUT")
        receipt = run(argv[0], argv[1], argv[2])
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": receipt["status"], "role": receipt["role"],
                      "parent_log": receipt["parent_log"], "records": receipt["records"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

