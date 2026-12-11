from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
TOOL_PATH = HERE / "update_execution_policy_gate_v5.py"
SPEC = importlib.util.spec_from_file_location("gate_v5_under_test", TOOL_PATH)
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
            "result_history": [], "result_status": "NOT_STARTED",
            "request_document_path": action + ".md",
            "request_document_sha256": ("%x" % index) * 64,
            "review_response_sha256": None,
        }
    cities = {
        city: {"status": "NOT_STARTED", "parent_log": "parent-" + city,
               "map_attempt_number": None, "report_sha256": None,
               "receipt_sha256": None, "report_remote_path": None,
               "retry_approval_history": []}
        for city in gate.CITY_ORDER
    }
    value = {
        "schema": gate.ENTRY_SCHEMA,
        "status": "LOCAL_PREPARATION_ONLY_ALL_OPERATIONAL_SWITCHES_LOCKED",
        "review_099_response_sha256": gate.REVIEW_099_SHA256,
        "review_100_response_sha256": gate.REVIEW_100_SHA256,
        "cross_family_review_status": "PENDING_REVIEW",
        "approved_runner_sha256": "a" * 64,
        "approved_gate_sha256": digest(TOOL_PATH),
        "minimum_quiet_window_minutes": dict(gate.QUIET_WINDOW_MINUTES),
        "active_action": None, "active_city": None,
        "actions": actions, "map_recheck_cities": cities,
        "execution_forbidden": True,
    }
    value.update({key: False for key in gate.AUTHORIZATION_SWITCHES})
    return value


def approval(action="stat-report-upload", attempt=1, city=None, minutes=None):
    index = gate.ACTION_ORDER.index(action) + 1
    return {
        "schema": gate.APPROVAL_SCHEMA,
        "action": action, "attempt_number": attempt, "city": city,
        "user_approval_verbatim": "synthetic approval; no server action",
        "other_mainline_server_action_running_user_confirmed": False,
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": (
            gate.QUIET_WINDOW_MINUTES[action] if minutes is None else minutes),
        "request_document_sha256": ("%x" % index) * 64,
        "runner_sha256": "a" * 64,
        "review_response_sha256": "b" * 64, "review_status": "PASS",
    }


