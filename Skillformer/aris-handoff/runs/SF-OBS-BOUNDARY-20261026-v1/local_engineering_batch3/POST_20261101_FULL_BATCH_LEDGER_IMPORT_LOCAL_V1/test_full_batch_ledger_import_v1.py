from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = next(parent for parent in HERE.parents if (parent / "aris-handoff" / "tools").is_dir())
TOOLS = ROOT / "aris-handoff" / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import formal_extraction_ledger_v2 as ledger_v2
import formal_full_batch_ledger_plan_v1 as batch_tool
import prepare_first_d0_import_v1 as import_tool


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def write_bytes(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    return {"path": str(path.resolve()), "sha256": sha(raw)}


def write_json(path, value, canonical_json=True):
    raw = canonical(value) if canonical_json else (json.dumps(value, indent=2) + "\n").encode("utf-8")
    return write_bytes(path, raw)


def tool_pin(path):
    raw = path.read_bytes()
    return {"path": str(path.resolve()), "sha256": sha(raw)}


P1 = "2021.01.01.00.00.01_veh-11"
P2 = "2021.01.01.00.00.02_veh-12"
P3 = "2021.01.01.00.00.03_veh-13"
HEX_A = "a" * 64
HEX_B = "b" * 64
HEX_C = "c" * 64
HEX_D = "d" * 64
HEX_E = "e" * 64


class LedgerFixture:
    def __init__(self, root, parents=None):
        self.root = Path(root)
        self.ledger_dir = self.root / "ledgers"
        self.ledger_dir.mkdir(parents=True)
        parents = parents or [P1, P2, P3]
        plan = {"schema": "skillformer_extraction_ledger_plan_v2",
                "contract_id": batch_tool.CONTRACT, "role": "D0",
                "freeze_sha256": HEX_A, "parents_sha256": HEX_B,
                "parents": sorted(parents), "created_at_utc": "2026-11-01T00:00:00+00:00"}
        plan_pin = write_json(self.ledger_dir / "ledger_plan.json", plan)
        genesis = self.ledger_dir / "ledger_revision_000000.json"
        ledger_v2.init(plan_pin["path"], plan_pin["sha256"], str(genesis))
        self.head = tool_pin(genesis)

    def transition(self, parent, from_state, to_state, attempt, record=None, suffix="x"):
        change = {"schema": "skillformer_extraction_ledger_transition_v2",
                  "contract_id": batch_tool.CONTRACT, "role": "D0", "parent_log": parent,
                  "from_state": from_state, "to_state": to_state, "attempt_id": attempt,
                  "occurred_at_utc": "2026-11-01T00:00:01+00:00",
                  "request_sha256": HEX_C, "policy_sha256": HEX_D,
                  "record": record, "retry_approval": None}
        change_pin = write_json(self.ledger_dir / ("transition_" + suffix + ".json"), change)
        old = json.loads(Path(self.head["path"]).read_text(encoding="utf-8"))
        out = self.ledger_dir / ("ledger_revision_%06d_%s.json" % (old["revision"] + 1, suffix))
        ledger_v2.transition(self.head["path"], self.head["sha256"],
                             change_pin["path"], change_pin["sha256"], str(out))
        self.head = tool_pin(out)
        return self.head


class FullBatchLedgerPlanTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=HERE)
        self.root = Path(self.temp.name)
        self.ledger = LedgerFixture(self.root)
        self.ledger_tool = tool_pin(TOOLS / "formal_extraction_ledger_v2.py")

    def tearDown(self):
        self.temp.cleanup()

    def plan_spec(self):
        return {"schema": "skillformer_full_batch_ledger_plan_spec_v1",
                "contract_id": batch_tool.CONTRACT, "role": "D0",
                "ledger_tool": self.ledger_tool,
                "authoritative_ledger": self.ledger.head,
                "batches": [
                    {"batch_id": "night-001", "parents": [P1],
                     "estimated_physical_read_bytes": 1000,
                     "estimated_rchar_bytes": 4000, "estimated_output_bytes": 100,
                     "estimated_peak_rss_kib": 500,
                     "estimated_wall_seconds": 100, "estimate_basis": "synthetic"},
                    {"batch_id": "night-002", "parents": [P2],
                     "estimated_physical_read_bytes": 2000,
                     "estimated_rchar_bytes": 8000, "estimated_output_bytes": 200,
                     "estimated_peak_rss_kib": 600,
                     "estimated_wall_seconds": 200, "estimate_basis": "synthetic"}],
                "deferred": [{"parent_log": P3, "state": "NOT_STARTED",
                              "reason": "synthetic hold", "decision_reference": "test"}],
                "invariants": batch_tool.INVARIANTS,
                "created_at_utc": "2026-11-01T01:00:00+00:00"}

    def run_plan(self, spec):
        pin = write_json(self.root / ("spec_%d.json" % len(list(self.root.glob("spec_*.json")))), spec)
        out = self.root / ("out_%d.json" % len(list(self.root.glob("out_*.json"))))
        return batch_tool.run("plan", pin["path"], pin["sha256"], str(out))

    def test_full_coverage_plan_passes_without_mutating_ledger(self):
        before = self.ledger.head["sha256"]
        result = self.run_plan(self.plan_spec())
        self.assertEqual(result["status"], "PREPARED_LOCAL_ONLY_NOT_EXECUTABLE")
        self.assertEqual(result["scheduled_parent_count"], 2)
        self.assertEqual(result["deferred_parent_count"], 1)
        self.assertEqual(tool_pin(Path(self.ledger.head["path"]))["sha256"], before)

    def test_duplicate_parent_across_batches_is_refused(self):
        spec = self.plan_spec()
        spec["batches"][1]["parents"] = [P1]
        with self.assertRaisesRegex(batch_tool.Refused, "multiple batches"):
            self.run_plan(spec)

    def test_missing_remaining_parent_is_refused(self):
        spec = self.plan_spec()
        spec["deferred"] = []
        with self.assertRaisesRegex(batch_tool.Refused, "exactly cover"):
            self.run_plan(spec)

    def test_ancestor_fast_forward_and_divergent_fork(self):
        genesis = dict(self.ledger.head)
        self.ledger.transition(P1, "NOT_STARTED", "RUNNING", "a1", suffix="left")
        left = dict(self.ledger.head)
        reconcile = {"schema": "skillformer_ledger_head_reconcile_spec_v1",
                     "contract_id": batch_tool.CONTRACT, "ledger_tool": self.ledger_tool,
                     "left": genesis, "right": left,
                     "created_at_utc": "2026-11-01T01:00:00+00:00"}
        pin = write_json(self.root / "reconcile_ok.json", reconcile)
        out = self.root / "reconcile_ok_out.json"
        result = batch_tool.run("reconcile", pin["path"], pin["sha256"], str(out))
        self.assertEqual(result["relationship"], "RIGHT_DESCENDS_FROM_LEFT")

        fork = LedgerFixture(self.root / "fork")
        fork.transition(P2, "NOT_STARTED", "RUNNING", "b1", suffix="right")
        divergent = dict(reconcile, left=left, right=fork.head)
        pin2 = write_json(self.root / "reconcile_bad.json", divergent)
        with self.assertRaisesRegex(batch_tool.Refused, "divergent forks"):
            batch_tool.run("reconcile", pin2["path"], pin2["sha256"],
                           str(self.root / "must_not_exist.json"))


