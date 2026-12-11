"""Finalize accepted per-parent v5 stores into one loader-compatible role store.

Only ledger entries in ENGINEERING_ACCEPTED are eligible.  Numeric arrays are
not opened or copied: after metadata identities are rechecked, the finalizer
creates same-filesystem hard links in a fresh pending directory.  It emits an
aggregate v5 manifest/summary plus a receipt chain and a calibration report.
The final summary is written last and the pending directory is atomically
renamed; failures preserve the pending directory for inspection.
"""
from __future__ import annotations

import hashlib
import json
import os
import stat
import sys
from pathlib import Path

from formal_extraction_ledger_v1 import CONTRACT, MAX_BYTES, read_canonical, validate_ledger
from formal_parent_receipt_v1 import (INPUT_ARRAYS, TARGET_ARRAYS, Refused, canonical, digest,
                                      load_receipt, plain_file, require, valid_sha)

REQUEST_KEYS = frozenset({"schema", "contract_id", "role", "ledger_sha256", "expected_parents",
                          "aggregate_control_sha256", "link_mode", "created_at_utc"})
CONTROL_KEYS = frozenset({"policy", "freeze", "parents", "request", "contract"})
MANIFEST_KEYS = frozenset({"schema", "kind", "role", "parents", "record_count", "freeze_sha256",
                           "control_sha256", "sampling_rule", "code_sha256", "store", "future_validity",
                           "numpy_version", "processor_mapping", "map_scope", "target_validity_source",
                           "actual_pose_nonoverlap"})


def canonical_file(path, expected_sha, what):
    raw = plain_file(path, what, MAX_BYTES, expected_sha)
    value = json.loads(raw)
    require(canonical(value) == raw, what + " is not canonical JSON")
    return value, raw


def validate_request(request, request_sha, ledger):
    require(isinstance(request, dict) and set(request) == REQUEST_KEYS
            and request["schema"] == "skillformer_extraction_finalizer_request_v1"
            and request["contract_id"] == CONTRACT and request["role"] == ledger["role"]
            and request["ledger_sha256"] == request_sha["ledger"], "finalizer request identity differs")
    parents = request["expected_parents"]
    require(isinstance(parents, list) and parents and parents == sorted(parents)
            and len(set(parents)) == len(parents)
            and parents == [row["parent_log"] for row in ledger["entries"]],
            "finalizer parents differ from the complete ledger")
    controls = request["aggregate_control_sha256"]
    require(isinstance(controls, dict) and set(controls) == CONTROL_KEYS
            and all(valid_sha(value) for value in controls.values()), "aggregate control bindings differ")
    require(controls["freeze"] == ledger["freeze_sha256"]
            and controls["parents"] == ledger["parents_sha256"],
            "aggregate controls differ from the frozen ledger")
    require(request["link_mode"] == "same_filesystem_hardlink_without_array_read"
            and isinstance(request["created_at_utc"], str) and request["created_at_utc"],
            "finalizer mode/time differs")
    return request


def lstat_matches(row):
    path = Path(row["path"])
    require(path.is_absolute() and not path.is_symlink(), "source numeric path differs")
    info = os.lstat(path)
    require(stat.S_ISREG(info.st_mode) and info.st_size == row["size_bytes"]
            and info.st_mtime_ns == row["mtime_ns"] and info.st_dev == row["device"]
            and info.st_ino == row["inode"], "numeric artifact identity changed after acceptance")
    return info


def link_exact(source, destination, identity):
    before = lstat_matches(identity)
    os.link(source, destination, follow_symlinks=False)
    after_source, after_dest = os.lstat(source), os.lstat(destination)
    require(stat.S_ISREG(after_dest.st_mode) and after_source.st_dev == after_dest.st_dev == before.st_dev
            and after_source.st_ino == after_dest.st_ino == before.st_ino
            and after_dest.st_size == before.st_size and after_dest.st_mtime_ns == before.st_mtime_ns,
            "hard-link identity differs")


