# -*- coding: utf-8 -*-
"""Site endpoint and original-verifier isolation (code review round 3, items 5 and 1; server; suite `siteiso`).

Runs in RERUN_V1 (243) and in RERUN_V1_241 (241) alike.
Item 5 (the readback-sequence failure phase uses this chain's own SSH endpoint):
- the endpoint equals the host of the transport the runner loads;
- a real-shaped connect failure naming this endpoint (exit 255, empty stdout, no helper errors) is transport_connect,
  both directly and through predecessor_phase on a pinned record; the same failure naming the other site's address,
  and a reset by the other site, are "other".
Item 1 (the original readback is re-verified in the original-site namespace):
- `classify(policy, READBACK_ORIGINAL)` runs `RERUN_V1/classify_attempt_v1.py --original-process` in its own process
  (these same classifier bytes), and never re-verifies in this namespace;
- in that original-site process, a4_action_common_v23 carries the original WORK and validates the authentic original
  launch and upload plans (DIAG/BINDINGS_V1, pinned by SHA); in a site profile's own namespace the same plans are
  refused (the defect being guarded);
- the original-process mode refuses to run from any folder but RERUN_V1, or for another entry.
The full mixed-site run on the real original readback (re-verify, then the next 241 action through amended_state
without any mock) needs that readback, which exists only after the diagnostic batch ends; it is a required step
before the first rerun is prepared (disclosed).
usage: python -I -B test_site_isolation_v1.py
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v24 as c  # noqa: E402
import classify_attempt_v1 as classify  # noqa: E402

RESULTS = {}
SITES = {"10.4.42.243", "10.4.42.241"}


def put(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    return hashlib.sha256(raw).hexdigest()


class Endpoint(unittest.TestCase):
    def test_endpoint_matches_transport(self):
        folder = getattr(c, "TRANSPORT_DIR", c.TOOLS)
        spec = importlib.util.spec_from_file_location("_t_transport", folder / "first_d0_server_request_runner_v3.py")
        transport = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(transport)
        self.assertEqual(transport.HOST, "thsxw@" + c.SSH_ENDPOINT)
        RESULTS["endpoint"] = c.SSH_ENDPOINT

    def test_failure_phase_and_predecessor(self):
        mine = c.SSH_ENDPOINT
        other = (SITES - {mine}).pop()
        good = ("ssh: connect to host %s port 22: Connection timed out\n" % mine).encode()
        bad = ("ssh: connect to host %s port 22: Connection timed out\n" % other).encode()
        reset = ("kex_exchange_identification: read: Connection reset by peer\n"
                 "Connection reset by %s port 22\n" % other).encode()
        self.assertEqual(c.failure_phase(255, 0, good, []), "transport_connect")
        self.assertEqual(c.failure_phase(255, 0, bad, []), "other")
        self.assertEqual(c.failure_phase(255, 0, good + reset[:0] + ("Connection reset by %s port 22\n" % other).encode(),
                                         []), "other")
        marker = "a4_dr_lraw1001:1:" + "a" * 32
        phases = {}
        with tempfile.TemporaryDirectory() as tmp:
            for name, stderr in (("mine", good), ("other_site", bad)):
                record = Path(tmp) / name
                out_sha = put(record / "stdout.bin", b"")
                err_sha = put(record / "stderr.bin", stderr)
                summary = {"marker": marker, "ssh_exit": 255, "transport_errors": [],
                           "streams": {"stdout": {"captured": True, "bytes": 0, "sha256": out_sha},
                                       "stderr": {"captured": True, "bytes": len(stderr), "sha256": err_sha}}}
                raw = c.canonical(summary)
                row = {"result_summary_sha256": put(record / "SUMMARY.json", raw)}
                phases[name] = c.predecessor_phase(row, record, marker)
        self.assertEqual(phases, {"mine": "transport_connect", "other_site": "other"})
        RESULTS["failure_phase"] = phases


class OriginalIsolation(unittest.TestCase):
    def test_routed_to_original_process(self):
        seen = {}

        def fake_run(argv, **kwargs):
            seen["argv"], seen["cwd"] = argv, kwargs.get("cwd")
            Path(argv[-1]).write_text(json.dumps({"runs": {}, "readback_summary_sha256": "0" * 64}))
            return subprocess.CompletedProcess(argv, 0, b"", b"")
        with patch.object(classify.subprocess, "run", fake_run), \
                patch.object(classify, "reverify", side_effect=AssertionError("re-verified in this namespace")):
            report = classify.classify("/nonexistent/policy.json", classify.READBACK_ORIGINAL)
        verifier = Path(seen["argv"][3])
        self.assertEqual(verifier, (HERE.parent / "RERUN_V1" / "classify_attempt_v1.py").resolve())
        self.assertEqual(seen["argv"][4], classify.ORIGINAL_FLAG)
        self.assertEqual(verifier.read_bytes(), Path(classify.__file__).read_bytes())
        self.assertEqual(report["runs"], {})
        RESULTS["routed"] = {"verifier": str(verifier.relative_to(HERE.parent)), "flag": seen["argv"][4]}

    def test_original_namespace_validates_original_plans(self):
        probe = r'''
import json, sys
from pathlib import Path
sys.path[:0] = [sys.argv[1]]
import a4_action_common_v24 as c24  # first, as every entry of the chain does (a site profile preloads its modules)
import classify_attempt_v1 as cl
import a4_action_common_v23 as v23
out = {"work": v23.WORK}
for name, pin in (("launch", c24.ORIGINAL_LAUNCH_PLAN), ("upload", c24.ORIGINAL_UPLOAD_PLAN)):
    try:
        plan = v23.load_plan(pin)
        out[name] = "valid " + plan["remote_root"]
    except Exception as exc:
        out[name] = "refused: " + str(exc)[:100]
print(json.dumps(out))
'''
        if not Path(c.ORIGINAL_LAUNCH_PLAN["path"]).is_file():  # the original plans and their pins are local files
            RESULTS["namespaces"] = "local-only: the original plans pin local files; run on the local host"
            return
        found = {}
        for label, folder in (("original_site", HERE.parent / "RERUN_V1"), ("this_profile", HERE)):
            done = subprocess.run([sys.executable, "-I", "-B", "-c", probe, str(folder)], capture_output=True,
                                  text=True, timeout=300, cwd=str(folder))
            self.assertEqual(done.returncode, 0, done.stderr[-2000:])
            found[label] = json.loads(done.stdout.strip().splitlines()[-1])
        original = found["original_site"]
        self.assertTrue(original["work"].startswith("/mnt/disk1/"), original)
        self.assertTrue(original["launch"].startswith("valid /mnt/disk1/"), original)
        self.assertTrue(original["upload"].startswith("valid /mnt/disk1/"), original)
        if found["this_profile"]["work"] != original["work"]:  # a site profile: its own namespace refuses them
            self.assertTrue(found["this_profile"]["launch"].startswith("refused"), found)
        RESULTS["namespaces"] = found

    def test_original_process_mode_guards(self):
        with tempfile.TemporaryDirectory() as tmp:
            for label, argv in (("other_entry", [classify.ORIGINAL_FLAG, "/x/policy.json", "a4_dr_lraw1001_r1",
                                                 str(Path(tmp) / "o1.json")]),):
                done = subprocess.run([sys.executable, "-I", "-B", str(HERE.parent / "RERUN_V1" / "classify_attempt_v1.py"),
                                       *argv], capture_output=True, text=True, timeout=120)
                self.assertNotEqual(done.returncode, 0, label)
            refused = {"other_entry": True}
            if HERE != (HERE.parent / "RERUN_V1").resolve():
                done = subprocess.run([sys.executable, "-I", "-B", str(HERE / "classify_attempt_v1.py"),
                                       classify.ORIGINAL_FLAG, "/x/policy.json", classify.READBACK_ORIGINAL,
                                       str(Path(tmp) / "o2.json")], capture_output=True, text=True, timeout=120)
                self.assertNotEqual(done.returncode, 0)
                self.assertIn("original-site folder", done.stderr + done.stdout)
                refused["site_folder"] = True
        RESULTS["mode_guards"] = refused


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"results": RESULTS, "failures": len(program.result.failures),
                      "errors": len(program.result.errors), "tests": program.result.testsRun}, sort_keys=True))
    raise SystemExit(0 if program.result.wasSuccessful() else 1)