class FirstD0ImportPreparationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=HERE)
        self.root = Path(self.temp.name)
        self.ledger = LedgerFixture(self.root, [import_tool.FIRST_PARENT])
        self.ledger_tool = tool_pin(TOOLS / "formal_extraction_ledger_v2.py")
        self.receipt_tool = tool_pin(TOOLS / "formal_parent_receipt_v2.py")
        self.spec = self.make_spec()

    def tearDown(self):
        self.temp.cleanup()

    def make_spec(self):
        controls = {"contract": HEX_E, "freeze": HEX_A, "parents": HEX_B,
                    "policy": HEX_D, "request": HEX_C}
        request = {"schema": "skillformer_formal_extraction_request_v5",
                   "contract_id": batch_tool.CONTRACT, "role": "D0",
                   "parent_logs": [import_tool.FIRST_PARENT], "targets": True,
                   "hard_limit_inputs": {"shard_bytes": 100, "map_bytes": 50}}
        request_pin = write_json(self.root / "request.json", request, False)
        controls["request"] = request_pin["sha256"]
        policy = {"schema": "skillformer_formal_data_extraction_control_policy_v1",
                  "formal_data_extraction": {"authorized": True,
                                             "request_sha256": request_pin["sha256"],
                                             "roles": ["D0"]}}
        policy_pin = write_json(self.root / "policy.json", policy, False)
        controls["policy"] = policy_pin["sha256"]
        summary = {"schema": "skillformer_formal_extract_summary_v5", "role": "D0",
                   "parents": 1, "records": 2, "exclusions": 1,
                   "input_sha256": controls, "A_future_read": False, "B_access": False}
        input_files = {name: ("1" * 64) for name in ("record_id", "matrix")}
        target_files = {name: ("2" * 64) for name in ("record_id", "xy")}
        exclusions = {"parent_log": import_tool.FIRST_PARENT,
                      "exclusions": [{"reason": "synthetic"}]}
        exclusions_pin = write_json(self.root / "exclusions.json", exclusions)
        inputs = {"schema": "skillformer_formal_manifest_v5", "kind": "inputs",
                  "role": "D0", "record_count": 2, "control_sha256": controls,
                  "parents": [{"parent_log": import_tool.FIRST_PARENT, "records": 2,
                               "files": input_files,
                               "exclusions": {"path": "exclusions/" + import_tool.FIRST_PARENT + ".json",
                                              "sha256": exclusions_pin["sha256"]}}]}
        targets = {"schema": "skillformer_formal_manifest_v5", "kind": "targets",
                   "role": "D0", "record_count": 2, "control_sha256": controls,
                   "parents": [{"parent_log": import_tool.FIRST_PARENT, "records": 2,
                                "files": target_files}]}
        inputs_pin = write_json(self.root / "inputs_manifest.json", inputs)
        targets_pin = write_json(self.root / "targets_manifest.json", targets)
        summary["inputs_manifest_sha256"] = inputs_pin["sha256"]
        summary["targets_manifest_sha256"] = targets_pin["sha256"]
        summary_pin = write_json(self.root / "summary.json", summary)
        limits = {"shard_bytes": 100, "map_bytes": 50,
                  "read_bytes": 100 + 50 + (2 << 30),
                  "rchar": 4 * 150 + (512 << 20), "output_bytes": 1000}
        supervisor = {"schema": "skillformer_proc_io_supervisor_receipt_v4",
                      "status": "completed", "leader_exit_code": 0, "group_clear": True,
                      "final_measurement_complete": True, "final_measurement_error": False,
                      "errors": [], "monitor_error": None, "early_stop_trigger": None,
                      "final_limit_trigger": None, "retry_performed": False,
                      "partial_output_deleted": False, "shard_bytes": 100, "map_bytes": 50,
                      "limits": {"output_bytes": 1000, "rchar": limits["rchar"],
                                 "read_bytes": limits["read_bytes"]},
                      "final_cumulative": {"rchar": 500, "read_bytes": 200,
                                           "wchar": 10, "write_bytes": 10},
                      "final_output_bytes": 200, "leader_pid": 7,
                      "final_records": [{"pid": 7, "exit_code": 0}]}
        supervisor_pin = write_json(self.root / "supervisor_receipt.json", supervisor, False)
        stat_report = {"schema": "skillformer_parent_shard_stat_report_v3",
                       "contract_id": batch_tool.CONTRACT, "data_opened": False,
                       "map_content_opened": False, "directory_listed": False,
                       "parents_csv": {"path": "/synthetic/parents.csv", "sha256": HEX_B},
                       "parents": [{"parent_log": import_tool.FIRST_PARENT, "role": "D0",
                                    "city": "las_vegas", "archive": "synthetic",
                                    "shard_count": 1, "total_size_bytes": 100,
                                    "db_files": [{"size_bytes": 100}]}],
                       "map_files": [{"location": "us-nv-las-vegas-strip",
                                      "version": "v1", "size_bytes": 50}]}
        map_report = {"schema": "skillformer_server_parent_map_report_v4",
                      "contract_id": batch_tool.CONTRACT, "role": "D0",
                      "city": "las_vegas", "aligned_by_precommitted_rule": True,
                      "parents_csv": {"path": "/synthetic/parents.csv", "sha256": HEX_B},
                      "map": {"location": "us-nv-las-vegas-strip", "version": "v1",
                              "size_bytes": 50}}
        stat_pin = write_json(self.root / "stat_report.json", stat_report, False)
        map_pin = write_json(self.root / "map_report.json", map_report, False)
        review_response_sha = "3" * 64
        review_meta = {"call_number": 86, "verdict": "PASS", "review_positive": True,
                       "review_independence": "cross-family",
                       "response_sha256": review_response_sha,
                       "real_data_read": False, "gpu": False}
        review_pin = write_json(self.root / "review_meta.json", review_meta, False)
        deferred = {}
        for name in sorted(import_tool.DEFERRED_KEYS):
            raw = ("synthetic " + name + "\n").encode("utf-8")
            deferred[name] = write_bytes(self.root / (name + ".txt"), raw)
        return {"schema": "skillformer_first_d0_import_preparation_spec_v1",
                "contract_id": batch_tool.CONTRACT, "role": "D0",
                "parent_log": import_tool.FIRST_PARENT, "attempt_id": import_tool.FIRST_ATTEMPT,
                "ledger_tool": self.ledger_tool, "receipt_tool": self.receipt_tool,
                "authoritative_ledger": self.ledger.head,
                "original_request": request_pin, "original_policy": policy_pin,
                "json_evidence": {"summary": summary_pin, "inputs_manifest": inputs_pin,
                                  "targets_manifest": targets_pin, "exclusions": exclusions_pin,
                                  "supervisor_receipt": supervisor_pin, "stat_report": stat_pin,
                                  "map_report": map_pin, "review_meta": review_pin},
                "deferred_non_json_evidence": deferred,
                "expected": {"records": 2, "exclusions": 1, **limits,
                             "request_sha256": request_pin["sha256"],
                             "policy_sha256": policy_pin["sha256"],
                             "freeze_sha256": HEX_A, "parents_sha256": HEX_B,
                             "contract_sha256": HEX_E,
                             "review_086_response_sha256": review_response_sha},
                "remote_paths": {"attempt_root": str(import_tool.REMOTE_PREFIX / "runs" / "legacy"),
                                 "role_output_dir": str(import_tool.REMOTE_PREFIX / "runs" / "legacy" / "formal_output" / "D0"),
                                 "receipt_work_root": str(import_tool.REMOTE_PREFIX / "runs" / "receipt-new"),
                                 "stat_report": str(import_tool.REMOTE_PREFIX / "evidence" / "stat_report.json"),
                                 "map_report": str(import_tool.REMOTE_PREFIX / "runs" / "map" / "report.json")},
                "created_at_utc": "2026-11-01T01:00:00+00:00"}

    def run_prepare(self, spec, name="spec"):
        pin = write_json(self.root / (name + ".json"), spec)
        out = self.root / (name + "_out.json")
        return import_tool.prepare(pin["path"], pin["sha256"], str(out))

    def test_json_only_preparation_passes_and_does_not_update_ledger(self):
        before = self.ledger.head["sha256"]
        result = self.run_prepare(self.spec)
        self.assertEqual(result["status"], "PREPARED_JSON_ONLY_NOT_AUTHORIZED")
        self.assertFalse(result["numeric_arrays_opened"])
        self.assertFalse(result["formal_parent_receipt_generated"])
        self.assertFalse(result["ledger_mutated"])
        self.assertEqual(tool_pin(Path(self.ledger.head["path"]))["sha256"], before)

    def test_npy_deferred_pin_is_refused_before_file_access(self):
        self.spec["deferred_non_json_evidence"]["stderr"] = {
            "path": str((self.root / "does_not_exist.npy").resolve()), "sha256": "4" * 64}
        with self.assertRaisesRegex(import_tool.Refused, "may not name an array"):
            self.run_prepare(self.spec, "npy_refusal")

    def test_manifest_record_mismatch_is_refused(self):
        target_path = Path(self.spec["json_evidence"]["targets_manifest"]["path"])
        target = json.loads(target_path.read_text(encoding="utf-8"))
        target["record_count"] = 3
        self.spec["json_evidence"]["targets_manifest"] = write_json(
            self.root / "targets_manifest_bad.json", target)
        summary_path = Path(self.spec["json_evidence"]["summary"]["path"])
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        summary["targets_manifest_sha256"] = self.spec["json_evidence"]["targets_manifest"]["sha256"]
        self.spec["json_evidence"]["summary"] = write_json(self.root / "summary_bad.json", summary)
        with self.assertRaisesRegex(import_tool.Refused, "targets manifest identity/counts"):
            self.run_prepare(self.spec, "manifest_refusal")

    def test_already_started_legacy_parent_is_refused(self):
        self.ledger.transition(import_tool.FIRST_PARENT, "NOT_STARTED", "RUNNING",
                               import_tool.FIRST_ATTEMPT, suffix="started")
        self.spec["authoritative_ledger"] = self.ledger.head
        with self.assertRaisesRegex(import_tool.Refused, "clean NOT_STARTED"):
            self.run_prepare(self.spec, "started_refusal")


if __name__ == "__main__":
    unittest.main(verbosity=2)
