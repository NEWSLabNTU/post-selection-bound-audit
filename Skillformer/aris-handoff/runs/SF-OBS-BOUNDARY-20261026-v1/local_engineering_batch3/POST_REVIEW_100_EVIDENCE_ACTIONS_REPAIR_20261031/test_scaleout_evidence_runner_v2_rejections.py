from __future__ import annotations

import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
RUNNER_PATH = HERE.parents[3] / "tools" / "scaleout_evidence_runner_v2.py"
SPEC = importlib.util.spec_from_file_location("evidence_runner_v2_under_test", RUNNER_PATH)
runner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runner)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def base_entry(action, city=None, minutes=None):
    actions = {}
    for name in runner.ACTION_TRUE_SWITCHES:
        actions[name] = {
            "attempt_limit": 0, "attempts_started": 0, "attempt_number": 0,
            "request_document_sha256": "0" * 64, "active_approval": None,
            "result_status": "NOT_STARTED",
        }
    actions[action].update({
        "attempt_limit": 1, "attempts_started": 1, "attempt_number": 1,
        "active_approval": {
            "action": action, "attempt_number": 1, "city": city,
            "request_document_sha256": "0" * 64, "review_status": "PASS",
            "review_response_sha256": "b" * 64,
            "other_mainline_server_action_running_user_confirmed": False,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": (
                runner.QUIET_WINDOW_MINUTES[action] if minutes is None else minutes),
        },
    })
    cities = {
        name: {"status": "NOT_STARTED", "report_sha256": None,
               "receipt_sha256": None, "report_remote_path": None,
               "map_attempt_number": None}
        for name in runner.CITY_ORDER
    }
    value = {
        "schema": runner.ENTRY_SCHEMA,
        "review_099_response_sha256": runner.REVIEW_099_SHA256,
        "review_100_response_sha256": runner.REVIEW_100_SHA256,
        "minimum_quiet_window_minutes": dict(runner.QUIET_WINDOW_MINUTES),
        "active_action": action, "active_city": city,
        "approved_runner_sha256": digest(RUNNER_PATH),
        "actions": actions, "map_recheck_cities": cities,
        "execution_forbidden": False,
    }
    value.update({key: key in runner.ACTION_TRUE_SWITCHES[action]
                  for key in runner.AUTHORIZATION_SWITCHES})
    return value


class RunnerV2RejectionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=HERE)
        self.root = Path(self.temp.name)
        self.old_policy = runner.POLICY
        self.old_docs = dict(runner.REQUEST_DOCUMENTS)
        runner.POLICY = self.root / "policy.json"
        for action in runner.ACTION_TRUE_SWITCHES:
            path = self.root / (action + ".md")
            path.write_text("synthetic reviewed document for " + action + "\n", encoding="utf-8")
            runner.REQUEST_DOCUMENTS[action] = path

    def tearDown(self):
        runner.POLICY = self.old_policy
        runner.REQUEST_DOCUMENTS.clear()
        runner.REQUEST_DOCUMENTS.update(self.old_docs)
        self.temp.cleanup()

    def write(self, entry, action):
        sha = digest(runner.REQUEST_DOCUMENTS[action])
        entry["actions"][action]["request_document_sha256"] = sha
        entry["actions"][action]["active_approval"]["request_document_sha256"] = sha
        runner.POLICY.write_text(json.dumps({runner.POLICY_ENTRY: entry}) + "\n", encoding="utf-8")

    def test_valid_stat_policy_passes_local_gate(self):
        entry = base_entry("stat-report-upload")
        self.write(entry, "stat-report-upload")
        _, _, attempt, city = runner.require_policy("stat-report-upload")
        self.assertEqual((attempt, city), (1, None))

    def test_map_window_34_refused_35_passes(self):
        bad = base_entry("map-recheck", "singapore", 34)
        bad["actions"]["stat-report-upload"]["result_status"] = "PASS"
        self.write(bad, "map-recheck")
        with self.assertRaisesRegex(runner.Refused, "below 35"):
            runner.require_policy("map-recheck")
        good = base_entry("map-recheck", "singapore", 35)
        good["actions"]["stat-report-upload"]["result_status"] = "PASS"
        self.write(good, "map-recheck")
        _, _, _, city = runner.require_policy("map-recheck")
        self.assertEqual(city, "singapore")

    def test_number_mismatch_refused(self):
        entry = base_entry("stat-report-upload")
        entry["actions"]["stat-report-upload"]["active_approval"]["attempt_number"] = 2
        self.write(entry, "stat-report-upload")
        with self.assertRaises(runner.Refused):
            runner.require_policy("stat-report-upload")

    def test_city_order_refused(self):
        entry = base_entry("map-recheck", "boston", 35)
        entry["actions"]["stat-report-upload"]["result_status"] = "PASS"
        self.write(entry, "map-recheck")
        with self.assertRaises(runner.Refused):
            runner.require_policy("map-recheck")

    def test_runner_sha_mismatch_refused(self):
        entry = base_entry("stat-report-upload")
        entry["approved_runner_sha256"] = "f" * 64
        self.write(entry, "stat-report-upload")
        with self.assertRaises(runner.Refused):
            runner.require_policy("stat-report-upload")

    def test_request_document_sha_mismatch_refused(self):
        entry = base_entry("stat-report-upload")
        self.write(entry, "stat-report-upload")
        root = json.loads(runner.POLICY.read_text(encoding="utf-8"))
        root[runner.POLICY_ENTRY]["actions"]["stat-report-upload"]["request_document_sha256"] = "e" * 64
        runner.POLICY.write_text(json.dumps(root) + "\n", encoding="utf-8")
        with self.assertRaises(runner.Refused):
            runner.require_policy("stat-report-upload")


if __name__ == "__main__":
    unittest.main(verbosity=2)
