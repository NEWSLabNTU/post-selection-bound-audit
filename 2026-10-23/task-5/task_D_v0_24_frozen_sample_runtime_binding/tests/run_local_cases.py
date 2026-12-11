"""Local genuine C/D calls with explicitly synthetic data; no free-space mock."""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import os
import pickle
import shutil
import sqlite3
import sys
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE / "code"))
from frozen_sample_expectations import file_sha256
from run_continuation import advance_once, canonical_hash
from c17_services import C17Services
from hard_stop_dispatcher import HardStopDispatcher, DispatchBoundaryReached


def write(path, value):
    with Path(path).open("x", encoding="utf-8") as handle:
        json.dump(value, handle, sort_keys=True, indent=2)
        handle.write("\n")


def bound(path):
    return {"path": str(path.resolve()), "sha256": file_sha256(path)}


def backup(source, target):
    before = file_sha256(source)
    src = sqlite3.connect(source.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)
    dst = sqlite3.connect(target)
    src.backup(dst)
    integrity = dst.execute("PRAGMA integrity_check").fetchone()[0]
    src.close()
    dst.close()
    if integrity != "ok" or before != file_sha256(source):
        raise RuntimeError("read-only snapshot copy failed")
    return {"source_sha256": before, "target_sha256": file_sha256(target), "integrity_check": integrity}