def ols(rows, key):
    points = [(float(row["records"]), float(row[key])) for row in rows]
    if len(points) < 2 or len({x for x, _ in points}) < 2:
        return {"estimable": False, "method": "raw OLS total_bytes = intercept + slope * records",
                "reason": "at least two parents with distinct record counts are required",
                "intercept_bytes": None, "slope_bytes_per_record": None}
    mean_x = sum(x for x, _ in points) / len(points)
    mean_y = sum(y for _, y in points) / len(points)
    denominator = sum((x - mean_x) ** 2 for x, _ in points)
    slope = sum((x - mean_x) * (y - mean_y) for x, y in points) / denominator
    intercept = mean_y - slope * mean_x
    return {"estimable": True, "method": "raw OLS total_bytes = intercept + slope * records",
            "intercept_bytes": intercept, "slope_bytes_per_record": slope,
            "clamped": False, "interpretation": "intercept is only a planning estimate of startup/map fixed I/O"}


def manifest_bytes(kind, role, common, entries):
    return canonical({**common, "schema": "skillformer_formal_manifest_v5", "kind": kind,
                      "role": role, "parents": entries,
                      "record_count": sum(row["records"] for row in entries)})


def run(ledger_path, ledger_sha, request_path, request_sha, output):
    ledger, _ = read_canonical(ledger_path, ledger_sha, "ledger")
    validate_ledger(ledger)
    request, _ = canonical_file(request_path, request_sha, "finalizer request")
    validate_request(request, {"ledger": ledger_sha, "request": request_sha}, ledger)
    require(all(row["state"] == "ENGINEERING_ACCEPTED" for row in ledger["entries"]),
            "finalizer requires every expected parent to be ENGINEERING_ACCEPTED")
    output = Path(output)
    require(output.is_absolute() and output.name == ledger["role"] and output.parent.is_dir()
            and not os.path.lexists(output), "output must be a new absolute role directory")
    pending = output.with_name("." + output.name + ".pending." + request_sha[:16])
    require(not os.path.lexists(pending), "the unique pending directory already exists")
    pending.mkdir()
    for name in ("inputs", "exclusions") + (("targets",) if ledger["role"] in {"D0", "V0"} else ()):
        (pending / name).mkdir()

    receipts, parent_manifest_rows, calibration_rows = [], {"inputs": [], "targets": []}, []
    common_code = common_provenance = common_contract_sha = None
    for entry in ledger["entries"]:
        pin = entry["terminal_record"]
        receipt, receipt_raw = load_receipt(pin["path"], pin["sha256"])
        parent = entry["parent_log"]
        require(receipt["contract_id"] == CONTRACT and receipt["role"] == ledger["role"]
                and receipt["parent_log"] == parent and receipt["status"] == "ENGINEERING_ACCEPTED",
                "accepted receipt identity differs")
        require(receipt["control_sha256"]["freeze"] == ledger["freeze_sha256"]
                and receipt["control_sha256"]["parents"] == ledger["parents_sha256"],
                "receipt frozen controls differ from the ledger")
        if common_code is None:
            common_code, common_provenance = receipt["code_sha256"], receipt["provenance"]
            common_contract_sha = receipt["control_sha256"]["contract"]
        require(receipt["code_sha256"] == common_code and receipt["provenance"] == common_provenance,
                "accepted parents were produced by different code/provenance")
        require(receipt["control_sha256"]["contract"] == common_contract_sha,
                "accepted parents use different contract bytes")
        source_root = Path(receipt["role_output_dir"])
        identities = {row["path"]: row for row in receipt["numeric_artifacts"]}
        for kind in (("inputs", "targets") if ledger["role"] in {"D0", "V0"} else ("inputs",)):
            manifest, manifest_raw = canonical_file(receipt["manifests"][kind]["path"],
                                                    receipt["manifests"][kind]["sha256"],
                                                    parent + " " + kind + " manifest")
            require(set(manifest) == MANIFEST_KEYS and manifest["role"] == ledger["role"]
                    and manifest["kind"] == kind and len(manifest["parents"]) == 1,
                    "parent manifest fields differ")
            row = manifest["parents"][0]
            require(row["parent_log"] == parent and row["records"] == receipt["records"],
                    "parent manifest entry differs")
            destination_group = pending / kind / parent
            destination_group.mkdir()
            expected_names = INPUT_ARRAYS if kind == "inputs" else TARGET_ARRAYS
            require(set(row["files"]) == expected_names, "parent array list differs")
            for name in sorted(expected_names):
                source = source_root / kind / parent / (name + ".npy")
                require(str(source) in identities
                        and identities[str(source)]["content_sha256_from_manifest"] == row["files"][name],
                        "receipt does not bind a source numeric artifact")
                link_exact(source, destination_group / (name + ".npy"), identities[str(source)])
            parent_manifest_rows[kind].append(row)
        exclusion_source = Path(receipt["exclusions"]["path"])
        exclusion_raw = plain_file(exclusion_source, parent + " exclusions", MAX_BYTES,
                                   receipt["exclusions"]["sha256"])
        link_exact(exclusion_source, pending / "exclusions" / (parent + ".json"),
                   {"path": str(exclusion_source), "size_bytes": os.lstat(exclusion_source).st_size,
                    "mtime_ns": os.lstat(exclusion_source).st_mtime_ns,
                    "device": os.lstat(exclusion_source).st_dev, "inode": os.lstat(exclusion_source).st_ino})
        resource = receipt["resource"]
        calibration_rows.append({"parent_log": parent, "records": receipt["records"],
                                 "rchar": resource["rchar"], "read_bytes": resource["read_bytes"],
                                 "rchar_per_record": resource["rchar_per_record"],
                                 "read_bytes_per_record": resource["read_bytes_per_record"],
                                 "leader_rchar": resource["leader_rchar"],
                                 "leader_read_bytes": resource["leader_read_bytes"],
                                 "other_process_rchar": resource["other_process_rchar"],
                                 "other_process_read_bytes": resource["other_process_read_bytes"],
                                 "rchar_limit_ratio": resource["rchar_limit_ratio"],
                                 "read_limit_ratio": resource["read_limit_ratio"],
                                 "output_limit_ratio": resource["output_limit_ratio"]})
        receipts.append({"parent_log": parent, "path": pin["path"], "sha256": pin["sha256"],
                         "spec_sha256": receipt["spec_sha256"], "attempt_id": receipt["attempt_id"],
                         "request_sha256": receipt["control_sha256"]["request"],
                         "policy_sha256": receipt["control_sha256"]["policy"],
                         "arrays_checked": receipt["arrays_checked"],
                         "numeric_arrays_read_by_finalizer": False})

    controls = request["aggregate_control_sha256"]
    require(controls["contract"] == common_contract_sha,
            "aggregate contract binding differs from accepted parents")
    common = {"freeze_sha256": controls["freeze"], "control_sha256": controls,
              "sampling_rule": common_provenance["sampling_rule"], "code_sha256": common_code,
              "store": common_provenance["store"], "numpy_version": common_provenance["numpy_version"],
              "future_validity": "UNCHECKED_A_INPUT_ONLY" if ledger["role"] == "A"
              else "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED",
              "processor_mapping": common_provenance["processor_mapping"],
              "map_scope": common_provenance["map_scope"],
              "target_validity_source": common_provenance["target_validity_source"],
              "actual_pose_nonoverlap": common_provenance["actual_pose_nonoverlap"]}
    manifests = {}
    for kind in (("targets", "inputs") if ledger["role"] in {"D0", "V0"} else ("inputs",)):
        rows = sorted(parent_manifest_rows[kind], key=lambda row: row["parent_log"])
        data = manifest_bytes(kind, ledger["role"], common, rows)
        manifests[kind] = {"data": data, "sha256": digest(data)}
    summary = {"schema": "skillformer_formal_extract_summary_v5", "role": ledger["role"],
               "parents": len(ledger["entries"]), "records": sum(row["records"] for row in calibration_rows),
               "exclusions": sum(receipt["exclusions"]["count"] for receipt in
                                 [load_receipt(row["path"], row["sha256"])[0] for row in receipts]),
               "input_sha256": controls, "code_sha256": common_code,
               "sampling_rule": common["sampling_rule"], "store": common["store"],
               "numpy_version": common["numpy_version"], "A_future_read": False, "B_access": False,
               "validation_scope": "extraction only; no training or final G1 authorization",
               "processor_mapping": common["processor_mapping"], "map_scope": common["map_scope"],
               "target_validity_source": common["target_validity_source"],
               "actual_pose_nonoverlap": common["actual_pose_nonoverlap"],
               "inputs_manifest_sha256": manifests["inputs"]["sha256"]}
    if ledger["role"] in {"D0", "V0"}:
        summary["targets_manifest_sha256"] = manifests["targets"]["sha256"]
    summary_data = canonical(summary)
    calibration = {"schema": "skillformer_extraction_calibration_report_v1", "contract_id": CONTRACT,
                   "role": ledger["role"], "parents": calibration_rows,
                   "per_record_metrics_are_total_divided_by_parent_records": True,
                   "process_split": "leader versus all other final supervisor records",
                   "fixed_component_estimates": {"rchar": ols(calibration_rows, "rchar"),
                                                 "read_bytes": ols(calibration_rows, "read_bytes")},
                   "planning_only": True, "thresholds_changed": False}
    calibration_data = canonical(calibration)
    receipt_manifest = {"schema": "skillformer_parent_receipts_manifest_v1", "contract_id": CONTRACT,
                        "role": ledger["role"], "ledger_sha256": ledger_sha,
                        "receipts": receipts, "numeric_arrays_read": False}
    receipt_manifest_data = canonical(receipt_manifest)
    final_receipt = {"schema": "skillformer_extraction_finalization_receipt_v1", "contract_id": CONTRACT,
                     "role": ledger["role"], "request_sha256": request_sha, "ledger_sha256": ledger_sha,
                     "finalizer_sha256": digest(Path(__file__).read_bytes()), "output": str(output),
                     "link_mode": request["link_mode"], "numeric_arrays_read": False,
                     "parent_receipts_manifest_sha256": digest(receipt_manifest_data),
                     "calibration_report_sha256": digest(calibration_data),
                     "inputs_manifest_sha256": manifests["inputs"]["sha256"],
                     "targets_manifest_sha256": manifests.get("targets", {}).get("sha256"),
                     "summary_sha256": digest(summary_data), "summary_written_last": True,
                     "created_at_utc": request["created_at_utc"]}
    with open(pending / "parent_receipts_manifest.json", "xb") as handle:
        handle.write(receipt_manifest_data)
    with open(pending / "calibration_report.json", "xb") as handle:
        handle.write(calibration_data)
    with open(pending / "finalization_receipt.json", "xb") as handle:
        handle.write(canonical(final_receipt))
    for kind in (("targets", "inputs") if ledger["role"] in {"D0", "V0"} else ("inputs",)):
        with open(pending / (kind + "_manifest.json"), "xb") as handle:
            handle.write(manifests[kind]["data"])
    with open(pending / "summary.json", "xb") as handle:
        handle.write(summary_data)
    os.replace(pending, output)
    return final_receipt


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 5,
                "usage: formal_extraction_finalizer_v1.py LEDGER LEDGER_SHA REQUEST REQUEST_SHA OUTPUT")
        receipt = run(argv[0], argv[1], argv[2], argv[3], argv[4])
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"role": receipt["role"], "output": receipt["output"],
                      "summary_sha256": receipt["summary_sha256"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
