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
SPEC = V0R02I / "LOCAL_RETRY_ACCEPTANCE_V1" / "V0R02I_RETRY_ACCEPTANCE_SPEC_V1.json"
PARENT = "2021.07.23.00.10.00_veh-47"


def load_module():
    path = HERE / "validate_v0_retry_acceptance_v1.py"
    spec = importlib.util.spec_from_file_location("retry_acceptance_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


M = load_module()


def entry(ledger):
    return next(row for row in ledger["entries"] if row["parent_log"] == PARENT)


class RetryAcceptanceTests(unittest.TestCase):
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
            cls.spec["receipt_tool"], "test_retry_receipt", ("load_receipt",))

    def assert_refused(self, before, running, accepted, retry_pin=None):
        with self.assertRaises(M.Refused):
            M.validate_retry_parent_pair(
                self.receipt_tool, self.row,
                self.retry_pin if retry_pin is None else retry_pin,
                before, running, accepted,
            )

    def test_real_evidence_full_validation_passes(self):
        with tempfile.TemporaryDirectory(prefix="sf-retry-accept-test-") as tmp:
            output = Path(tmp) / "result.json"
            result = M.validate(
                str(SPEC), hashlib.sha256(SPEC.read_bytes()).hexdigest(), str(output))
            self.assertEqual(
                result["status"],
                "V0_RETRY_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY")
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

    def test_spec_retry_sha_mismatch_is_rejected(self):
        bad = copy.deepcopy(self.spec)
        bad["retry_approval"]["sha256"] = "0" * 64
        raw = (json.dumps(bad, sort_keys=True, separators=(",", ":"),
                          ensure_ascii=True) + "\n").encode("ascii")
        with tempfile.TemporaryDirectory(prefix="sf-retry-bad-spec-") as tmp:
            spec_path = Path(tmp) / "spec.json"
            out = Path(tmp) / "out.json"
            spec_path.write_bytes(raw)
            with self.assertRaises(M.Refused):
                M.validate(str(spec_path), hashlib.sha256(raw).hexdigest(), str(out))
            self.assertFalse(out.exists())


if __name__ == "__main__":
    unittest.main()
