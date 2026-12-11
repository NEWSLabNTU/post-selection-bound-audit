"""Synthetic-policy tests for the numbered full-stat keyed gate updater v3."""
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
EVIDENCE_ROOT = Path(os.environ["SYNTHETIC_POLICY_V3_TEST_ROOT"]).resolve()
CASES = EVIDENCE_ROOT / "cases"
REAL_POLICY = (ROOT.parents[3] / "config" / "execution_policy.json").resolve()
REVIEW_097_SHA256 = "a8cf410f5f6a5239c1f5095967fe4b9872514731ad1a395dd98b222c21bf1a51"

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


def target_fixture():
    value = {key: False for key in sorted(AUTHORIZATION_SWITCHES)}
    value.update({
        "schema": "synthetic_policy_target_v3",
        "status": "SYNTHETIC_ATTEMPT2_CLOSED",
        "claude_cross_family_review_status": "SYNTHETIC_REVIEW096_PASS",
        "execution_forbidden": True,
        "approved_runner_sha256": "1" * 64,
        "approved_request_document_sha256": "2" * 64,
        "reviewed_request_document_sha256": "2" * 64,
        "review_095_response_sha256": "3" * 64,
        "full_stat_attempt_limit": 2,
        "full_stat_attempts_started": 2,
        "full_stat_attempt_number": 2,
        "full_stat_action3_attempt2_user_approval_verbatim": "保留的第2次批准原文",
        "other_mainline_server_action_running_user_confirmed": False,
        "other_mainline_next_action_at_least_20_minutes_user_confirmed": False,
        "full_stat_v2_preparation": {
            "status": "SYNTHETIC_ATTEMPT2_CLOSED",
            "fixed_field": "must-remain",
        },
        "history": {"attempt1": "PREFLIGHT_REFUSED", "attempt2": "SSH_REFUSED"},
    })
    return value


def render_policy(target):
    nested = json.dumps(target, ensure_ascii=False, indent=2).replace("\n", "\r\n  ")
    return (
        "{\r\n"
        "  \"alpha\": {\"compact\": [1, 2, 3]},\r\n"
        "  \"" + TARGET + "\": " + nested + ",\r\n"
        "  \"omega\": {\"message\": \"非目标字节必须保留\"}\r\n"
        "}\r\n"
    ).encode("utf-8")


