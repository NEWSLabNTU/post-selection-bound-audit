import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import numpy as np

import formal_extraction_finalizer_v1 as finalizer
import formal_extraction_ledger_v1 as ledger_tool
import formal_parent_receipt_v1 as receipt_tool
from formal_data_store_v5 import INPUT_SPEC, TARGET_SPEC, load_group, manifest_bytes, write_group


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def put(path, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_bytes(data)
    return {"path": str(Path(path).resolve()), "sha256": sha(path)}


def arrays(spec, count, prefix):
    result = {name: np.zeros((count,) + tail, dtype=dtype) for name, (dtype, tail) in spec.items()}
    result["record_id"] = np.asarray(["%s-%03d" % (prefix, index) for index in range(count)], dtype="<U64")
    if "agent_count" in result:
        result["agent_count"][:] = 1
        result["lane_count"][:] = 1
        result["agent_valid_mask"][:, 0, :] = True
        result["map_valid_mask"][:, 0, :] = True
    return result


class ParentPipelineTests(unittest.TestCase):
    def make_parent(self, root, parent, count, index, stderr=b""):
        attempt = Path(root) / ("attempt-%d" % index)
        role_dir = attempt / "formal_output" / "D0"
        (role_dir / "inputs").mkdir(parents=True)
        (role_dir / "targets").mkdir()
        (role_dir / "exclusions").mkdir()
        input_files = write_group(role_dir / "inputs" / parent, arrays(INPUT_SPEC, count, parent), "inputs")
        target_files = write_group(role_dir / "targets" / parent, arrays(TARGET_SPEC, count, parent), "targets")
        exclusion_value = {"A_future_validity": "NOT_APPLICABLE", "exclusions": [], "parent_log": parent}
        exclusion_data = receipt_tool.canonical(exclusion_value)
        exclusion_path = role_dir / "exclusions" / (parent + ".json")
        exclusion_path.write_bytes(exclusion_data)
        controls = {"policy": ("%x" % (index + 1)) * 64, "freeze": "a" * 64,
                    "parents": "b" * 64, "request": ("%x" % (index + 3)) * 64,
                    "contract": "c" * 64}
        code = {"formal_data_extract_v5.py": "d" * 64}
        common = {"freeze_sha256": controls["freeze"], "control_sha256": controls,
                  "sampling_rule": "nearest_grid_v3", "code_sha256": code,
                  "store": "per_parent_npy_v5", "numpy_version": np.__version__,
                  "future_validity": "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED",
                  "processor_mapping": "19 neighbors plus ego; presence-aware selection before truncation",
                  "map_scope": "at most 60 lane/lane_connector records; no separate route/crosswalk groups; config reference 75 is not implemented",
                  "target_validity_source": "actual future pose gaps and finite 30x2 target values; no prediction errors",
                  "actual_pose_nonoverlap": "D0/V0 checked; touching half-open boundaries permitted"}
        inputs_data = manifest_bytes("inputs", "D0", common, [
            {"parent_log": parent, "records": count, "files": input_files,
             "exclusions_sha256": hashlib.sha256(exclusion_data).hexdigest()}
        ])
        targets_data = manifest_bytes("targets", "D0", common, [
            {"parent_log": parent, "records": count, "files": target_files}
        ])
        (role_dir / "inputs_manifest.json").write_bytes(inputs_data)
        (role_dir / "targets_manifest.json").write_bytes(targets_data)
        summary = {"schema": "skillformer_formal_extract_summary_v5", "role": "D0", "parents": 1,
                   "records": count, "exclusions": 0, "input_sha256": controls, "code_sha256": code,
                   "sampling_rule": common["sampling_rule"], "store": common["store"],
                   "numpy_version": common["numpy_version"], "A_future_read": False, "B_access": False,
                   "validation_scope": "extraction only; no training or final G1 authorization",
                   "processor_mapping": common["processor_mapping"], "map_scope": common["map_scope"],
                   "target_validity_source": common["target_validity_source"],
                   "actual_pose_nonoverlap": common["actual_pose_nonoverlap"],
                   "inputs_manifest_sha256": hashlib.sha256(inputs_data).hexdigest(),
                   "targets_manifest_sha256": hashlib.sha256(targets_data).hexdigest()}
        summary_data = receipt_tool.canonical(summary)
        (role_dir / "summary.json").write_bytes(summary_data)
        shard_bytes, map_bytes = 1000 + index, 2000
        limits = {"shard_bytes": shard_bytes, "map_bytes": map_bytes,
                  "read_bytes": shard_bytes + map_bytes + (2 << 30),
                  "rchar": 4 * (shard_bytes + map_bytes) + (512 << 20),
                  "output_bytes": 64 << 20}
        rchar, read_bytes = 100000 + count * 1000 + index * 100, 50000 + count * 500 + index * 50
        supervisor = {"schema": "skillformer_proc_io_supervisor_receipt_v4", "status": "completed",
                      "leader_exit_code": 0, "leader_pid": 100 + index, "group_clear": True,
                      "final_measurement_complete": True, "final_measurement_error": False, "errors": [],
                      "monitor_error": None, "early_stop_trigger": None, "final_limit_trigger": None,
                      "retry_performed": False, "partial_output_deleted": False,
                      "shard_bytes": shard_bytes, "map_bytes": map_bytes,
                      "limits": {key: limits[key] for key in ("output_bytes", "rchar", "read_bytes")},
                      "final_cumulative": {"rchar": rchar, "read_bytes": read_bytes,
                                           "wchar": 1000, "write_bytes": 1000},
                      "final_output_bytes": 10000 + count,
                      "final_records": [
                          {"pid": 100 + index, "exit_code": 0,
                           "proc_io": {"rchar": rchar - 100, "read_bytes": read_bytes - 50,
                                       "wchar": 1000, "write_bytes": 1000},
                           "wait4": {"ru_maxrss_kib": 123000 + index}},
                          {"pid": 200 + index, "exit_code": 0,
                           "proc_io": {"rchar": 100, "read_bytes": 50, "wchar": 0, "write_bytes": 0},
                           "wait4": {"ru_maxrss_kib": 1000}}]}
        evidence = {}
        evidence["supervisor_receipt"] = put(attempt / "supervisor_receipt.json",
                                               receipt_tool.canonical(supervisor))
        evidence["stdout"] = put(attempt / "stdout.bin", summary_data)
        evidence["stderr"] = put(attempt / "stderr.bin", stderr)
        evidence["gnu_time"] = put(attempt / "gnu_time.txt",
                                    b"Elapsed (wall clock) time (h:mm:ss or m:ss): 0:01.25\n"
                                    b"Maximum resident set size (kbytes): 123000\nExit status: 0\n")
        evidence["exit_code"] = put(attempt / "exit_code.txt", b"0\n")
        decision = {"schema": "skillformer_parent_engineering_acceptance_decision_v1",
                    "contract_id": receipt_tool.CONTRACT, "role": "D0", "parent_log": parent,
                    "attempt_id": "attempt-%d" % index, "decision": "PASS",
                    "stderr_disposition": "REVIEWED_NONFATAL" if stderr else "EMPTY",
                    "arrays_checked": index == 1, "review_reference": "synthetic-gate-%d" % index}
        decision_pin = put(attempt / "acceptance_decision.json", receipt_tool.canonical(decision))
        spec = {"schema": "skillformer_parent_receipt_spec_v1", "contract_id": receipt_tool.CONTRACT,
                "role": "D0", "parent_log": parent, "attempt_id": "attempt-%d" % index,
                "role_output_dir": str(role_dir.resolve()), "evidence": evidence,
                "expected_limits": limits, "stat_report_sha256": "e" * 64,
                "map_report_sha256": "f" * 64, "control_sha256": controls,
                "acceptance_decision": decision_pin}
        spec_path = attempt / "receipt_spec.json"
        spec_path.write_bytes(receipt_tool.canonical(spec))
        receipt_path = attempt / "parent_receipt.json"
        receipt = receipt_tool.run(str(spec_path.resolve()), sha(spec_path), str(receipt_path.resolve()))
        return {"attempt": attempt, "role_dir": role_dir, "controls": controls,
                "receipt": receipt, "receipt_path": receipt_path, "receipt_sha": sha(receipt_path),
                "summary_path": role_dir / "summary.json", "spec_path": spec_path, "spec": spec}

    def ledger_with_receipts(self, root, parents):
        plan = {"schema": "skillformer_extraction_ledger_plan_v1", "contract_id": ledger_tool.CONTRACT,
                "role": "D0", "freeze_sha256": "a" * 64, "parents_sha256": "b" * 64,
                "parents": sorted(item["receipt"]["parent_log"] for item in parents),
                "created_at_utc": "2026-10-31T00:00:00+00:00"}
        plan_path = Path(root) / "plan.json"
        plan_path.write_bytes(receipt_tool.canonical(plan))
        current = Path(root) / "ledger-0.json"
        ledger_tool.init(str(plan_path.resolve()), sha(plan_path), str(current.resolve()))
        revision = 0
        for item in sorted(parents, key=lambda value: value["receipt"]["parent_log"]):
            for state, record in (("RUNNING", None), ("ENGINEERING_ACCEPTED",
                                    {"path": str(item["receipt_path"].resolve()),
                                     "sha256": item["receipt_sha"]})):
                previous = "NOT_STARTED" if state == "RUNNING" else "RUNNING"
                transition = {"schema": "skillformer_extraction_ledger_transition_v1",
                              "contract_id": ledger_tool.CONTRACT, "role": "D0",
                              "parent_log": item["receipt"]["parent_log"], "from_state": previous,
                              "to_state": state, "attempt_id": item["receipt"]["attempt_id"],
                              "occurred_at_utc": "2026-10-31T00:%02d:00+00:00" % (revision + 1),
                              "request_sha256": item["controls"]["request"],
                              "policy_sha256": item["controls"]["policy"], "record": record}
                change = Path(root) / ("change-%d.json" % revision)
                change.write_bytes(receipt_tool.canonical(transition))
                next_path = Path(root) / ("ledger-%d.json" % (revision + 1))
                ledger_tool.transition(str(current.resolve()), sha(current), str(change.resolve()), sha(change),
                                       str(next_path.resolve()))
                current, revision = next_path, revision + 1
        return current

    def test_end_to_end_receipt_ledger_finalizer_and_calibration(self):
        with tempfile.TemporaryDirectory() as root:
            parents = [self.make_parent(root, "2021.01.01.00.00.00_veh-01", 2, 1),
                       self.make_parent(root, "2021.01.02.00.00.00_veh-02", 5, 2, b"known warning\n")]
            ledger = self.ledger_with_receipts(root, parents)
            controls = {"policy": "1" * 64, "freeze": "a" * 64, "parents": "b" * 64,
                        "request": "2" * 64, "contract": "c" * 64}
            request = {"schema": "skillformer_extraction_finalizer_request_v1",
                       "contract_id": finalizer.CONTRACT, "role": "D0", "ledger_sha256": sha(ledger),
                       "expected_parents": sorted(item["receipt"]["parent_log"] for item in parents),
                       "aggregate_control_sha256": controls,
                       "link_mode": "same_filesystem_hardlink_without_array_read",
                       "created_at_utc": "2026-10-31T01:00:00+00:00"}
            request_path = Path(root) / "finalizer_request.json"
            request_path.write_bytes(receipt_tool.canonical(request))
            output = Path(root) / "published" / "D0"
            output.parent.mkdir()
            original_read_bytes = Path.read_bytes

            def refuse_array_read(path):
                if path.suffix == ".npy":
                    raise AssertionError("finalizer opened a numeric array")
                return original_read_bytes(path)

            with mock.patch.object(Path, "read_bytes", refuse_array_read):
                result = finalizer.run(str(ledger.resolve()), sha(ledger), str(request_path.resolve()),
                                       sha(request_path), str(output.resolve()))
            self.assertTrue(output.is_dir())
            self.assertFalse(result["numeric_arrays_read"])
            summary = json.loads((output / "summary.json").read_bytes())
            self.assertEqual((summary["parents"], summary["records"]), (2, 7))
            calibration = json.loads((output / "calibration_report.json").read_bytes())
            self.assertEqual(len(calibration["parents"]), 2)
            self.assertTrue(calibration["fixed_component_estimates"]["rchar"]["estimable"])
            self.assertTrue(calibration["fixed_component_estimates"]["read_bytes"]["estimable"])
            source = parents[0]["role_dir"] / "inputs" / parents[0]["receipt"]["parent_log"] / "agents.npy"
            linked = output / "inputs" / parents[0]["receipt"]["parent_log"] / "agents.npy"
            self.assertEqual((os.stat(source).st_dev, os.stat(source).st_ino),
                             (os.stat(linked).st_dev, os.stat(linked).st_ino))
            inputs_manifest = json.loads((output / "inputs_manifest.json").read_bytes())
            for entry in inputs_manifest["parents"]:
                arrays_loaded, _ = load_group(output / entry["directory"], entry["files"], "inputs")
                self.assertEqual(len(arrays_loaded["record_id"]), entry["records"])

    def test_receipt_refuses_missing_summary_and_failed_supervisor(self):
        with tempfile.TemporaryDirectory() as root:
            item = self.make_parent(root, "2021.01.03.00.00.00_veh-03", 1, 3)
            item["summary_path"].unlink()
            output = item["attempt"] / "receipt-second.json"
            with self.assertRaisesRegex(receipt_tool.Refused, "summary"):
                receipt_tool.run(str(item["spec_path"].resolve()), sha(item["spec_path"]), str(output.resolve()))
        with tempfile.TemporaryDirectory() as root:
            item = self.make_parent(root, "2021.01.04.00.00.00_veh-04", 1, 4)
            pin = item["spec"]["evidence"]["supervisor_receipt"]
            supervisor = json.loads(Path(pin["path"]).read_bytes())
            supervisor["status"] = "supervisor_error"
            Path(pin["path"]).write_bytes(receipt_tool.canonical(supervisor))
            item["spec"]["evidence"]["supervisor_receipt"]["sha256"] = sha(pin["path"])
            item["spec_path"].write_bytes(receipt_tool.canonical(item["spec"]))
            with self.assertRaisesRegex(receipt_tool.Refused, "complete cleanly"):
                receipt_tool.run(str(item["spec_path"].resolve()), sha(item["spec_path"]),
                                 str((item["attempt"] / "receipt-second.json").resolve()))

    def test_finalizer_refuses_nonaccepted_parent(self):
        with tempfile.TemporaryDirectory() as root:
            item = self.make_parent(root, "2021.01.05.00.00.00_veh-05", 1, 5)
            plan = {"schema": "skillformer_extraction_ledger_plan_v1", "contract_id": ledger_tool.CONTRACT,
                    "role": "D0", "freeze_sha256": "a" * 64, "parents_sha256": "b" * 64,
                    "parents": [item["receipt"]["parent_log"]],
                    "created_at_utc": "2026-10-31T00:00:00+00:00"}
            plan_path, ledger = Path(root) / "plan.json", Path(root) / "ledger.json"
            plan_path.write_bytes(receipt_tool.canonical(plan))
            ledger_tool.init(str(plan_path.resolve()), sha(plan_path), str(ledger.resolve()))
            controls = {"policy": "1" * 64, "freeze": "a" * 64, "parents": "b" * 64,
                        "request": "2" * 64, "contract": "c" * 64}
            request = {"schema": "skillformer_extraction_finalizer_request_v1",
                       "contract_id": finalizer.CONTRACT, "role": "D0", "ledger_sha256": sha(ledger),
                       "expected_parents": [item["receipt"]["parent_log"]],
                       "aggregate_control_sha256": controls,
                       "link_mode": "same_filesystem_hardlink_without_array_read",
                       "created_at_utc": "2026-10-31T01:00:00+00:00"}
            request_path = Path(root) / "request.json"
            request_path.write_bytes(receipt_tool.canonical(request))
            output = Path(root) / "published" / "D0"
            output.parent.mkdir()
            with self.assertRaisesRegex(receipt_tool.Refused, "ENGINEERING_ACCEPTED"):
                finalizer.run(str(ledger.resolve()), sha(ledger), str(request_path.resolve()),
                              sha(request_path), str(output.resolve()))

    def test_terminal_ledger_entry_cannot_restart(self):
        with tempfile.TemporaryDirectory() as root:
            item = self.make_parent(root, "2021.01.06.00.00.00_veh-06", 1, 6)
            ledger = self.ledger_with_receipts(root, [item])
            change = {"schema": "skillformer_extraction_ledger_transition_v1",
                      "contract_id": ledger_tool.CONTRACT, "role": "D0",
                      "parent_log": item["receipt"]["parent_log"],
                      "from_state": "ENGINEERING_ACCEPTED", "to_state": "RUNNING",
                      "attempt_id": "attempt-7", "occurred_at_utc": "2026-10-31T02:00:00+00:00",
                      "request_sha256": "7" * 64, "policy_sha256": "8" * 64, "record": None}
            change_path = Path(root) / "illegal-retry.json"
            change_path.write_bytes(receipt_tool.canonical(change))
            with self.assertRaisesRegex(receipt_tool.Refused, "not permitted"):
                ledger_tool.transition(str(ledger.resolve()), sha(ledger), str(change_path.resolve()),
                                       sha(change_path), str((Path(root) / "ledger-illegal.json").resolve()))


if __name__ == "__main__":
    unittest.main()
