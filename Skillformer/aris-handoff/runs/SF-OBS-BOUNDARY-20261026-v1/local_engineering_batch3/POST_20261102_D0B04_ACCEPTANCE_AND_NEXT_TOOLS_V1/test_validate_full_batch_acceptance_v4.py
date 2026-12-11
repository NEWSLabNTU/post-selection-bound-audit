"""Local tests for the sole v4 ordering change and d0b04 evidence."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
VALIDATOR_PATH = HERE / "validate_full_batch_acceptance_v4.py"
D0B04 = (HERE.parent / "SCALEOUT_BATCHES_20261031" / "d0b04" /
         "LOCAL_ACCEPTANCE_V1" / "D0B04_FULL_BATCH_ACCEPTANCE_SPEC_V1.json")


def load_validator():
    spec = importlib.util.spec_from_file_location("acceptance_v4_under_test", VALIDATOR_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class AcceptanceV4Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load_validator()

    def assert_refused(self, left, right):
        with self.assertRaises(self.module.Refused):
            self.module.require_same_parent_membership(left, right)

    def test_same_members_different_order_is_accepted(self):
        self.module.require_same_parent_membership(
            ["parent-c", "parent-a", "parent-b"],
            ["parent-a", "parent-b", "parent-c"],
        )

    def test_missing_parent_is_refused(self):
        self.assert_refused(["parent-a", "parent-b"], ["parent-a"])

    def test_extra_parent_is_refused(self):
        self.assert_refused(["parent-a"], ["parent-a", "parent-b"])

    def test_duplicate_plan_parent_is_refused(self):
        self.assert_refused(
            ["parent-a", "parent-a", "parent-b"],
            ["parent-a", "parent-b"],
        )

    def test_duplicate_runtime_parent_is_refused(self):
        self.assert_refused(
            ["parent-a", "parent-b"],
            ["parent-a", "parent-a", "parent-b"],
        )

    def test_real_d0b04_evidence_passes_without_modification(self):
        spec_sha = hashlib.sha256(D0B04.read_bytes()).hexdigest()
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "acceptance.json"
            result = self.module.validate(str(D0B04.resolve()), spec_sha,
                                          str(output.resolve()))
            self.assertEqual(
                result["status"],
                "BATCH_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY",
            )
            self.assertEqual(len(result["accepted_parents"]), 12)
            self.assertEqual(
                result["plan_tool_parent_membership"]["comparison"],
                "UNORDERED_EXACT_SET_WITHOUT_DUPLICATES",
            )
            self.assertTrue(output.is_file())


if __name__ == "__main__":
    unittest.main(verbosity=2)
