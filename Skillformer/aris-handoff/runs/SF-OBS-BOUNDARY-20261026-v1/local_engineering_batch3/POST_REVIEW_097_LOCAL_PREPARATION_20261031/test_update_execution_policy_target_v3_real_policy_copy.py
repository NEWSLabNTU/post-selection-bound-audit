"""Open/close test against a byte copy of the real policy, never the real policy."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent
UPDATER = ROOT / "update_execution_policy_target_v3.py"
TARGET = "post_review_091_scaleout_preparation_20261031"
EVIDENCE_ROOT = Path(os.environ["REAL_POLICY_COPY_V3_TEST_ROOT"]).resolve()
REAL_POLICY = (ROOT.parents[3] / "config" / "execution_policy.json").resolve()

AUTHORIZATION_SWITCHES = {
    "server_connection_authorized",
    "server_write_authorized",
    "runner_action_execution_authorized",
    "tools_upload_authorized",
    "stat_request_upload_authorized",
    "full_stat_execution_authorized",
    "metadata_identity_read_authorized",
    "real_data_content_read_authorized",
    "map_content_read_authorized",
    "real_data_read_authorized",
    "mini_read_authorized",
    "installation_authorized",
    "gpu_authorized",
    "formal_extraction_authorized",
    "loader_execution_authorized",
    "numeric_array_read_authorized",
    "model_execution_authorized",
    "scientific_analysis_authorized",
    "self_review_authorized",
}

OPEN_TRUE = {
    "runner_action_execution_authorized",
    "server_connection_authorized",
    "full_stat_execution_authorized",
    "metadata_identity_read_authorized",
}


def sha256_bytes(value):
    return hashlib.sha256(value).hexdigest()


class PolicyGateV3RealPolicyCopyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if EVIDENCE_ROOT.exists():
            raise RuntimeError("real-policy-copy evidence directory already exists")
        EVIDENCE_ROOT.mkdir(parents=True)
        cls.real_before = REAL_POLICY.read_bytes()
        cls.real_sha_before = sha256_bytes(cls.real_before)

    @classmethod
    def tearDownClass(cls):
        real_after = REAL_POLICY.read_bytes()
        real_sha_after = sha256_bytes(real_after)
        if real_after != cls.real_before:
            raise AssertionError("real execution policy changed during copy test")
        (EVIDENCE_ROOT / "real_policy_unchanged.json").write_bytes((json.dumps({
            "real_policy_path": str(REAL_POLICY),
            "sha256_before": cls.real_sha_before,
            "sha256_after": real_sha_after,
            "byte_equal": True,
        }, indent=2) + "\n").encode("utf-8"))

    def invoke(self, *arguments):
        return subprocess.run(
            [sys.executable, str(UPDATER), *map(str, arguments)],
            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            check=False)

    def test_01_real_policy_copy_open_close_and_45_other_entries_equal(self):
        policy_copy = EVIDENCE_ROOT / "execution_policy.copy.json"
        policy_copy.write_bytes(self.real_before)
        self.assertNotEqual(policy_copy.resolve(), REAL_POLICY)
        approval = EVIDENCE_ROOT / "approval_n3.json"
        approval.write_bytes((json.dumps({
            "schema": "skillformer_full_stat_numbered_user_approval_v3",
            "full_stat_attempt_number": 3,
            "user_approval_verbatim": "真实policy副本测试批准；不授权任何真实动作。",
            "other_mainline_server_action_running_user_confirmed": False,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
        }, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
        records = EVIDENCE_ROOT / "records"
        records.mkdir()
        (records / "FULL_STAT_EXECUTE_V2_ATTEMPT2").mkdir()

        before = json.loads(self.real_before.decode("utf-8"))
        self.assertEqual(before[TARGET]["full_stat_attempt_limit"], 2)
        self.assertEqual(before[TARGET]["full_stat_attempts_started"], 2)
        self.assertEqual(before[TARGET]["full_stat_attempt_number"], 2)
        self.assertEqual(len(before) - 1, 45)
        attempt2_verbatim = before[TARGET][
            "full_stat_action3_attempt2_user_approval_verbatim"]

        open_audit = EVIDENCE_ROOT / "open_audit.json"
        result = self.invoke(
            "--mode", "open", "--policy", policy_copy, "--audit", open_audit,
            "--expected-before-sha256", sha256_bytes(policy_copy.read_bytes()),
            "--approval-json", approval, "--record-root", records)
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        opened = json.loads(policy_copy.read_text(encoding="utf-8"))
        for key in before:
            if key != TARGET:
                self.assertEqual(before[key], opened[key], key)
        opened_target = opened[TARGET]
        self.assertEqual({key for key in AUTHORIZATION_SWITCHES if opened_target[key]},
                         OPEN_TRUE)
        self.assertFalse(opened_target["execution_forbidden"])
        self.assertEqual(opened_target["full_stat_action3_attempt2_user_approval_verbatim"],
                         attempt2_verbatim)
        self.assertIn("full_stat_action3_attempt3_user_approval_verbatim", opened_target)
        open_value = json.loads(open_audit.read_text(encoding="utf-8"))
        self.assertTrue(open_value["non_target_entries_equal"])
        self.assertEqual(open_value["non_target_entry_count"], 45)

        close_audit = EVIDENCE_ROOT / "close_audit.json"
        result = self.invoke(
            "--mode", "close", "--policy", policy_copy, "--audit", close_audit,
            "--open-audit", open_audit)
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        closed = json.loads(policy_copy.read_text(encoding="utf-8"))
        for key in before:
            if key != TARGET:
                self.assertEqual(before[key], closed[key], key)
        closed_target = closed[TARGET]
        self.assertFalse(any(closed_target[key] for key in AUTHORIZATION_SWITCHES))
        self.assertTrue(closed_target["execution_forbidden"])
        self.assertEqual(closed_target["full_stat_attempt_limit"], 3)
        self.assertEqual(closed_target["full_stat_attempts_started"], 3)
        self.assertEqual(closed_target["full_stat_attempt_number"], 3)
        self.assertEqual(closed_target["status"],
                         "FULL_STAT_ATTEMPT3_GATE_CLOSED_RESULT_PENDING_EVIDENCE_"
                         "INTERPRETATION_ALL_OPERATIONAL_SWITCHES_LOCKED")
        self.assertEqual(closed_target["claude_cross_family_review_status"],
                         "REVIEW_097_PASS_ATTEMPT3_GATE_CLOSED_RESULT_PENDING_"
                         "EVIDENCE_INTERPRETATION")
        self.assertEqual(closed_target["full_stat_v2_preparation"]["status"],
                         "ATTEMPT3_GATE_CLOSED_RESULT_PENDING_EVIDENCE_INTERPRETATION")
        close_value = json.loads(close_audit.read_text(encoding="utf-8"))
        self.assertTrue(close_value["non_target_entries_equal"])
        self.assertEqual(close_value["non_target_entry_count"], 45)
        self.assertEqual(close_value["policy_sha256_before"],
                         open_value["policy_sha256_after"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
