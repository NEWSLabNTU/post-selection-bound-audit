"""Synthetic tests for deploy_server_v2_selftest_v2; no SSH or real deployment is used."""
import hashlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

import deploy_server_v2_selftest_v2 as selftest


CHILD = r'''import json, pathlib, sys
code = int(sys.argv[1])
if len(sys.argv) > 2:
    pathlib.Path(sys.argv[2]).write_text("preserved", encoding="utf-8")
print(json.dumps({"ok": code == 0}))
print("child stderr", file=sys.stderr)
raise SystemExit(code)
'''


class DeploymentSelfTestTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.child = self.root / "child.py"
        self.child.write_text(CHILD, encoding="utf-8", newline="\n")

    def test_unexpected_child_failure_code_is_propagated_and_evidence_remains(self):
        evidence = self.root / "evidence"
        evidence.mkdir()
        marker = self.root / "marker.txt"
        code, directory = selftest.run_step([sys.executable, "-I", "-B", str(self.child), "7", str(marker)],
                                            evidence, "001_failure", dict(os.environ), 30)
        self.assertEqual(code, 7)
        with self.assertRaises(selftest.SelfTestFailure) as caught:
            selftest.require_exit(code, 0, "production deploy")
        self.assertEqual(caught.exception.exit_code, 7)
        self.assertEqual((directory / "exit_code.txt").read_text(encoding="ascii"), "7\n")
        self.assertIn(b"child stderr", (directory / "stderr.bin").read_bytes())
        self.assertEqual(marker.read_text(encoding="utf-8"), "preserved")

    def test_expected_negative_result_is_asserted(self):
        selftest.require_exit(2, 2, "expected refusal")
        with self.assertRaises(selftest.SelfTestFailure) as caught:
            selftest.require_exit(0, 2, "expected refusal")
        self.assertEqual(caught.exception.exit_code, 1)

    def test_required_success_parses_assertable_json_and_records_streams(self):
        evidence = self.root / "success_evidence"
        evidence.mkdir()
        result, directory = selftest.run_required(sys.executable, str(self.child), ["0"], evidence,
                                                   "001_success", dict(os.environ), timeout=30)
        self.assertEqual(result, {"ok": True})
        self.assertEqual((directory / "exit_code.txt").read_text(encoding="ascii"), "0\n")
        self.assertIn(b"child stderr", (directory / "stderr.bin").read_bytes())

    def test_main_propagates_first_production_failure_and_keeps_result_record(self):
        deploy = self.root / "deploy_fail.py"
        deploy.write_text("import sys\nprint('synthetic deploy failure', file=sys.stderr)\nraise SystemExit(9)\n",
                          encoding="utf-8", newline="\n")
        handoff = self.root / "handoff"
        handoff.mkdir()
        pack = self.root / "env.tar.gz"
        pack.write_bytes(b"synthetic pack")
        pack_sha = hashlib.sha256(pack.read_bytes()).hexdigest()
        evidence = self.root / "main_evidence"
        code = selftest.main(["--python", sys.executable, "--deploy-script", str(deploy),
                              "--handoff", str(handoff), "--env-pack", str(pack),
                              "--env-sha256", pack_sha, "--evidence", str(evidence)])
        self.assertEqual(code, 9)
        self.assertEqual((evidence / "001_bundle" / "exit_code.txt").read_text(encoding="ascii"), "9\n")
        result = json.loads((evidence / "SELFTEST_RESULT.json").read_bytes())
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["exit_code"], 9)
        self.assertTrue(result["evidence_preserved"])
        self.assertTrue((evidence / "sandbox").is_dir())


if __name__ == "__main__":
    unittest.main()
