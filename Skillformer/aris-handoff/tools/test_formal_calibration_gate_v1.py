"""R05 positive/negative authorization cases and synthetic public entry tests."""
import copy
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import formal_calibration_run_v1 as calibration
from formal_data_boundary_v3 import canonical, digest
from formal_training_boundary_v2 import formal_gate
from test_calibration_fixtures_v1 import CalibrationFixture


class CalibrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.fixture = CalibrationFixture(Path(self.temp.name))

    def scope(self):
        return calibration.calibration_gate(*self.fixture.controls(), self.fixture.output)

    def reject_without_worker(self, fixture):
        with patch.object(calibration, "bounded_call", side_effect=AssertionError("worker started")) as called:
            with self.assertRaises((ValueError, KeyError)):
                calibration.run(*fixture.entries(), fixture.output)
            called.assert_not_called()
        self.assertFalse(fixture.output.exists())

    def test_codec_and_two_native_stages_pass_with_final_U_grid_unfrozen(self):
        self.assertEqual(self.scope()["authorization_key"], "calibration_pilot")
        for stage in ("raw", "output_only"):
            self.fixture.s6(stage)
            self.assertEqual(self.scope()["request"]["calibration_stage"], stage)
            with self.assertRaisesRegex(ValueError, "not approved"):
                formal_gate(*self.fixture.controls(), self.fixture.output)

    def test_engineering_or_formal_permission_cannot_supply_calibration_gate(self):
        for key in ("local_pilot", "formal_training"):
            data, hashes = self.fixture.controls()
            policy = json.loads(data["policy"])
            policy[key] = policy.pop("calibration_pilot")
            data["policy"] = canonical(policy); hashes["policy"] = digest(data["policy"])
            with self.assertRaisesRegex(ValueError, "not approved"):
                calibration.calibration_gate(data, hashes, self.fixture.output)

    def test_missing_or_mismatched_tool_SHA_refuses_before_worker(self):
        for case in ("missing", "changed", "R06", "R03"):
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temporary:
                f = CalibrationFixture(Path(temporary))
                if case == "missing":
                    del f.auth["calibration_tool_sha256"]
                elif case == "changed":
                    f.request["calibration_code_sha256"][calibration.CALIBRATION_FILE] = "0" * 64
                else:
                    del f.auth["training_tool_sha256" if case == "R06" else "tool_sha256"]
                self.reject_without_worker(f)

    def test_K_freeze_checks_values_and_evidence_not_only_status(self):
        original = copy.deepcopy(self.fixture.prereg["unresolved"][calibration.K_ITEM])
        for case in ("status", "K_E", "K_M", "K_N", "n_min", "evidence", "basis", "frozen_by", "digest"):
            with self.subTest(case=case):
                item = copy.deepcopy(original)
                if case in ("K_E", "K_M", "K_N", "n_min"):
                    item["value"][case] = 1
                elif case == "digest":
                    item["evidence"][0]["sha256"] = "invalid"
                else:
                    item[case] = None
                self.fixture.prereg["unresolved"][calibration.K_ITEM] = item
                self.reject_without_worker(self.fixture)

    def test_scope_purpose_expiry_and_unique_output_are_enforced(self):
        for case in ("unapproved", "purpose", "confirmatory", "expiry", "exists"):
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temporary:
                f = CalibrationFixture(Path(temporary))
                if case == "unapproved": f.auth["authorized"] = False
                elif case == "purpose": f.auth["purpose"] = "formal_D0_V0_training"
                elif case == "confirmatory": f.request["not_confirmatory"] = False
                elif case == "expiry": f.auth["expires_at"] = "2000-01-01T00:00:00+00:00"
                else: f.output.mkdir()
                with patch.object(calibration, "bounded_call", side_effect=AssertionError("worker started")) as called:
                    with self.assertRaises(ValueError):
                        calibration.run(*f.entries(), f.output)
                    called.assert_not_called()

    def test_codec_wrong_seed_epoch_or_stage_is_rejected(self):
        for key, value in (("seed", 2), ("epochs", 0), ("epochs", 401), ("kind", "s6")):
            with self.subTest(key=key, value=value), tempfile.TemporaryDirectory() as temporary:
                f = CalibrationFixture(Path(temporary)); f.request["training"][key] = value
                self.reject_without_worker(f)
        self.fixture.request["calibration_stage"] = "joint"
        self.reject_without_worker(self.fixture)

    def test_native_wrong_q_head_seed_rate_codec_or_horizon_is_rejected(self):
        changes = (("q", "ego_map"), ("head", "joint_original"), ("seed", 1002),
                   ("learning_rate", 1e-3), ("codec_id", "codec-2"), ("updates", 19), ("updates", 21))
        for key, value in changes:
            with self.subTest(key=key), tempfile.TemporaryDirectory() as temporary:
                f = CalibrationFixture(Path(temporary)); f.s6("raw"); f.request["training"][key] = value
                self.reject_without_worker(f)
        self.fixture.s6("raw"); self.fixture.request["updates_are_provisional"] = False
        self.reject_without_worker(self.fixture)
        self.fixture.s6("output_only"); del self.fixture.request["codec"]
        self.reject_without_worker(self.fixture)

    def test_A_B_or_unlisted_parents_rejected_before_worker(self):
        for parent in (self.fixture.names["A"], self.fixture.names["B"], "outside"):
            self.fixture.request["data_artifacts"]["D0"]["inputs"]["parent_logs"] = [parent]
            self.reject_without_worker(self.fixture)

    def test_budget_and_control_hash_failure_create_no_artifacts(self):
        self.fixture.request["limits"]["seconds"] = 0
        self.reject_without_worker(self.fixture)
        self.fixture.request["limits"]["seconds"] = 120
        entries, extras = self.fixture.entries()
        extras["preregistration"] = (extras["preregistration"][0], "0" * 64)
        with self.assertRaises(ValueError):
            calibration.run(entries, extras, self.fixture.output)
        self.assertFalse(self.fixture.output.exists())

    def test_supervisor_failure_does_not_issue_completion_or_retry(self):
        with patch.object(calibration, "bounded_call", side_effect=ValueError("synthetic failure")) as called:
            with patch.object(calibration, "accept_candidate", side_effect=AssertionError("accepted failed job")) as accepted:
                with self.assertRaisesRegex(ValueError, "synthetic failure"):
                    calibration.run(*self.fixture.entries(), self.fixture.output)
                called.assert_called_once(); accepted.assert_not_called()

    def test_public_codec_entry_uses_calibration_role_loader_and_parent_receipt(self):
        before = canonical(self.fixture.prereg)
        result = calibration.run(*self.fixture.entries(), self.fixture.output)
        self.assertEqual(result["status"], "COMPLETE")
        report = json.loads((self.fixture.output / "provenance.json").read_bytes())
        self.assertEqual(report["authorization_key"], "calibration_pilot")
        self.assertEqual(report["result"]["training_role"], "D0")
        self.assertEqual(report["result"]["selection_role"], "V0")
        self.assertEqual(before, canonical(self.fixture.prereg))
        receipt = json.loads((self.fixture.output / "completion.json").read_bytes())
        self.assertEqual(receipt["child_exit_code"], 0)


if __name__ == "__main__":
    unittest.main()