def write_approval(path, attempt_number):
    value = {
        "schema": "skillformer_full_stat_numbered_user_approval_v3",
        "full_stat_attempt_number": attempt_number,
        "user_approval_verbatim": "合成批准文本 n=%d；不授权任何真实动作。" % attempt_number,
        "other_mainline_server_action_running_user_confirmed": False,
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
    }
    path.write_bytes((json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


class PolicyGateV3SyntheticTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if CASES.exists():
            raise RuntimeError("synthetic cases directory already exists")
        CASES.mkdir(parents=True)
        cls.real_policy_sha_before = sha256_bytes(REAL_POLICY.read_bytes())

    @classmethod
    def tearDownClass(cls):
        cls.real_policy_sha_after = sha256_bytes(REAL_POLICY.read_bytes())
        if cls.real_policy_sha_after != cls.real_policy_sha_before:
            raise AssertionError("real execution policy changed during synthetic tests")
        (EVIDENCE_ROOT / "real_policy_unchanged.json").write_bytes((json.dumps({
            "real_policy_path": str(REAL_POLICY),
            "sha256_before": cls.real_policy_sha_before,
            "sha256_after": cls.real_policy_sha_after,
            "unchanged": True,
        }, indent=2) + "\n").encode("utf-8"))

    def new_case(self, name, attempt_number=3, target=None,
                 create_previous=True, create_current=False):
        case = CASES / name
        case.mkdir()
        policy = case / "synthetic_policy.json"
        policy.write_bytes(render_policy(target_fixture() if target is None else target))
        approval = case / "approval.json"
        write_approval(approval, attempt_number)
        records = case / "records"
        records.mkdir()
        if create_previous:
            (records / ("FULL_STAT_EXECUTE_V2_ATTEMPT%d" % (attempt_number - 1))).mkdir()
        if create_current:
            (records / ("FULL_STAT_EXECUTE_V2_ATTEMPT%d" % attempt_number)).mkdir()
        self.assertNotEqual(policy.resolve(), REAL_POLICY)
        return case, policy, approval, records

    def invoke(self, *arguments):
        return subprocess.run(
            [sys.executable, str(UPDATER), *map(str, arguments)],
            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            check=False)

    def invoke_open(self, policy, approval, records, audit):
        return self.invoke(
            "--mode", "open", "--policy", policy, "--audit", audit,
            "--expected-before-sha256", sha256_bytes(policy.read_bytes()),
            "--approval-json", approval, "--record-root", records)

    def test_01_n3_open_then_close_complete_flow(self):
        case, policy, approval, records = self.new_case("01_n3_open_close")
        before_bytes = policy.read_bytes()
        before = json.loads(before_bytes.decode("utf-8"))
        open_audit = case / "open_audit.json"
        result = self.invoke_open(policy, approval, records, open_audit)
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        opened_policy = json.loads(policy.read_text(encoding="utf-8"))
        opened = opened_policy[TARGET]
        self.assertEqual({key for key in AUTHORIZATION_SWITCHES if opened[key]}, OPEN_TRUE)
        self.assertFalse(opened["execution_forbidden"])
        self.assertEqual(opened["full_stat_attempt_limit"], 3)
        self.assertEqual(opened["full_stat_attempts_started"], 3)
        self.assertEqual(opened["full_stat_attempt_number"], 3)
        self.assertEqual(opened["full_stat_action3_attempt2_user_approval_verbatim"],
                         "保留的第2次批准原文")
        self.assertIn("full_stat_action3_attempt3_user_approval_verbatim", opened)
        self.assertEqual(opened["review_097_response_sha256"], REVIEW_097_SHA256)
        self.assertEqual(opened["status"],
                         "FULL_STAT_ATTEMPT3_AUTHORIZED_GATE_OPEN_PENDING_SINGLE_EXECUTION")
        self.assertEqual(opened["claude_cross_family_review_status"],
                         "REVIEW_097_PASS_ATTEMPT3_GATE_OPEN")
        self.assertEqual(opened["full_stat_v2_preparation"]["status"],
                         "ATTEMPT3_AUTHORIZED_GATE_OPEN_PENDING_SINGLE_EXECUTION")
        self.assertEqual(opened["full_stat_v2_preparation"]["fixed_field"], "must-remain")
        self.assertEqual(before["alpha"], opened_policy["alpha"])
        self.assertEqual(before["omega"], opened_policy["omega"])

        close_audit = case / "close_audit.json"
        result = self.invoke(
            "--mode", "close", "--policy", policy, "--audit", close_audit,
            "--open-audit", open_audit)
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        closed_policy = json.loads(policy.read_text(encoding="utf-8"))
        closed = closed_policy[TARGET]
        self.assertFalse(any(closed[key] for key in AUTHORIZATION_SWITCHES))
        self.assertTrue(closed["execution_forbidden"])
        self.assertEqual(closed["status"],
                         "FULL_STAT_ATTEMPT3_GATE_CLOSED_RESULT_PENDING_EVIDENCE_"
                         "INTERPRETATION_ALL_OPERATIONAL_SWITCHES_LOCKED")
        self.assertEqual(closed["claude_cross_family_review_status"],
                         "REVIEW_097_PASS_ATTEMPT3_GATE_CLOSED_RESULT_PENDING_"
                         "EVIDENCE_INTERPRETATION")
        self.assertEqual(closed["full_stat_v2_preparation"]["status"],
                         "ATTEMPT3_GATE_CLOSED_RESULT_PENDING_EVIDENCE_INTERPRETATION")
        self.assertEqual(closed["full_stat_action3_attempt2_user_approval_verbatim"],
                         "保留的第2次批准原文")
        open_value = json.loads(open_audit.read_text(encoding="utf-8"))
        close_value = json.loads(close_audit.read_text(encoding="utf-8"))
        self.assertEqual(close_value["policy_sha256_before"],
                         open_value["policy_sha256_after"])

    def test_02_attempt_number_skip_is_refused(self):
        case, policy, approval, records = self.new_case("02_skip", attempt_number=4)
        before = policy.read_bytes()
        audit = case / "open_audit.json"
        result = self.invoke_open(policy, approval, records, audit)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"full_stat_attempt_limit is not n-1", result.stderr)
        self.assertEqual(policy.read_bytes(), before)
        self.assertFalse(audit.exists())

    def test_03_attempt_number_rollback_is_refused(self):
        case, policy, approval, records = self.new_case("03_rollback", attempt_number=2)
        before = policy.read_bytes()
        audit = case / "open_audit.json"
        result = self.invoke_open(policy, approval, records, audit)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"full_stat_attempt_limit is not n-1", result.stderr)
        self.assertEqual(policy.read_bytes(), before)
        self.assertFalse(audit.exists())

    def test_04_current_attempt_directory_exists_is_refused(self):
        case, policy, approval, records = self.new_case(
            "04_current_exists", create_current=True)
        before = policy.read_bytes()
        audit = case / "open_audit.json"
        result = self.invoke_open(policy, approval, records, audit)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"current full-stat attempt directory already exists", result.stderr)
        self.assertEqual(policy.read_bytes(), before)
        self.assertFalse(audit.exists())

    def test_05_previous_attempt_directory_missing_is_refused(self):
        case, policy, approval, records = self.new_case(
            "05_previous_missing", create_previous=False)
        before = policy.read_bytes()
        audit = case / "open_audit.json"
        result = self.invoke_open(policy, approval, records, audit)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"previous full-stat attempt directory is absent", result.stderr)
        self.assertEqual(policy.read_bytes(), before)
        self.assertFalse(audit.exists())

    def test_06_fifth_true_switch_is_refused(self):
        target = target_fixture()
        target["gpu_authorized"] = True
        case, policy, approval, records = self.new_case("06_fifth_switch", target=target)
        before = policy.read_bytes()
        audit = case / "open_audit.json"
        result = self.invoke_open(policy, approval, records, audit)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"policy is not fully closed", result.stderr)
        self.assertEqual(policy.read_bytes(), before)
        self.assertFalse(audit.exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
