from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[4]
RUNS = ROOT / "runs" / "SF-OBS-BOUNDARY-20261026-v1" / "local_engineering_batch3"
V0R02I = RUNS / "SCALEOUT_BATCHES_20261031" / "v0r02i"
SPEC = (V0R02I / "LOCAL_RETRY_ACCEPTANCE_V1" /
        "V0R02I_RETRY_ACCEPTANCE_SPEC_V1.json")
PRECHECK_ROOT = RUNS / "POST_20261105_V0R02I_TIMING_FIX_V1"
PARENT = "2021.07.23.00.10.00_veh-47"


def load_module():
    path = HERE / "validate_v0_retry_acceptance_v2.py"
    spec = importlib.util.spec_from_file_location(
        "retry_acceptance_v2_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


M = load_module()


def entry(ledger):
    return next(row for row in ledger["entries"] if row["parent_log"] == PARENT)


class RetryAcceptanceV2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        ledger_root = RUNS / "SCALEOUT_BATCHES_20261031" / "ledgers" / "V0"
        cls.before = json.loads((ledger_root / "ledger_revision_000268.json").read_bytes())
        cls.running = json.loads((ledger_root / "ledger_revision_000269.json").read_bytes())
        cls.accepted = json.loads((ledger_root / "ledger_revision_000270.json").read_bytes())
        cls.spec = json.loads(SPEC.read_bytes())
        cls.row = cls.spec["receipt"]
        cls.retry_pin = cls.spec["retry_approval"]
        cls.receipt_tool = M.full.base.v1.load_tool(
            cls.spec["receipt_tool"], "test_retry_receipt_v2", ("load_receipt",))
        cls.validation_spec = json.loads(
            (PRECHECK_ROOT / "v0r02i_validation_spec.json").read_bytes())
        cls.precheck_result = json.loads(
            (PRECHECK_ROOT / "v0r02i_validation_result.json").read_bytes())
        cls.runtime_plan = json.loads(Path(cls.spec["runtime_plan"]["path"]).read_bytes())
        cls.batch_summary = json.loads(Path(cls.spec["batch_summary"]["path"]).read_bytes())
        cls.pre_ledger = json.loads(Path(cls.spec["pre_ledger"]["path"]).read_bytes())
        cls.job = cls.runtime_plan["jobs"][0]
        cls.cutoff = M.v2.compute_cutoff(cls.runtime_plan)
        cls.limits = json.loads(Path(cls.row["limits"]["path"]).read_bytes())
        cls.worker_request_path = (
            Path(cls.validation_spec["bundle_root"]) / PARENT / "worker_request.json")
        cls.worker_request = json.loads(cls.worker_request_path.read_bytes())

    def assert_refused(self, before, running, accepted, retry_pin=None):
        with self.assertRaises(M.Refused):
            M.validate_retry_parent_pair(
                self.receipt_tool, self.row,
                self.retry_pin if retry_pin is None else retry_pin,
                before, running, accepted,
            )

    def assert_precheck_refused(self, result):
        with self.assertRaises(M.Refused):
            M.validate_retry_bundle_precheck_values(
                self.spec, self.validation_spec, result,
                self.runtime_plan, self.batch_summary, self.row,
                self.cutoff, self.pre_ledger, self.job)

    def test_real_evidence_full_validation_passes(self):
        with tempfile.TemporaryDirectory(prefix="sf-retry-accept-v2-") as tmp:
            output = Path(tmp) / "result.json"
            result = M.validate(
                str(SPEC), hashlib.sha256(SPEC.read_bytes()).hexdigest(), str(output))
            self.assertEqual(
                result["schema"],
                "skillformer_v0_retry_acceptance_validation_v2")
            self.assertEqual(
                result["status"],
                "V0_RETRY_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY")
            self.assertTrue(result["pre_run_result_bound_to_runtime"])
            self.assertEqual(result["pre_retry_state"], "FAILED_PRESERVED")
            self.assertEqual(result["post_retry_state"], "ENGINEERING_ACCEPTED")
            self.assertTrue(result["old_failure_history_preserved"])
            self.assertEqual(result["receipt_records"] + result["receipt_exclusions"],
                             result["extractor_grid_count"])
            self.assertEqual(result["extractor_grid_count"], 1149)
            self.assertEqual(result["frozen_grid_points_disclosure"], 1148)

    def test_pre_state_not_failed_preserved_is_rejected(self):
        before = copy.deepcopy(self.before)
        entry(before)["state"] = "NOT_STARTED"
        self.assert_refused(before, self.running, self.accepted)

    def test_running_transition_must_preserve_old_history(self):
        running = copy.deepcopy(self.running)
        entry(running)["attempt_history"] = []
        self.assert_refused(self.before, running, self.accepted)

    def test_retry_approval_mismatch_is_rejected(self):
        retry_pin = dict(self.retry_pin)
        retry_pin["sha256"] = "0" * 64
        self.assert_refused(self.before, self.running, self.accepted, retry_pin)

    def test_non_parent_ledger_change_is_rejected(self):
        running = copy.deepcopy(self.running)
        other = next(row for row in running["entries"] if row["parent_log"] != PARENT)
        other["state"] = "FAILED_PRESERVED"
        self.assert_refused(self.before, running, self.accepted)

    def test_precheck_plan_mismatch_is_rejected(self):
        result = copy.deepcopy(self.precheck_result)
        result["plan_sha256"] = "0" * 64
        self.assert_precheck_refused(result)

    def test_precheck_parent_mismatch_is_rejected(self):
        result = copy.deepcopy(self.precheck_result)
        result["retry_parent"] = "2021.01.01.00.00.00_veh-00"
        result["parent_order"] = [result["retry_parent"]]
        result["worker_checks"][0]["parent_log"] = result["retry_parent"]
        self.assert_precheck_refused(result)

    def test_precheck_ledger_revision_mismatch_is_rejected(self):
        result = copy.deepcopy(self.precheck_result)
        result["latest_ledger_revision"] += 1
        self.assert_precheck_refused(result)

    def test_precheck_cutoff_mismatch_is_rejected(self):
        result = copy.deepcopy(self.precheck_result)
        result["start_cutoff_utc"] = "2026-11-05T12:00:01+00:00"
        self.assert_precheck_refused(result)

    def test_precheck_worker_sha_mismatch_is_rejected(self):
        result = copy.deepcopy(self.precheck_result)
        result["worker_sha256"] = "0" * 64
        self.assert_precheck_refused(result)

    def test_precheck_worker_request_sha_mismatch_is_rejected(self):
        result = copy.deepcopy(self.precheck_result)
        result["worker_checks"][0]["request_sha256"] = "0" * 64
        self.assert_precheck_refused(result)

    def test_worker_request_real_pin_and_cuda_pass(self):
        request = M.validate_worker_request_binding(
            self.validation_spec, self.job, self.row, self.limits)
        self.assertEqual(
            [value for value in request["extraction_argv"]
             if value.startswith("CUDA_VISIBLE_DEVICES=")],
            ["CUDA_VISIBLE_DEVICES="])

    def test_tampered_worker_request_with_old_pin_is_rejected(self):
        request = copy.deepcopy(self.worker_request)
        request["created_at_utc"] = "2099-01-01T00:00:00+00:00"
        raw = M.v1.canonical(request)
        with tempfile.TemporaryDirectory(prefix="sf-worker-request-pin-") as tmp:
            root = Path(tmp)
            target = root / PARENT / "worker_request.json"
            target.parent.mkdir()
            target.write_bytes(raw)
            validation_spec = copy.deepcopy(self.validation_spec)
            validation_spec["bundle_root"] = str(root)
            with self.assertRaises(M.Refused):
                M.validate_worker_request_binding(
                    validation_spec, self.job, self.row, self.limits)

    def test_pinned_worker_request_with_nonempty_cuda_is_rejected(self):
        request = copy.deepcopy(self.worker_request)
        index = request["extraction_argv"].index("CUDA_VISIBLE_DEVICES=")
        request["extraction_argv"][index] = "CUDA_VISIBLE_DEVICES=0"
        raw = M.v1.canonical(request)
        with tempfile.TemporaryDirectory(prefix="sf-worker-request-cuda-") as tmp:
            root = Path(tmp)
            target = root / PARENT / "worker_request.json"
            target.parent.mkdir()
            target.write_bytes(raw)
            validation_spec = copy.deepcopy(self.validation_spec)
            validation_spec["bundle_root"] = str(root)
            job = copy.deepcopy(self.job)
            job["worker_request"]["sha256"] = hashlib.sha256(raw).hexdigest()
            with self.assertRaises(M.Refused):
                M.validate_worker_request_binding(
                    validation_spec, job, self.row, self.limits)

    def test_spec_retry_sha_mismatch_is_rejected_without_output(self):
        bad = copy.deepcopy(self.spec)
        bad["retry_approval"]["sha256"] = "0" * 64
        raw = M.v1.canonical(bad)
        with tempfile.TemporaryDirectory(prefix="sf-retry-bad-spec-v2-") as tmp:
            spec_path = Path(tmp) / "spec.json"
            out = Path(tmp) / "out.json"
            spec_path.write_bytes(raw)
            with self.assertRaises(M.Refused):
                M.validate(str(spec_path), hashlib.sha256(raw).hexdigest(), str(out))
            self.assertFalse(out.exists())


if __name__ == "__main__":
    unittest.main()
