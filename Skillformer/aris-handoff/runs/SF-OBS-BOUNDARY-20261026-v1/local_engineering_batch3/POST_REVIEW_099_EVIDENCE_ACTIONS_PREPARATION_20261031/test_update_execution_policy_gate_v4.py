from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
TOOL_PATH = HERE / "update_execution_policy_gate_v4.py"
SPEC = importlib.util.spec_from_file_location("gate_v4_under_test", TOOL_PATH)
gate = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(gate)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry():
    actions = {}
    for index, action in enumerate(gate.ACTION_ORDER, 1):
        actions[action] = {
            "status": "NOT_STARTED", "attempt_limit": 0,
            "attempts_started": 0, "attempt_number": 0,
            "active_approval": None, "attempt_history": [], "not_run_history": [],
            "result_status": "NOT_STARTED",
            "request_document_path": action + ".md",
            "request_document_sha256": ("%x" % index) * 64,
        }
    cities = {
        city: {"status": "NOT_STARTED", "parent_log": "parent-" + city,
               "map_attempt_number": None, "report_sha256": None,
               "report_remote_path": None}
        for city in gate.CITY_ORDER
    }
    value = {
        "schema": "skillformer_post_review_099_scaleout_evidence_actions_v1",
        "status": "LOCAL_PREPARATION_ONLY_ALL_OPERATIONAL_SWITCHES_LOCKED",
        "review_099_response_sha256": gate.REVIEW_099_SHA256,
        "cross_family_review_status": "PENDING_REVIEW",
        "approved_runner_sha256": "a" * 64,
        "active_action": None, "active_city": None,
        "actions": actions, "map_recheck_cities": cities,
        "execution_forbidden": True,
    }
    value.update({key: False for key in gate.AUTHORIZATION_SWITCHES})
    return value


def approval(action="stat-report-upload", attempt=1, city=None, doc_sha="1" * 64):
    return {
        "schema": "skillformer_scaleout_evidence_user_approval_v4",
        "action": action, "attempt_number": attempt, "city": city,
        "user_approval_verbatim": "synthetic approval; no server action",
        "other_mainline_server_action_running_user_confirmed": False,
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
        "request_document_sha256": doc_sha, "runner_sha256": "a" * 64,
        "review_response_sha256": "b" * 64, "review_status": "PASS",
    }


