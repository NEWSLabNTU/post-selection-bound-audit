"""Final local regressions for the review-159 rchar-v4 repair.

The tests use only temporary synthetic controls.  They do not connect to a
server, read DB/map/mini data, open production arrays, or touch real policy.
"""
from __future__ import annotations

import hashlib
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path


TOOLS = Path(__file__).resolve().parent
import sys
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import formal_scaleout_driver_v12 as driver_v12
import scaleout_batch_runner_v2 as runner_v2
import test_formal_scaleout_driver_v11 as driver_fixture


VALIDATOR = (TOOLS.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
             "local_engineering_batch3" /
             "POST_20261101_D0V0_RCHAR_LEDGER_ACCEPTANCE_REVIEW_PACKAGE_V1" /
             "validate_full_batch_acceptance_v3.py")


@unittest.skipUnless(os.name == "nt", "scale-out driver is Windows-only")
class RealDriverPolicyIdentityTests(unittest.TestCase):
    def test_v12_sha_reaches_real_run_batch_past_validate_policy(self):
        self.assertEqual(driver_v12._v11.__file__, driver_v12.__file__)
        self.assertEqual(runner_v2.DRIVER_V12_SHA256,
                         hashlib.sha256(Path(driver_v12.__file__).read_bytes()).hexdigest())
        original_target = driver_fixture.target
        driver_fixture.target = driver_v12
        try:
            with tempfile.TemporaryDirectory() as temp:
                context = driver_fixture.Context(temp, parents=(driver_fixture.P1,))
                clock, calls = driver_fixture.FakeClock(), []
                result = context.run(
                    clock, driver_fixture.success_worker(clock, calls))
        finally:
            driver_fixture.target = original_target
        self.assertEqual(result["status"],
                         "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
        self.assertEqual(calls, [driver_fixture.P1])


class AcceptanceFormulaPinTests(unittest.TestCase):
    @staticmethod
    def load_validator():
        spec = importlib.util.spec_from_file_location(
            "acceptance_v3_review159_under_test", VALIDATOR)
        if spec is None or spec.loader is None:
            raise AssertionError("validator spec missing")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_formula_bytes_are_pinned_before_load(self):
        target = self.load_validator()
        formula = TOOLS / "formal_rchar_formula_v4.py"
        self.assertEqual(hashlib.sha256(formula.read_bytes()).hexdigest(),
                         target.RCHAR_FORMULA_V4_SHA256)
        self.assertEqual(target.rchar_formula.FORMULA_VERSION,
                         "old_baseline_plus_12_MiB_times_pre_run_fixed_max_records_v1")

    def test_changed_formula_bytes_are_rejected(self):
        target = self.load_validator()
        with tempfile.TemporaryDirectory() as temp:
            changed = Path(temp) / "formal_rchar_formula_v4.py"
            changed.write_bytes(b"# deliberately changed formula bytes\n")
            with self.assertRaisesRegex(RuntimeError, "SHA-256 mismatch"):
                target._load_exact("changed_formula_under_test", changed,
                                   target.RCHAR_FORMULA_V4_SHA256)


if __name__ == "__main__":
    unittest.main(verbosity=2)
