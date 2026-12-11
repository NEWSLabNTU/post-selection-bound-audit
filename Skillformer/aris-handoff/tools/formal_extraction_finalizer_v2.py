"""Finalize SHA-linked accepted parent receipts into a role store or calibration.

Version 2 binds the finalizer to the frozen parents CSV.  A loader-eligible
aggregation must equal the complete frozen role; a strict subset is explicitly
``CALIBRATION_PARTIAL_PLANNING_ONLY`` and emits no summary/manifests or numeric
links.  Retrying after a preserved pending directory is allowed with a new
request: source hard-link counts may exceed one, while inode/size/mtime and the
pinned SHA provenance remain mandatory.
"""
from __future__ import annotations

import json
import os
import stat
import sys
from pathlib import Path

from formal_extraction_ledger_v2 import CONTRACT, MAX_BYTES, validate_ledger_chain
from formal_frozen_parents_v1 import load_frozen_parents, role_parents
from formal_parent_receipt_v2 import (INPUT_ARRAYS, TARGET_ARRAYS, Refused, canonical, digest,
                                      load_receipt, plain_file, require, valid_sha)

REQUEST_KEYS = frozenset({"schema", "contract_id", "role", "ledger_sha256", "parents_csv",
                          "expected_parents", "aggregation_scope", "aggregate_control_sha256",
                          "link_mode", "created_at_utc"})
CONTROL_KEYS = frozenset({"policy", "freeze", "parents", "request", "contract"})
PIN_KEYS = frozenset({"path", "sha256"})
MANIFEST_KEYS = frozenset({"schema", "kind", "role", "parents", "record_count", "freeze_sha256",
                           "control_sha256", "sampling_rule", "code_sha256", "store", "future_validity",
                           "numpy_version", "processor_mapping", "map_scope", "target_validity_source",
                           "actual_pose_nonoverlap"})
FULL_SCOPE = "FULL_ROLE_LOADER_AUTHORIZATION"
PARTIAL_SCOPE = "CALIBRATION_PARTIAL_PLANNING_ONLY"
WORK_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"


def canonical_file(path, expected_sha, what):
    raw = plain_file(path, what, MAX_BYTES, expected_sha)
    value = json.loads(raw)
    require(canonical(value) == raw, what + " is not canonical JSON")
    return value, raw


def validate_request(request, actual_ledger_sha, ledger, frozen):
    require(isinstance(request, dict) and set(request) == REQUEST_KEYS
            and request["schema"] == "skillformer_extraction_finalizer_request_v2"
            and request["contract_id"] == CONTRACT and request["role"] == ledger["role"]
            and request["ledger_sha256"] == actual_ledger_sha, "finalizer request identity differs")
    require(isinstance(request["parents_csv"], dict) and set(request["parents_csv"]) == PIN_KEYS
            and valid_sha(request["parents_csv"].get("sha256")), "parents.csv pin differs")
    parents = request["expected_parents"]
    ledger_parents = [row["parent_log"] for row in ledger["entries"]]
    require(isinstance(parents, list) and parents and parents == sorted(parents)
            and len(set(parents)) == len(parents) and parents == ledger_parents,
            "finalizer parents differ from the complete ledger")
    frozen_role = role_parents(frozen, ledger["role"])
    require(request["aggregation_scope"] in {FULL_SCOPE, PARTIAL_SCOPE},
            "finalizer aggregation scope differs")
    if request["aggregation_scope"] == FULL_SCOPE:
        require(parents == frozen_role, "full loader aggregation is not the complete frozen role")
        expected_link_mode = "same_filesystem_hardlink_without_array_read"
    else:
        require(set(parents) < set(frozen_role),
                "calibration partial aggregation must be a strict frozen-role subset")
        expected_link_mode = "calibration_metadata_only_no_array_links"
    controls = request["aggregate_control_sha256"]
    require(isinstance(controls, dict) and set(controls) == CONTROL_KEYS
            and all(valid_sha(value) for value in controls.values()), "aggregate control bindings differ")
    require(controls["freeze"] == ledger["freeze_sha256"]
            and controls["parents"] == ledger["parents_sha256"]
            == request["parents_csv"]["sha256"],
            "aggregate controls differ from the frozen ledger/parents.csv")
    require(request["link_mode"] == expected_link_mode
            and isinstance(request["created_at_utc"], str) and request["created_at_utc"],
            "finalizer mode/time differs")
    return request