class GateV4Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=HERE)
        self.root = Path(self.temp.name)
        self.record = self.root / "records"
        self.record.mkdir()

    def tearDown(self):
        self.temp.cleanup()

    def write_policy(self, value=None):
        path = self.root / "policy.json"
        policy = {"before": {"fixed": True}, gate.POLICY_ENTRY: value or entry(),
                  "after": {"fixed": [1, 2, 3]}}
        path.write_text(json.dumps(policy, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return path, policy

    def write_approval(self, value, name="approval.json"):
        path = self.root / name
        path.write_text(json.dumps(value, sort_keys=True) + "\n", encoding="utf-8")
        return path

    def open(self, policy, approval_path, name="open.json"):
        audit = self.root / name
        return gate.replace_entry(policy, audit, digest(policy), "open",
                                  approval_path=approval_path, record_root=self.record)

    def close(self, policy, open_audit, started, name="close.json"):
        audit = self.root / name
        return gate.replace_entry(policy, audit, digest(policy), "close",
                                  open_audit_path=open_audit,
                                  execution_started=started)

    def test_executed_open_close(self):
        policy, before = self.write_policy()
        app = approval(doc_sha="1" * 64)
        app_path = self.write_approval(app)
        self.open(policy, app_path)
        current = self.record / "SCALEOUT_EVIDENCE_STAT_REPORT_UPLOAD_ATTEMPT1"
        current.mkdir()
        self.close(policy, self.root / "open.json", True)
        after = json.loads(policy.read_text(encoding="utf-8"))
        self.assertEqual(before["before"], after["before"])
        self.assertEqual(before["after"], after["after"])
        target = after[gate.POLICY_ENTRY]
        self.assertTrue(target["execution_forbidden"])
        self.assertFalse(any(target[key] for key in gate.AUTHORIZATION_SWITCHES))
        self.assertEqual(target["actions"]["stat-report-upload"]["attempts_started"], 1)

    def test_not_run_close_allows_same_number_reopen(self):
        policy, _ = self.write_policy()
        app = self.write_approval(approval(doc_sha="1" * 64), "approval1.json")
        self.open(policy, app, "open1.json")
        result = self.close(policy, self.root / "open1.json", False, "close1.json")
        self.assertTrue(result["not_run_reopen_allowed"])
        state = json.loads(policy.read_text(encoding="utf-8"))[gate.POLICY_ENTRY]["actions"]["stat-report-upload"]
        self.assertEqual((state["attempt_limit"], state["attempts_started"], state["attempt_number"]),
                         (0, 0, 0))
        self.assertEqual(state["not_run_history"][0]["result_status"], "NOT_RUN")
        app2 = self.write_approval(approval(doc_sha="1" * 64), "approval2.json")
        self.open(policy, app2, "open2.json")

    def test_number_skip_refused(self):
        policy, _ = self.write_policy()
        app = self.write_approval(approval(attempt=2, doc_sha="1" * 64))
        with self.assertRaises(gate.Refused):
            self.open(policy, app)

    def test_city_order_refused(self):
        value = entry()
        value["actions"]["stat-report-upload"]["result_status"] = "PASS"
        policy, _ = self.write_policy(value)
        app = self.write_approval(approval("map-recheck", 1, "boston", "2" * 64))
        with self.assertRaises(gate.Refused):
            self.open(policy, app)

    def test_request_sha_mismatch_refused(self):
        policy, _ = self.write_policy()
        app = self.write_approval(approval(doc_sha="f" * 64))
        with self.assertRaises(gate.Refused):
            self.open(policy, app)

    def test_fifth_switch_refused(self):
        value = entry()
        value["unexpected_authorized"] = False
        policy, _ = self.write_policy(value)
        app = self.write_approval(approval(doc_sha="1" * 64))
        with self.assertRaises(gate.Refused):
            self.open(policy, app)

    def test_approval_cannot_supply_switches(self):
        policy, _ = self.write_policy()
        value = approval(doc_sha="1" * 64)
        value["switches"] = ["server_connection_authorized"]
        app = self.write_approval(value)
        with self.assertRaises(gate.Refused):
            self.open(policy, app)

    def test_cli_open_then_not_run_close(self):
        policy, _ = self.write_policy()
        app = self.write_approval(approval(doc_sha="1" * 64), "cli-approval.json")
        open_audit = self.root / "cli-open.json"
        self.assertEqual(gate.run([
            "--mode", "open", "--policy", str(policy), "--audit", str(open_audit),
            "--expected-before-sha256", digest(policy), "--approval-json", str(app),
            "--record-root", str(self.record),
        ]), 0)
        close_audit = self.root / "cli-close.json"
        self.assertEqual(gate.run([
            "--mode", "close", "--policy", str(policy), "--audit", str(close_audit),
            "--open-audit", str(open_audit), "--execution-started", "no",
        ]), 0)
        target = json.loads(policy.read_text(encoding="utf-8"))[gate.POLICY_ENTRY]
        self.assertTrue(target["execution_forbidden"])
        self.assertEqual(target["actions"]["stat-report-upload"]["attempts_started"], 0)

    def test_real_policy_copy_other_entries_equal(self):
        real = HERE.parents[3] / "config" / "execution_policy.json"
        policy = self.root / "real-policy-copy.json"
        root = json.loads(real.read_text(encoding="utf-8"))
        original = {key: copy.deepcopy(value) for key, value in root.items()
                    if key != gate.POLICY_ENTRY}
        root[gate.POLICY_ENTRY] = entry()
        policy.write_text(json.dumps(root, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        before_non_target = {key: copy.deepcopy(value) for key, value in root.items()
                             if key != gate.POLICY_ENTRY}
        app = self.write_approval(approval(doc_sha="1" * 64), "real-approval.json")
        self.open(policy, app, "real-open.json")
        self.close(policy, self.root / "real-open.json", False, "real-close.json")
        after = json.loads(policy.read_text(encoding="utf-8"))
        self.assertEqual(before_non_target,
                         {key: value for key, value in after.items() if key != gate.POLICY_ENTRY})
        self.assertEqual(original, {key: value for key, value in after.items()
                                    if key != gate.POLICY_ENTRY})


if __name__ == "__main__":
    unittest.main(verbosity=2)
