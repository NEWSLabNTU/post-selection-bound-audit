import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import numpy as np

import formal_extraction_finalizer_v2 as finalizer
import formal_extraction_ledger_v2 as ledger_tool
import formal_parent_receipt_v2 as receipt_tool
import proc_io_supervisor_v4
from formal_data_store_v5 import INPUT_SPEC, TARGET_SPEC, load_group, manifest_bytes, write_group


HEADER = "role,recording_id,vehicle_day,city,pool,archive,db_shards,frames,grid_points,valid_anchors_provisional,metadata_verified\n"
REAL_RECEIPT_SHA = "a1da6895b0edf710cad333aa07fb4d4e0b27cab9646b943cf4e77b9b08b92148"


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


class ParentPipelineV2Tests(unittest.TestCase):
    def context(self, root, parents):
        work_root = Path(root) / "work"
        parents_csv = work_root / "controls" / "parents.csv"
        parents_csv.parent.mkdir(parents=True)
        rows = ["D0,%s,2021.01.%02d_veh-%02d,boston,reservoir,train_boston,1,1000,50,40,True\n"
                % (parent, index + 1, index + 1) for index, parent in enumerate(sorted(parents))]
        parents_csv.write_bytes((HEADER + "".join(rows)).encode("utf-8"))
        return {"work_root": work_root,
                "parents_pin": {"path": str(parents_csv.resolve()), "sha256": sha(parents_csv)}}

    def make_parent(self, root, context, parent, count, index, stderr=b"", attempt_id=None,
                    request_sha=None, policy_sha=None):
        attempt_id = attempt_id or "attempt-%d" % index
        request_sha = request_sha or (("%x" % (index + 3)) * 64)[:64]
        policy_sha = policy_sha or (("%x" % (index + 1)) * 64)[:64]
        attempt = Path(root) / attempt_id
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
        controls = {"policy": policy_sha, "freeze": "a" * 64,
                    "parents": context["parents_pin"]["sha256"], "request": request_sha,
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
        supervisor_path = attempt / "supervisor_receipt.json"
        proc_io_supervisor_v4.write_receipt(str(supervisor_path), supervisor)
        evidence = {"supervisor_receipt": {"path": str(supervisor_path.resolve()),
                                            "sha256": sha(supervisor_path)},
                    "stdout": put(attempt / "stdout.bin", summary_data),
                    "stderr": put(attempt / "stderr.bin", stderr),
                    "gnu_time": put(attempt / "gnu_time.txt",
                                    b"Elapsed (wall clock) time (h:mm:ss or m:ss): 0:01.25\n"
                                    b"Maximum resident set size (kbytes): 123000\nExit status: 0\n"),
                    "exit_code": put(attempt / "exit_code.txt", b"0\n")}
        stat_report = {"schema": "skillformer_parent_shard_stat_report_v3",
                       "contract_id": receipt_tool.CONTRACT, "parents_csv": context["parents_pin"],
                       "parents": [{"role": "D0", "parent_log": parent, "archive": "train_boston",
                                    "city": "boston", "shard_count": 1,
                                    "total_size_bytes": shard_bytes,
                                    "db_files": [{"path": "/synthetic/%s.db" % parent,
                                                  "size_bytes": shard_bytes}]}],
                       "map_files": [{"location": "us-ma-boston", "version": "9.12.1817",
                                      "size_bytes": map_bytes}],
                       "data_opened": False, "map_content_opened": False, "directory_listed": False}
        map_report = {"schema": "skillformer_server_parent_map_report_v4",
                      "contract_id": receipt_tool.CONTRACT, "role": "D0", "parent_log": parent,
                      "archive": "train_boston", "city": "boston", "parents_csv": context["parents_pin"],
                      "aligned_by_precommitted_rule": True,
                      "map": {"location": "us-ma-boston", "version": "9.12.1817",
                              "size_bytes": map_bytes}}
        stat_pin = put(attempt / "stat_report.json", receipt_tool.canonical(stat_report))
        map_pin = put(attempt / "map_report.json",
                      (json.dumps(map_report, sort_keys=True, indent=2) + "\n").encode("utf-8"))
        decision = {"schema": "skillformer_parent_engineering_acceptance_decision_v1",
                    "contract_id": receipt_tool.CONTRACT, "role": "D0", "parent_log": parent,
                    "attempt_id": attempt_id, "decision": "PASS",
                    "stderr_disposition": "REVIEWED_NONFATAL" if stderr else "EMPTY",
                    "arrays_checked": index == 1, "review_reference": "synthetic-gate-%d" % index}
        decision_pin = put(attempt / "acceptance_decision.json", receipt_tool.canonical(decision))
        spec = {"schema": "skillformer_parent_receipt_spec_v2", "contract_id": receipt_tool.CONTRACT,
                "role": "D0", "parent_log": parent, "attempt_id": attempt_id,
                "role_output_dir": str(role_dir.resolve()), "evidence": evidence,
                "expected_limits": limits, "stat_report": stat_pin, "map_report": map_pin,
                "control_sha256": controls, "acceptance_decision": decision_pin}
        spec_path = attempt / "receipt_spec.json"
        spec_path.write_bytes(receipt_tool.canonical(spec))
        receipt_path = attempt / "parent_receipt.json"
        receipt = receipt_tool.run(str(spec_path.resolve()), sha(spec_path), str(receipt_path.resolve()))
        return {"attempt": attempt, "role_dir": role_dir, "controls": controls,
                "receipt": receipt, "receipt_path": receipt_path, "receipt_sha": sha(receipt_path),
                "summary_path": role_dir / "summary.json", "spec_path": spec_path, "spec": spec,
                "stat_path": Path(stat_pin["path"]), "map_path": Path(map_pin["path"])}

    def init_ledger(self, root, context, parents):
        plan = {"schema": "skillformer_extraction_ledger_plan_v2", "contract_id": ledger_tool.CONTRACT,
                "role": "D0", "freeze_sha256": "a" * 64,
                "parents_sha256": context["parents_pin"]["sha256"], "parents": sorted(parents),
                "created_at_utc": "2026-10-31T00:00:00+00:00"}
        plan_path = Path(root) / "plan.json"
        plan_path.write_bytes(receipt_tool.canonical(plan))
        ledger = Path(root) / "ledger-0.json"
        ledger_tool.init(str(plan_path.resolve()), sha(plan_path), str(ledger.resolve()))
        return ledger

    def apply(self, root, current, revision, parent, from_state, to_state, attempt_id,
              request_sha, policy_sha, record=None, retry_approval=None):
        change = {"schema": "skillformer_extraction_ledger_transition_v2",
                  "contract_id": ledger_tool.CONTRACT, "role": "D0", "parent_log": parent,
                  "from_state": from_state, "to_state": to_state, "attempt_id": attempt_id,
                  "occurred_at_utc": "2026-10-31T00:%02d:00+00:00" % (revision + 1),
                  "request_sha256": request_sha, "policy_sha256": policy_sha,
                  "record": record, "retry_approval": retry_approval}
        change_path = Path(root) / ("change-%d.json" % revision)
        change_path.write_bytes(receipt_tool.canonical(change))
        next_path = Path(root) / ("ledger-%d.json" % (revision + 1))
        ledger_tool.transition(str(current.resolve()), sha(current), str(change_path.resolve()),
                               sha(change_path), str(next_path.resolve()))
        return next_path

    def ledger_with_receipts(self, root, context, items):
        current = self.init_ledger(root, context, [item["receipt"]["parent_log"] for item in items])
        revision = 0
        for item in sorted(items, key=lambda value: value["receipt"]["parent_log"]):
            parent, controls = item["receipt"]["parent_log"], item["controls"]
            current = self.apply(root, current, revision, parent, "NOT_STARTED", "RUNNING",
                                 item["receipt"]["attempt_id"], controls["request"], controls["policy"])
            revision += 1
            current = self.apply(root, current, revision, parent, "RUNNING", "ENGINEERING_ACCEPTED",
                                 item["receipt"]["attempt_id"], controls["request"], controls["policy"],
                                 {"path": str(item["receipt_path"].resolve()), "sha256": item["receipt_sha"]})
            revision += 1
        return current

    def finalizer_request(self, root, context, ledger, parents, scope=finalizer.FULL_SCOPE,
                          stamp="2026-10-31T01:00:00+00:00"):
        controls = {"policy": "1" * 64, "freeze": "a" * 64,
                    "parents": context["parents_pin"]["sha256"], "request": "2" * 64,
                    "contract": "c" * 64}
        request = {"schema": "skillformer_extraction_finalizer_request_v2",
                   "contract_id": finalizer.CONTRACT, "role": "D0", "ledger_sha256": sha(ledger),
                   "parents_csv": context["parents_pin"], "expected_parents": sorted(parents),
                   "aggregation_scope": scope, "aggregate_control_sha256": controls,
                   "link_mode": "same_filesystem_hardlink_without_array_read" if scope == finalizer.FULL_SCOPE
                   else "calibration_metadata_only_no_array_links", "created_at_utc": stamp}
        path = Path(root) / ("finalizer_request_%s.json" % hashlib.sha256(stamp.encode()).hexdigest()[:8])
        path.write_bytes(receipt_tool.canonical(request))
        return path

    def test_real_supervisor_readback_format_is_accepted_without_arrays(self):
        path = (Path(__file__).resolve().parents[1] / "runs" / "SF-OBS-BOUNDARY-20261026-v1"
                / "local_engineering_batch3" / "FIRST_D0_PREP_20261030" / "server_requests_20261030"
                / "FIRST_D0_READONLY_ACCEPTANCE_V1_ATTEMPT1" / "readback" / "supervisor_receipt.json")
        self.assertEqual(sha(path), REAL_RECEIPT_SHA)
        value, raw = receipt_tool.load_supervisor_receipt(
            {"path": str(path.resolve()), "sha256": REAL_RECEIPT_SHA})
        self.assertNotEqual(receipt_tool.canonical(value), raw)
        limits = {"shard_bytes": value["shard_bytes"], "map_bytes": value["map_bytes"],
                  **value["limits"]}
        cumulative, records = receipt_tool.validate_supervisor(value, limits)
        self.assertGreater(cumulative["rchar"], 0)
        self.assertGreaterEqual(len(records), 1)

    def test_receipt_pins_and_validates_stat_and_map_reports(self):
        parent = "2021.01.01.00.00.00_veh-01"
        with tempfile.TemporaryDirectory() as root:
            context = self.context(root, [parent])
            item = self.make_parent(root, context, parent, 2, 1)
            self.assertTrue(item["receipt"]["engineering_evidence"]["aligned_by_precommitted_rule"])
            self.assertEqual(item["receipt"]["stat_report"], item["spec"]["stat_report"])
            stat_value = json.loads(item["stat_path"].read_bytes())
            stat_value["parents"][0]["total_size_bytes"] += 1
            item["stat_path"].write_bytes(receipt_tool.canonical(stat_value))
            item["spec"]["stat_report"]["sha256"] = sha(item["stat_path"])
            item["spec_path"].write_bytes(receipt_tool.canonical(item["spec"]))
            with self.assertRaisesRegex(receipt_tool.Refused, "shard sum"):
                receipt_tool.run(str(item["spec_path"].resolve()), sha(item["spec_path"]),
                                 str((item["attempt"] / "receipt-second.json").resolve()))

    def test_full_role_finalizer_and_loader_compatible_output(self):
        parents = ["2021.01.01.00.00.00_veh-01", "2021.01.02.00.00.00_veh-02"]
        with tempfile.TemporaryDirectory() as root:
            context = self.context(root, parents)
            items = [self.make_parent(root, context, parents[0], 2, 1),
                     self.make_parent(root, context, parents[1], 5, 2, b"known warning\n")]
            ledger = self.ledger_with_receipts(root, context, items)
            request = self.finalizer_request(root, context, ledger, parents)
            output = Path(root) / "published" / "D0"
            output.parent.mkdir()
            original_read_bytes = Path.read_bytes

            def refuse_array_read(path):
                if path.suffix == ".npy":
                    raise AssertionError("finalizer opened a numeric array")
                return original_read_bytes(path)

            with mock.patch.object(Path, "read_bytes", refuse_array_read):
                result = finalizer.run(str(ledger.resolve()), sha(ledger), str(request.resolve()),
                                       sha(request), str(output.resolve()), str(context["work_root"]))
            self.assertTrue(result["loader_authorization_eligible"])
            summary = json.loads((output / "summary.json").read_bytes())
            self.assertEqual((summary["parents"], summary["records"]), (2, 7))
            calibration = json.loads((output / "calibration_report.json").read_bytes())
            self.assertEqual(calibration["aggregation_scope"], finalizer.FULL_SCOPE)
            self.assertTrue(calibration["fixed_component_estimates"]["rchar"]["estimable"])
            source = items[0]["role_dir"] / "inputs" / parents[0] / "agents.npy"
            linked = output / "inputs" / parents[0] / "agents.npy"
            self.assertEqual((os.stat(source).st_dev, os.stat(source).st_ino),
                             (os.stat(linked).st_dev, os.stat(linked).st_ino))
            manifest = json.loads((output / "inputs_manifest.json").read_bytes())
            for entry in manifest["parents"]:
                loaded, _ = load_group(output / entry["directory"], entry["files"], "inputs")
                self.assertEqual(len(loaded["record_id"]), entry["records"])

    def test_full_role_requires_all_frozen_parents_and_partial_has_no_loader_gate(self):
        all_parents = ["2021.01.03.00.00.00_veh-03", "2021.01.04.00.00.00_veh-04"]
        with tempfile.TemporaryDirectory() as root:
            context = self.context(root, all_parents)
            item = self.make_parent(root, context, all_parents[0], 1, 3)
            ledger = self.ledger_with_receipts(root, context, [item])
            full_request = self.finalizer_request(root, context, ledger, [all_parents[0]])
            published = Path(root) / "published"
            published.mkdir()
            with self.assertRaisesRegex(receipt_tool.Refused, "complete frozen role"):
                finalizer.run(str(ledger.resolve()), sha(ledger), str(full_request.resolve()),
                              sha(full_request), str((published / "D0").resolve()), str(context["work_root"]))
            partial_request = self.finalizer_request(root, context, ledger, [all_parents[0]],
                                                     finalizer.PARTIAL_SCOPE, "2026-10-31T01:01:00+00:00")
            output = published / "D0_calibration_partial"
            result = finalizer.run(str(ledger.resolve()), sha(ledger), str(partial_request.resolve()),
                                   sha(partial_request), str(output.resolve()), str(context["work_root"]))
            self.assertFalse(result["loader_authorization_eligible"])
            self.assertFalse((output / "summary.json").exists())
            self.assertFalse((output / "inputs_manifest.json").exists())
            self.assertFalse((output / "inputs").exists())

    def test_failed_attempt_retry_requires_pinned_user_approval_and_preserves_history(self):
        parent = "2021.01.05.00.00.00_veh-05"
        with tempfile.TemporaryDirectory() as root:
            context = self.context(root, [parent])
            request1, policy1 = "1" * 64, "2" * 64
            request2, policy2 = "3" * 64, "4" * 64
            item = self.make_parent(root, context, parent, 1, 5, attempt_id="attempt-2",
                                    request_sha=request2, policy_sha=policy2)
            ledger0 = self.init_ledger(root, context, [parent])
            ledger1 = self.apply(root, ledger0, 0, parent, "NOT_STARTED", "RUNNING",
                                 "attempt-1", request1, policy1)
            failure = {"schema": "skillformer_parent_failure_record_v1", "contract_id": ledger_tool.CONTRACT,
                       "role": "D0", "parent_log": parent, "attempt_id": "attempt-1",
                       "reason": "synthetic failure"}
            failure_pin = put(Path(root) / "failure.json", receipt_tool.canonical(failure))
            ledger2 = self.apply(root, ledger1, 1, parent, "RUNNING", "FAILED_PRESERVED",
                                 "attempt-1", request1, policy1, failure_pin)
            with self.assertRaisesRegex(receipt_tool.Refused, "retry requires"):
                self.apply(root, ledger2, 2, parent, "FAILED_PRESERVED", "RUNNING",
                           "attempt-2", request2, policy2)
            approval = {"schema": "skillformer_parent_retry_approval_v1", "contract_id": ledger_tool.CONTRACT,
                        "role": "D0", "parent_log": parent, "previous_attempt_id": "attempt-1",
                        "new_attempt_id": "attempt-2", "decision": "AUTHORIZE_ONE_RETRY",
                        "request_sha256": request2, "policy_sha256": policy2,
                        "user_decision_reference": "synthetic explicit user decision",
                        "approved_at_utc": "2026-10-31T00:03:00+00:00"}
            approval_pin = put(Path(root) / "retry_approval.json", receipt_tool.canonical(approval))
            ledger3 = self.apply(root, ledger2, 2, parent, "FAILED_PRESERVED", "RUNNING",
                                 "attempt-2", request2, policy2, retry_approval=approval_pin)
            ledger4 = self.apply(root, ledger3, 3, parent, "RUNNING", "ENGINEERING_ACCEPTED",
                                 "attempt-2", request2, policy2,
                                 {"path": str(item["receipt_path"].resolve()), "sha256": item["receipt_sha"]})
            value = ledger_tool.validate_ledger_chain(str(ledger4.resolve()), sha(ledger4))
            history = value["entries"][0]["attempt_history"]
            self.assertEqual([row["attempt_id"] for row in history], ["attempt-1", "attempt-2"])
            self.assertEqual(history[0]["terminal_record"]["kind"], "failure_record")
            self.assertEqual(history[1]["retry_approval"], approval_pin)

    def test_previous_ledger_sha_chain_is_checked(self):
        parent = "2021.01.06.00.00.00_veh-06"
        with tempfile.TemporaryDirectory() as root:
            context = self.context(root, [parent])
            ledger0 = self.init_ledger(root, context, [parent])
            ledger1 = self.apply(root, ledger0, 0, parent, "NOT_STARTED", "RUNNING",
                                 "attempt-1", "1" * 64, "2" * 64)
            genesis = json.loads(ledger0.read_bytes())
            genesis["updated_at_utc"] = "tampered"
            ledger0.write_bytes(receipt_tool.canonical(genesis))
            with self.assertRaisesRegex(receipt_tool.Refused, "SHA-256 differs"):
                ledger_tool.validate_ledger_chain(str(ledger1.resolve()), sha(ledger1))

    def test_new_request_can_retry_after_preserved_pending_hardlinks(self):
        parent = "2021.01.07.00.00.00_veh-07"
        with tempfile.TemporaryDirectory() as root:
            context = self.context(root, [parent])
            item = self.make_parent(root, context, parent, 2, 7)
            ledger = self.ledger_with_receipts(root, context, [item])
            request1 = self.finalizer_request(root, context, ledger, [parent],
                                              stamp="2026-10-31T01:10:00+00:00")
            published = Path(root) / "published"
            published.mkdir()
            output = published / "D0"
            with mock.patch.object(finalizer.os, "replace", side_effect=OSError("synthetic atomic rename failure")):
                with self.assertRaisesRegex(OSError, "synthetic atomic"):
                    finalizer.run(str(ledger.resolve()), sha(ledger), str(request1.resolve()), sha(request1),
                                  str(output.resolve()), str(context["work_root"]))
            source_array = item["role_dir"] / "inputs" / parent / "agents.npy"
            source_exclusion = item["role_dir"] / "exclusions" / (parent + ".json")
            self.assertGreater(os.stat(source_array).st_nlink, 1)
            self.assertGreater(os.stat(source_exclusion).st_nlink, 1)
            request2 = self.finalizer_request(root, context, ledger, [parent],
                                              stamp="2026-10-31T01:11:00+00:00")
            result = finalizer.run(str(ledger.resolve()), sha(ledger), str(request2.resolve()), sha(request2),
                                   str(output.resolve()), str(context["work_root"]))
            self.assertTrue(result["loader_authorization_eligible"])
            self.assertTrue((output / "summary.json").is_file())


if __name__ == "__main__":
    unittest.main()
