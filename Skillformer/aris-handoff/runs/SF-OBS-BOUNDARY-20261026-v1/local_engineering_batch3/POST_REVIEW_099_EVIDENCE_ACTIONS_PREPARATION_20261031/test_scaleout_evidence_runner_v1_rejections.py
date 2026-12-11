from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
RUNNER_PATH = HERE.parents[3] / "tools" / "scaleout_evidence_runner_v1.py"
SPEC = importlib.util.spec_from_file_location("evidence_runner_under_test", RUNNER_PATH)
runner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runner)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def base_entry(action, city=None):
    docs = {name: "0" * 64 for name in runner.ACTION_TRUE_SWITCHES}
    actions = {}
    for name in runner.ACTION_TRUE_SWITCHES:
        actions[name] = {
            "attempt_limit": 0, "attempts_started": 0, "attempt_number": 0,
            "request_document_sha256": docs[name], "active_approval": None,
            "result_status": "NOT_STARTED",
        }
    actions[action].update({
        "attempt_limit": 1, "attempts_started": 1, "attempt_number": 1,
        "active_approval": {
            "action": action, "attempt_number": 1, "city": city,
            "request_document_sha256": docs[action], "review_status": "PASS",
            "review_response_sha256": "b" * 64,
            "other_mainline_server_action_running_user_confirmed": False,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
        },
    })
    cities = {
        name: {"status": "NOT_STARTED", "report_sha256": None,
               "map_attempt_number": None}
        for name in runner.CITY_ORDER
    }
    value = {
        "review_099_response_sha256": runner.REVIEW_099_SHA256,
        "active_action": action, "active_city": city,
        "approved_runner_sha256": digest(RUNNER_PATH),
        "actions": actions, "map_recheck_cities": cities,
        "execution_forbidden": False,
    }
    value.update({key: key in runner.ACTION_TRUE_SWITCHES[action]
                  for key in runner.AUTHORIZATION_SWITCHES})
    return value, docs


class RunnerRejectionTests(unittest.TestCase):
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
        entry, _ = base_entry("stat-report-upload")
        self.write(entry, "stat-report-upload")
        _, _, attempt, city = runner.require_policy("stat-report-upload")
        self.assertEqual((attempt, city), (1, None))

    def test_number_mismatch_refused(self):
        entry, _ = base_entry("stat-report-upload")
        entry["actions"]["stat-report-upload"]["active_approval"]["attempt_number"] = 2
        self.write(entry, "stat-report-upload")
        with self.assertRaises(runner.Refused):
            runner.require_policy("stat-report-upload")

    def test_city_order_refused(self):
        entry, _ = base_entry("map-recheck", "boston")
        entry["actions"]["stat-report-upload"]["result_status"] = "PASS"
        self.write(entry, "map-recheck")
        with self.assertRaises(runner.Refused):
            runner.require_policy("map-recheck")

    def test_runner_sha_mismatch_refused(self):
        entry, _ = base_entry("stat-report-upload")
        entry["approved_runner_sha256"] = "f" * 64
        self.write(entry, "stat-report-upload")
        with self.assertRaises(runner.Refused):
            runner.require_policy("stat-report-upload")

    def test_request_document_sha_mismatch_refused(self):
        entry, _ = base_entry("stat-report-upload")
        self.write(entry, "stat-report-upload")
        entry = json.loads(runner.POLICY.read_text(encoding="utf-8"))[runner.POLICY_ENTRY]
        entry["actions"]["stat-report-upload"]["request_document_sha256"] = "e" * 64
        runner.POLICY.write_text(json.dumps({runner.POLICY_ENTRY: entry}) + "\n", encoding="utf-8")
        with self.assertRaises(runner.Refused):
            runner.require_policy("stat-report-upload")


if __name__ == "__main__":
    unittest.main(verbosity=2)
