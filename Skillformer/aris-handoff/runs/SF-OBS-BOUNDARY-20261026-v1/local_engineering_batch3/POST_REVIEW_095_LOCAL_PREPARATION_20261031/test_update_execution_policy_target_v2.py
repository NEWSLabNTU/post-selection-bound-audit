"""Synthetic-only tests for the full-stat keyed policy gate updater v2."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent
UPDATER = ROOT / "update_execution_policy_target_v2.py"
TARGET = "post_review_091_scaleout_preparation_20261031"
EVIDENCE_ROOT = Path(os.environ["SYNTHETIC_POLICY_TEST_ROOT"]).resolve()
CASES = EVIDENCE_ROOT / "cases"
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


def target_fixture():
    value = {key: False for key in sorted(AUTHORIZATION_SWITCHES)}
    value.update({
        "schema": "synthetic_policy_target_v1",
        "status": "SYNTHETIC_CLOSED",
        "execution_forbidden": True,
        "approved_runner_sha256": "1" * 64,
        "approved_request_document_sha256": "2" * 64,
        "reviewed_request_document_sha256": "2" * 64,
        "full_stat_attempt_limit": 1,
        "full_stat_attempts_started": 1,
        "full_stat_attempt_number": 2,
        "other_mainline_server_action_running_user_confirmed": False,
        "other_mainline_next_action_at_least_20_minutes_user_confirmed": False,
        "history": {"attempt1": "PREFLIGHT_REFUSED"},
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


def write_approval(path):
    value = {
        "schema": "skillformer_full_stat_attempt2_user_approval_v1",
        "user_approval_verbatim": "合成批准文本：只用于本地测试，不授权任何真实动作。",
        "other_mainline_server_action_running_user_confirmed": False,
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
    }
    path.write_bytes((json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


class PolicyGateV2SyntheticTests(unittest.TestCase):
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

    def new_case(self, name, target=None):
        case = CASES / name
        case.mkdir()
        policy = case / "synthetic_policy.json"
        policy.write_bytes(render_policy(target_fixture() if target is None else target))
        approval = case / "approval.json"
        write_approval(approval)
        self.assertNotEqual(policy.resolve(), REAL_POLICY)
        return case, policy, approval

    def invoke(self, *arguments):
        return subprocess.run(
            [sys.executable, str(UPDATER), *map(str, arguments)],
            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            check=False)

    def open_case(self, name):
        case, policy, approval = self.new_case(name)
        before = policy.read_bytes()
        open_audit = case / "open_audit.json"
        result = self.invoke(
            "--mode", "open", "--policy", policy, "--audit", open_audit,
            "--expected-before-sha256", sha256_bytes(before),
            "--approval-json", approval)
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        return case, policy, open_audit, before

    def test_01_open_then_close_complete_flow(self):
        case, policy, open_audit, before = self.open_case("01_open_close")
        opened = json.loads(policy.read_text(encoding="utf-8"))[TARGET]
        self.assertEqual({key for key in AUTHORIZATION_SWITCHES if opened[key]}, OPEN_TRUE)
        self.assertFalse(opened["execution_forbidden"])
        self.assertEqual(opened["full_stat_attempt_limit"], 2)
        self.assertEqual(opened["full_stat_attempts_started"], 2)
        self.assertEqual(opened["full_stat_attempt_number"], 2)
        close_audit = case / "close_audit.json"
        result = self.invoke(
            "--mode", "close", "--policy", policy, "--audit", close_audit,
            "--open-audit", open_audit)
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        closed = json.loads(policy.read_text(encoding="utf-8"))[TARGET]
        self.assertFalse(any(closed[key] for key in AUTHORIZATION_SWITCHES))
        self.assertTrue(closed["execution_forbidden"])
        open_value = json.loads(open_audit.read_text(encoding="utf-8"))
        close_value = json.loads(close_audit.read_text(encoding="utf-8"))
        self.assertEqual(close_value["policy_sha256_before"],
                         open_value["policy_sha256_after"])
        self.assertEqual(json.loads(before.decode())["alpha"],
                         json.loads(policy.read_text(encoding="utf-8"))["alpha"])

    def test_02_fifth_true_switch_is_refused(self):
        target = target_fixture()
        target["gpu_authorized"] = True
        case, policy, approval = self.new_case("02_fifth_switch", target)
        before = policy.read_bytes()
        audit = case / "open_audit.json"
        result = self.invoke(
            "--mode", "open", "--policy", policy, "--audit", audit,
            "--expected-before-sha256", sha256_bytes(before),
            "--approval-json", approval)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"policy is not fully closed", result.stderr)
        self.assertEqual(policy.read_bytes(), before)
        self.assertFalse(audit.exists())

    def test_03_before_sha_mismatch_is_refused(self):
        case, policy, approval = self.new_case("03_before_sha")
        before = policy.read_bytes()
        audit = case / "open_audit.json"
        result = self.invoke(
            "--mode", "open", "--policy", policy, "--audit", audit,
            "--expected-before-sha256", "0" * 64,
            "--approval-json", approval)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"policy before SHA-256 differs", result.stderr)
        self.assertEqual(policy.read_bytes(), before)
        self.assertFalse(audit.exists())

    def test_04_existing_audit_is_refused(self):
        case, policy, approval = self.new_case("04_existing_audit")
        before = policy.read_bytes()
        audit = case / "open_audit.json"
        sentinel = b"do-not-overwrite\n"
        audit.write_bytes(sentinel)
        result = self.invoke(
            "--mode", "open", "--policy", policy, "--audit", audit,
            "--expected-before-sha256", sha256_bytes(before),
            "--approval-json", approval)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"audit output already exists", result.stderr)
        self.assertEqual(policy.read_bytes(), before)
        self.assertEqual(audit.read_bytes(), sentinel)

    def test_05_close_restores_four_switches_and_forbidden(self):
        case, policy, open_audit, _ = self.open_case("05_close_state")
        close_audit = case / "close_audit.json"
        result = self.invoke(
            "--mode", "close", "--policy", policy, "--audit", close_audit,
            "--open-audit", open_audit)
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        value = json.loads(policy.read_text(encoding="utf-8"))[TARGET]
        for key in OPEN_TRUE:
            self.assertIs(value[key], False)
        self.assertFalse(any(value[key] for key in AUTHORIZATION_SWITCHES - OPEN_TRUE))
        self.assertIs(value["execution_forbidden"], True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