def lstat_matches(row):
    path = Path(row["path"])
    require(path.is_absolute() and not path.is_symlink(), "source artifact path differs")
    info = os.lstat(path)
    require(stat.S_ISREG(info.st_mode) and info.st_nlink >= 1
            and info.st_size == row["size_bytes"] and info.st_mtime_ns == row["mtime_ns"]
            and info.st_dev == row["device"] and info.st_ino == row["inode"],
            "source artifact identity changed after acceptance")
    return info


def link_exact(source, destination, identity):
    before = lstat_matches(identity)
    os.link(source, destination, follow_symlinks=False)
    after_source, after_dest = os.lstat(source), os.lstat(destination)
    require(stat.S_ISREG(after_dest.st_mode) and after_source.st_dev == after_dest.st_dev == before.st_dev
            and after_source.st_ino == after_dest.st_ino == before.st_ino
            and after_dest.st_size == before.st_size and after_dest.st_mtime_ns == before.st_mtime_ns,
            "hard-link identity differs")


def read_bound_exclusion(identity):
    before = lstat_matches(identity)
    require(valid_sha(identity.get("sha256")), "exclusion SHA-256 is invalid")
    raw = Path(identity["path"]).read_bytes()
    after = lstat_matches(identity)
    require((before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns)
            == (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns),
            "exclusion identity changed while read")
    require(digest(raw) == identity["sha256"], "exclusion SHA-256 differs")
    return raw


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


def _terminal_pin(entry):
    require(entry["attempt_history"] and entry["active_attempt"] is None,
            "accepted entry lacks terminal history")
    terminal = entry["attempt_history"][-1]["terminal_record"]
    require(terminal["kind"] == "parent_receipt", "accepted entry lacks a receipt")
    return terminal