class GateV5Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=HERE)
        self.root = Path(self.temp.name)
        self.record = self.root / "records"
        self.record.mkdir()
        self.acceptance = self.root / "acceptance.md"
        self.acceptance.write_text("synthetic engineering acceptance\n", encoding="utf-8")
        self.review = self.root / "review.md"
        self.review.write_text("synthetic cross-family response\n", encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def write_policy(self, value=None, real_copy=False):
        path = self.root / "policy.json"
        if real_copy:
            real = HERE.parents[3] / "config" / "execution_policy.json"
            policy = json.loads(real.read_text(encoding="utf-8"))
            policy[gate.POLICY_ENTRY] = value or entry()
        else:
            policy = {"before": {"fixed": True}, gate.POLICY_ENTRY: value or entry(),
                      "after": {"fixed": [1, 2, 3]}}
        path.write_text(json.dumps(policy, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return path, copy.deepcopy(policy)

    def write_json(self, name, value):
        path = self.root / name
        path.write_text(json.dumps(value, sort_keys=True) + "\n", encoding="utf-8")
        return path

    def open(self, policy, approval_value, name="open.json"):
        approval_path = self.write_json("approval-" + name, approval_value)
        audit = self.root / name
        gate.write_target_entry(policy, audit, digest(policy), "open",
                                approval_path=approval_path, record_root=self.record)
        return audit

    def close(self, policy, open_audit, started, name="close.json"):
        audit = self.root / name
        gate.write_target_entry(policy, audit, digest(policy), "close",
                                open_audit_path=open_audit, execution_started=started)
        return audit

    def make_record(self, action, attempt, status, result=None):
        path = gate.record_directory(self.record, action, attempt)
        path.mkdir()
        summary = {"schema": gate.SUMMARY_SCHEMA, "action": action,
                   "status": status, "result": result}
        summary_path = path / "SUMMARY.json"
        summary_path.write_text(json.dumps(summary, sort_keys=True) + "\n", encoding="utf-8")
        return path, summary_path

    def record_result(self, policy, action, attempt, result, status, summary_path,
                      name="result.json"):
        audit = self.root / name
        return gate.write_target_entry(
            policy, audit, digest(policy), "record-result", record_root=self.record,
            action=action, attempt=attempt, result_status=result,
            summary_status=status, summary_sha256=digest(summary_path),
            acceptance_report=self.acceptance, review_response=self.review,
            review_response_sha256=digest(self.review))

    def set_stat_pass(self, value):
        value["actions"]["stat-report-upload"]["result_status"] = "PASS"
        value["actions"]["stat-report-upload"]["status"] = "RESULT_PASS_RECORDED"

    @staticmethod
    def map_result(city, attempt):
        return {
            "schema": "skillformer_map_recheck_transport_summary_v2",
            "city": city, "aligned_by_precommitted_rule": True,
            "supervisor_status": "completed", "retry_performed": False,
            "final_output_bytes": 0,
            "report_remote_path": "%s/runs/map_recheck_v4_%s_attempt%d/report.json" % (
                gate.SERVER_WORK, city, attempt),
            "report_sha256": "c" * 64, "receipt_sha256": "d" * 64,
        }

    def test_real_policy_copy_stat_pass_then_map_can_open(self):
        policy, before = self.write_policy(real_copy=True)
        open_audit = self.open(policy, approval(), "stat-open.json")
        _, summary = self.make_record(
            "stat-report-upload", 1, gate.SUCCESS_SUMMARY_STATUS["stat-report-upload"],
            {"remote_sha256": "e" * 64})
        self.close(policy, open_audit, True, "stat-close.json")
        self.record_result(policy, "stat-report-upload", 1, "PASS",
                           gate.SUCCESS_SUMMARY_STATUS["stat-report-upload"], summary,
                           "stat-result.json")
        map_open = self.open(policy, approval("map-recheck", 1, "singapore", 35),
                             "map-open.json")
        self.assertTrue(map_open.is_file())
        after = json.loads(policy.read_text(encoding="utf-8"))
        for key, value in before.items():
            if key != gate.POLICY_ENTRY:
                self.assertEqual(value, after[key])

    def test_city_pass_allows_next_city(self):
        value = entry()
        self.set_stat_pass(value)
        policy, _ = self.write_policy(value)
        open_audit = self.open(policy, approval("map-recheck", 1, "singapore", 35),
                               "sg-open.json")
        _, summary = self.make_record(
            "map-recheck", 1, gate.SUCCESS_SUMMARY_STATUS["map-recheck"],
            self.map_result("singapore", 1))
        self.close(policy, open_audit, True, "sg-close.json")
        self.record_result(policy, "map-recheck", 1, "PASS",
                           gate.SUCCESS_SUMMARY_STATUS["map-recheck"], summary,
                           "sg-result.json")
        self.open(policy, approval("map-recheck", 2, "boston", 35), "boston-open.json")

    def test_failed_city_requires_explicit_retry_approval(self):
        value = entry()
        self.set_stat_pass(value)
        policy, _ = self.write_policy(value)
        open_audit = self.open(policy, approval("map-recheck", 1, "singapore", 35),
                               "sg-open.json")
        _, summary = self.make_record("map-recheck", 1, "MAP_EXECUTION_FAILED", None)
        self.close(policy, open_audit, True, "sg-close.json")
        self.record_result(policy, "map-recheck", 1, "FAILED",
                           "MAP_EXECUTION_FAILED", summary, "sg-failed.json")
        with self.assertRaises(gate.Refused):
            self.open(policy, approval("map-recheck", 2, "singapore", 35), "retry-blocked.json")
        retry = self.write_json("retry-approval.json", {
            "schema": gate.RETRY_APPROVAL_SCHEMA, "action": "map-recheck",
            "city": "singapore", "user_approval_verbatim": "approve one synthetic retry",
        })
        gate.write_target_entry(policy, self.root / "retry-audit.json", digest(policy),
                                "approve-retry", retry_approval_path=retry)
        self.open(policy, approval("map-recheck", 2, "singapore", 35), "retry-open.json")

    def test_map_window_34_refused_and_35_passes(self):
        value = entry()
        self.set_stat_pass(value)
        policy, _ = self.write_policy(value)
        with self.assertRaises(gate.Refused):
            self.open(policy, approval("map-recheck", 1, "singapore", 34), "bad-window.json")
        self.open(policy, approval("map-recheck", 1, "singapore", 35), "good-window.json")

    def test_unrecorded_consumed_attempt_blocks_next(self):
        value = entry()
        self.set_stat_pass(value)
        policy, _ = self.write_policy(value)
        open_audit = self.open(policy, approval("map-recheck", 1, "singapore", 35),
                               "pending-open.json")
        self.make_record("map-recheck", 1, "MAP_EXECUTION_FAILED", None)
        self.close(policy, open_audit, True, "pending-close.json")
        with self.assertRaisesRegex(gate.Refused, "not recorded"):
            self.open(policy, approval("map-recheck", 2, "singapore", 35),
                      "pending-next.json")

    def test_close_started_yes_requires_record_directory(self):
        policy, _ = self.write_policy()
        open_audit = self.open(policy, approval(), "stat-open.json")
        with self.assertRaisesRegex(gate.Refused, "requires the action record"):
            self.close(policy, open_audit, True, "stat-close.json")

    def test_stat_pass_cannot_reopen(self):
        value = entry()
        self.set_stat_pass(value)
        value["actions"]["stat-report-upload"].update(
            {"attempt_limit": 1, "attempts_started": 1, "attempt_number": 1})
        policy, _ = self.write_policy(value)
        previous = gate.record_directory(self.record, "stat-report-upload", 1)
        previous.mkdir()
        with self.assertRaisesRegex(gate.Refused, "already PASS"):
            self.open(policy, approval("stat-report-upload", 2), "stat-reopen.json")

    def test_summary_sha_mismatch_refused(self):
        policy, _ = self.write_policy()
        open_audit = self.open(policy, approval(), "stat-open.json")
        _, summary = self.make_record("stat-report-upload", 1,
                                      gate.SUCCESS_SUMMARY_STATUS["stat-report-upload"], {})
        self.close(policy, open_audit, True, "stat-close.json")
        with self.assertRaisesRegex(gate.Refused, "SUMMARY SHA"):
            gate.write_target_entry(
                policy, self.root / "bad-result.json", digest(policy), "record-result",
                record_root=self.record, action="stat-report-upload", attempt=1,
                result_status="PASS", summary_status=gate.SUCCESS_SUMMARY_STATUS["stat-report-upload"],
                summary_sha256="f" * 64, acceptance_report=self.acceptance,
                review_response=self.review, review_response_sha256=digest(self.review))
        self.assertTrue(summary.is_file())

    def test_fifth_authorization_switch_refused(self):
        value = entry()
        value["unexpected_authorized"] = False
        policy, _ = self.write_policy(value)
        with self.assertRaises(gate.Refused):
            self.open(policy, approval(), "fifth.json")


if __name__ == "__main__":
    unittest.main(verbosity=2)