def build_fixture(root, *, name, upstream):
    root.mkdir()
    (root / "outputs").mkdir()
    (root / "work").mkdir()
    rows = []
    completed_ordinal = 2
    for ordinal in range(1, 4):
        bid = f"synthetic-batch-{ordinal:04d}"
        data = root / bid
        data.mkdir()
        anchors, identities, scenes, records, arows, conversion_rows = [], [], [], [], [], []
        for offset in range(2):
            rid, ts = f"SYNTHETIC-recording-{ordinal}-{offset}", ordinal * 1000000 + offset
            start = f"SYNTHETIC-scene-{ordinal}-{offset}"
            targets = (["ego", f"car-{ordinal}"] if offset == 0 and ordinal % 2 else [f"bus-{ordinal}-{offset}"])
            anchor = {"recording_id": rid, "actual_anchor_timestamp_us": ts, "start_token": start,
                      "eligible_vehicle_track_ids_json": json.dumps(targets),
                      "eligible_vehicle_target_count": len(targets)}
            anchor['actual_anchor_token'] = f'{ordinal*16+offset:016x}'
            anchor['model_timestamps_sha256'] = canonical_hash([ordinal,offset,'synthetic_81_frame_times'])
            conversion_rows.append({**anchor, 'expected_timestamps_sha256':anchor['model_timestamps_sha256']})
            del anchor['start_token']
            anchors.append(anchor)
            identities.append([rid, ts])
            arows.append({key: anchor[key] for key in ("recording_id", "actual_anchor_timestamp_us",
                                                       "eligible_vehicle_track_ids_json", "eligible_vehicle_target_count")})
            sdc = {"type": "VEHICLE", "metadata": {"object_id": "ego", "nuplan_id": "ego",
                   "type": "VEHICLE", "track_length": 81}, "state": {"valid": [True] * 81,
                   "position": [[0, 0, 0] for _ in range(81)]}}
            if name == "sdc_failure_at_k" and ordinal == completed_ordinal and offset == 0:
                sdc["metadata"]["nuplan_id"] = "SYNTHETIC_WRONG_TRACK"
            scene = {"metadata": {"scenario_id": start, "sdc_id": "ego", "log_name": rid + "_synthetic"},
                     "tracks": {"ego": sdc}}
            path = data / (start + ".pkl")
            with path.open("xb") as handle:
                pickle.dump(scene, handle)
            scenes.append({**bound(path), "recording_id": rid, "actual_anchor_timestamp_us": ts})
            records.extend({"scenario_id": start, "center_objects_id": target} for target in targets)
        if name == "gate_failure_at_k" and ordinal == completed_ordinal:
            records.pop()
        a = data / "synthetic_A.csv.gz"
        with gzip.open(a, "wt", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(arows[0]))
            writer.writeheader()
            writer.writerows(arows)
        sample, member, manifest, targets_file = (data / x for x in ("sample.json", "identities.json", "scenes.json", "targets.json"))
        write(sample, {"synthetic": True, "batch_id": bid, "anchors": anchors})
        write(member, identities)
        write(manifest, {"synthetic": True, "batch_id": bid, "scenes": scenes})
        write(targets_file, {"synthetic": True, "records": records})
        if name == 'historical_runtime_wrong_token' and ordinal == completed_ordinal:
            conversion_rows[0]['actual_anchor_token'] = 'ffffffffffffffff'
        conversion = data/'conversion_binding.json'
        write(conversion, {'schema':'task-d-train-c-bound-v0.1', 'batch_id':bid, 'synthetic':True, 'rows':conversion_rows})
        row = {"batch_id": bid, "ordinal": ordinal, "sample": bound(sample), "a_targets": bound(a),
               "identities": bound(member), "scene_manifest": bound(manifest),
               "target_artifact": {**bound(targets_file), "format": "synthetic_target_table_json"},
               "model_window_frames": 81, "logical_limit_bytes": 4097,
               "task_id": "synthetic-task-" + bid, "component": "synthetic-continuation",
               "output_root": str(root / "outputs" / bid), "synthetic_committed_bytes": 4096,
               "read_config_sha256": canonical_hash({"format": "synthetic_target_table_json", "workers": 1})}
        row['conversion_binding'] = bound(conversion)
        if name == 'historical_runtime_hash_mismatch' and ordinal == completed_ordinal:
            row['conversion_binding']['sha256'] = '0'*64
        rows.append(row)
    historical = True
    copy_receipt = None
    if historical:
        source = upstream / "task_D_v0_18_autobot_close_and_continuation_rehearsal/server_capture"
        source /= "preclose_live_backup/ledger.sqlite3" if name == "historical_preclose" else "postclose_live_backup/ledger.sqlite3"
        copy_receipt = backup(source, root / "budget.sqlite3")
    plan = {
        "mode": "SYNTHETIC_ISOLATION", "data_provenance": "ALL_SAMPLE_AND_SCENE_INPUTS_SYNTHETIC",
        "authorization": {key: False for key in ("production", "continuation", "wayformer", "full_h5", "training")},
        "execution": {"maximum_conversion_processes": 1, "internal_threads": 1, "gpu": False},
        "isolation_root": str(root), "budget_database": str(root / "budget.sqlite3"),
        "batch_database": str(root / "batch.sqlite3"), "output_root": str(root / "outputs"),
        "endpoint": str(root / "isolated.sock"), "work_directory": str(root / "work"),
        "budget_fixture_kind": "HISTORICAL_COPY" if historical else "SYNTHETIC",
        "synthetic_stage_exhausted": name == "insufficient_stage_budget",
        "batches": rows,
        "checker": {**bound(PACKAGE / "code/corrected_target_gate.py"), "python": sys.executable, "timeout_seconds": 30},
        "remaining_list_sha256": canonical_hash([row["identities"] for row in rows[completed_ordinal:]]),
        "conversion_config_sha256": canonical_hash({"synthetic": True, "conversion_enabled": False}),
        "estimate_config_sha256": canonical_hash({"synthetic_logical_limit_bytes": 4097}),
        "c_code_bundle_sha256": "71ad53bb80f1f69d8f6172282941c0d42d47d2ce0b1b7945430a9c5a936e15f8",
    }
    if historical:
        v18 = upstream / "task_D_v0_18_autobot_close_and_continuation_rehearsal/server_capture/upstream/D_v0_12"
        plan["held_binding"] = {"binding_path": str(v18 / "HELD_EXCEPTION_BINDING.json"),
                                "checker_path": str(v18 / "held_exception.py")}
    path = root / "plan.json"
    write(path, plan)
    expected_sha = file_sha256(path)
    if name == "next_batch_sample_hash_changed":
        sample_path = Path(rows[completed_ordinal]["sample"]["path"])
        # Explicit synthetic corruption fixture, not an altered frozen list.
        with sample_path.open("a", encoding="utf-8") as handle:
            handle.write(" ")
    if name == "machine_plan_hash_mismatch":
        expected_sha = "0" * 64
    return path, expected_sha, f"synthetic-batch-{completed_ordinal:04d}", copy_receipt


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--upstream", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    output.mkdir(parents=True)
    cases = ['historical_runtime_positive','historical_runtime_wrong_token','historical_runtime_hash_mismatch']
    results = []
    expected_errors = {'historical_runtime_wrong_token':'conversion binding actual anchor token mismatch',
                       'historical_runtime_hash_mismatch':'conversion binding hash mismatch'}
    for name in cases:
        case = output / name
        path, expected_sha, completed_id, copy_receipt = build_fixture(case, name=name, upstream=args.upstream)
        services = C17Services(c_code=args.upstream / "task_C_v1_7/code",
                              budget_code=args.upstream / "task_C_v1_2/code",
                              plan_sha256=expected_sha, completed_batch_id=completed_id)
        dispatcher = HardStopDispatcher(isolation_root=case, receipt_path=case / "dispatch.json")
        error, boundary = None, False
        previous_cwd = Path.cwd()
        try:
            os.chdir(case / 'work')
            advance_once(plan_path=path, expected_plan_sha256=expected_sha,
                         completed_batch_id=completed_id, services=services, dispatcher=dispatcher)
            error = "entry returned without a hard-stop receipt"
        except DispatchBoundaryReached:
            boundary = True
        except Exception as exc:
            error = type(exc).__name__ + ": " + str(exc)
        finally:
            os.chdir(previous_cwd)
            services.close()
        if name in expected_errors:
            passed = bool(error and expected_errors[name] in error and dispatcher.calls == 0 and not dispatcher.receipt.exists())
            status = "PASS_EXPECTED_REJECTION" if passed else "FAIL_UNEXPECTED_RESULT"
        else:
            status = "PASS_DISPATCH_ONCE" if boundary and dispatcher.calls == 1 else "BLOCKED_NO_DISPATCH"
        result = {"case": name, "status": status, "error": error,
                  "entry_calls": 1, "retry_count": 0, "dispatcher_calls": dispatcher.calls,
                  "receipt_exists": dispatcher.receipt.exists(), "service_calls": services.calls,
                  "plan_sha256": file_sha256(path), "historical_copy": copy_receipt,
                  "free_bytes_observed_locally": shutil.disk_usage(case).free,
                  "production_connection": False, "synthetic_sample_data": True}
        result['isolation_boundary'] = getattr(services, 'boundary', None)
        result['real_reserve_receipt'] = getattr(services, 'reserve_receipt', None)
        result['persisted_reservation_row'] = getattr(services, 'reservation_row', None)
        result['live_space_evidence'] = getattr(services, 'live_space', None)
        if hasattr(services, "last_checker_result"):
            write(case / "checker_result.json", services.last_checker_result)
        if boundary:
            receipt = json.loads(dispatcher.receipt.read_text())
            assert receipt["caller_function"] == "advance_once"
            assert receipt["caller_sha256"] == file_sha256(PACKAGE / "code/run_continuation.py")
            assert receipt['plan_sha256'] == file_sha256(path)
            assert receipt['batch_id'] == 'synthetic-batch-0003'
            assert receipt['isolated_reservation_token'] == services.reserve_receipt['token']
            assert services.reservation_row['reserved_bytes'] == 73728
            assert services.calls.count('reserve') == 1
            result["dispatch_receipt"] = receipt
        write(case / "RESULT.json", result)
        results.append(result)
    final = {"status": "PASS" if all(r["status"].startswith("PASS") for r in results) else "PARTIAL_BLOCKED",
             "cases": results, "entry_sha256": file_sha256(PACKAGE / "code/run_continuation.py"),
             "c_code_modified": False, "production_authorized": False, "continuation_authorized": False,
             "formal_batch_samples_generated": False, "df_mocked": False}
    write(output / "RESULT.json", final)
    print(json.dumps(final, sort_keys=True))
    return 0 if final["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