def run(ledger_path, ledger_sha, request_path, request_sha, output, work_root=WORK_ROOT):
    ledger = validate_ledger_chain(ledger_path, ledger_sha)
    request, _ = canonical_file(request_path, request_sha, "finalizer request")
    frozen = load_frozen_parents(request.get("parents_csv"), str(Path(work_root).resolve()), require)
    validate_request(request, ledger_sha, ledger, frozen)
    require(all(row["state"] == "ENGINEERING_ACCEPTED" for row in ledger["entries"]),
            "finalizer requires every expected parent to be ENGINEERING_ACCEPTED")
    full = request["aggregation_scope"] == FULL_SCOPE
    output = Path(output)
    expected_name = ledger["role"] if full else ledger["role"] + "_calibration_partial"
    require(output.is_absolute() and output.name == expected_name and output.parent.is_dir()
            and not os.path.lexists(output), "output must be a new correctly named directory")
    pending = output.with_name("." + output.name + ".pending." + request_sha[:16])
    require(not os.path.lexists(pending), "the unique pending directory already exists")
    pending.mkdir()
    if full:
        for name in ("inputs", "exclusions") + (("targets",) if ledger["role"] in {"D0", "V0"} else ()):
            (pending / name).mkdir()

    receipts, parent_manifest_rows, calibration_rows = [], {"inputs": [], "targets": []}, []
    common_code = common_provenance = common_contract_sha = None
    exclusion_total = 0
    for entry in ledger["entries"]:
        pin = _terminal_pin(entry)
        receipt, _ = load_receipt(pin["path"], pin["sha256"])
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
        if full:
            source_root = Path(receipt["role_output_dir"])
            identities = {row["path"]: row for row in receipt["numeric_artifacts"]}
            for kind in (("inputs", "targets") if ledger["role"] in {"D0", "V0"} else ("inputs",)):
                manifest, _ = canonical_file(receipt["manifests"][kind]["path"],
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
                    identity = identities.get(str(source))
                    require(identity is not None
                            and identity.get("content_sha256_from_manifest") == row["files"][name]
                            and valid_sha(identity.get("content_sha256_from_manifest")),
                            "receipt does not bind a source numeric artifact SHA")
                    link_exact(source, destination_group / (name + ".npy"), identity)
                parent_manifest_rows[kind].append(row)
            exclusion_source = Path(receipt["exclusions"]["path"])
            read_bound_exclusion(receipt["exclusions"])
            link_exact(exclusion_source, pending / "exclusions" / (parent + ".json"),
                       receipt["exclusions"])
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
        exclusion_total += receipt["exclusions"]["count"]
        receipts.append({"parent_log": parent, "path": pin["path"], "sha256": pin["sha256"],
                         "spec_sha256": receipt["spec_sha256"], "attempt_id": receipt["attempt_id"],
                         "request_sha256": receipt["control_sha256"]["request"],
                         "policy_sha256": receipt["control_sha256"]["policy"],
                         "arrays_checked": receipt["arrays_checked"],
                         "numeric_arrays_read_by_finalizer": False})

    controls = request["aggregate_control_sha256"]
    require(controls["contract"] == common_contract_sha,
            "aggregate contract binding differs from accepted parents")
    manifests = {}
    summary_data = None
    if full:
        common = {"freeze_sha256": controls["freeze"], "control_sha256": controls,
                  "sampling_rule": common_provenance["sampling_rule"], "code_sha256": common_code,
                  "store": common_provenance["store"], "numpy_version": common_provenance["numpy_version"],
                  "future_validity": "UNCHECKED_A_INPUT_ONLY" if ledger["role"] == "A"
                  else "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED",
                  "processor_mapping": common_provenance["processor_mapping"],
                  "map_scope": common_provenance["map_scope"],
                  "target_validity_source": common_provenance["target_validity_source"],
                  "actual_pose_nonoverlap": common_provenance["actual_pose_nonoverlap"]}
        for kind in (("targets", "inputs") if ledger["role"] in {"D0", "V0"} else ("inputs",)):
            rows = sorted(parent_manifest_rows[kind], key=lambda row: row["parent_log"])
            data = manifest_bytes(kind, ledger["role"], common, rows)
            manifests[kind] = {"data": data, "sha256": digest(data)}
        summary = {"schema": "skillformer_formal_extract_summary_v5", "role": ledger["role"],
                   "parents": len(ledger["entries"]), "records": sum(row["records"] for row in calibration_rows),
                   "exclusions": exclusion_total, "input_sha256": controls, "code_sha256": common_code,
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
    calibration = {"schema": "skillformer_extraction_calibration_report_v2", "contract_id": CONTRACT,
                   "role": ledger["role"], "aggregation_scope": request["aggregation_scope"],
                   "loader_authorization_eligible": full, "parents": calibration_rows,
                   "per_record_metrics_are_total_divided_by_parent_records": True,
                   "process_split": "leader versus all other final supervisor records",
                   "fixed_component_estimates": {"rchar": ols(calibration_rows, "rchar"),
                                                 "read_bytes": ols(calibration_rows, "read_bytes")},
                   "planning_only": True, "thresholds_changed": False}
    calibration_data = canonical(calibration)
    receipt_manifest = {"schema": "skillformer_parent_receipts_manifest_v2", "contract_id": CONTRACT,
                        "role": ledger["role"], "ledger_sha256": ledger_sha,
                        "aggregation_scope": request["aggregation_scope"], "receipts": receipts,
                        "numeric_arrays_read": False}
    receipt_manifest_data = canonical(receipt_manifest)
    final_receipt = {"schema": "skillformer_extraction_finalization_receipt_v2",
                     "contract_id": CONTRACT, "role": ledger["role"],
                     "aggregation_scope": request["aggregation_scope"],
                     "loader_authorization_eligible": full,
                     "request_sha256": request_sha, "ledger_sha256": ledger_sha,
                     "parents_csv": request["parents_csv"],
                     "finalizer_sha256": digest(Path(__file__).read_bytes()), "output": str(output),
                     "link_mode": request["link_mode"], "numeric_arrays_read": False,
                     "parent_receipts_manifest_sha256": digest(receipt_manifest_data),
                     "calibration_report_sha256": digest(calibration_data),
                     "inputs_manifest_sha256": manifests.get("inputs", {}).get("sha256"),
                     "targets_manifest_sha256": manifests.get("targets", {}).get("sha256"),
                     "summary_sha256": digest(summary_data) if summary_data is not None else None,
                     "summary_written_last": full, "created_at_utc": request["created_at_utc"]}
    with open(pending / "parent_receipts_manifest.json", "xb") as handle:
        handle.write(receipt_manifest_data)
    with open(pending / "calibration_report.json", "xb") as handle:
        handle.write(calibration_data)
    with open(pending / "finalization_receipt.json", "xb") as handle:
        handle.write(canonical(final_receipt))
    if full:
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
                "usage: formal_extraction_finalizer_v2.py LEDGER LEDGER_SHA REQUEST REQUEST_SHA OUTPUT")
        receipt = run(argv[0], argv[1], argv[2], argv[3], argv[4])
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"role": receipt["role"], "output": receipt["output"],
                      "aggregation_scope": receipt["aggregation_scope"],
                      "summary_sha256": receipt["summary_sha256"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
