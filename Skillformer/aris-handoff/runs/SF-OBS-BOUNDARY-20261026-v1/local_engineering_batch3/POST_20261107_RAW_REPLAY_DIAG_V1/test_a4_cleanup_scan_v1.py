"""Local regressions for the supervisor sweep and historical policy-copy preview."""
from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_raw_replay_cleanup_reconcile_v1 as reconcile
import a4_detached_supervisor_scan_v1 as scan
import a4_detached_supervisor_v6 as supervisor
import a4_detached_remote_v7 as remote


class Clock:
    def __init__(self):
        self.t = 0

    def monotonic(self):
        return self.t

    def sleep(self, seconds):
        self.t += seconds


def census(unknown=0, unreadable=0, matches=()):
    return {"matches": list(matches), "unreadable": unreadable, "unknown": unknown, "excluded": []}


class SupervisorSweep(unittest.TestCase):
    def test_real_entry_binding_and_watchdog_keeps_v3(self):
        self.assertIs(remote.sup, supervisor)
        self.assertIs(supervisor.supervisor_scan, scan)
        self.assertIs(supervisor.proc, scan.proc)

    def test_partial_and_zombie_identities_only(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "stat").write_bytes(b"btime 100\n")
            for pid in (41, 42):
                path = root / str(pid)
                path.mkdir()
                (path / "status").write_bytes(b"Uid:\t1000\t1000\t1000\t1000\n")
            fields = ["Z", "7", "42", "77", *["0"] * 15, "123"]
            (root / "42/stat").write_bytes(("42 (python) " + " ".join(fields)).encode("ascii"))
            (root / "42/environ").write_bytes(b"SENSITIVE=ignored\0")
            with patch.object(scan.os, "sysconf", return_value=100, create=True):
                result, details = scan.scan({scan.proc.MARKER: "task"}, scan.time.monotonic() + 5,
                                            root=root, uid=1000, task_session=77)
        self.assertEqual(result, census(unknown=2))
        self.assertEqual(details, [
            {"pid": 41, "comm": None, "ppid": None, "starttime": None},
            {"pid": 42, "comm": "python", "ppid": 7, "starttime": 123},
        ])

    def test_candidate_with_protected_cmdline_cannot_be_signaled(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            candidate = root / "42"
            candidate.mkdir()
            identity = {"pid": 42, "starttime": 123}
            scope = {scan.proc.MARKER: "task"}
            (candidate / "environ").write_bytes(b"SF_A4_TASK_MARKER=task\0")
            (candidate / "cmdline").write_bytes(b"python\0unitraj_av2_v1\0")
            with patch.object(scan.proc, "proc_stat", return_value=identity), \
                    patch.object(scan.proc, "owner", return_value=(1000, 1000)), \
                    patch.object(scan.proc, "pidfd_send_signal") as send:
                status = scan.proc.signal_bound(5, identity, scope, 9, scan.time.monotonic() + 5,
                                                proc=root, uid=1000)
            self.assertEqual(status, "UNVERIFIED")
            send.assert_not_called()

    def sweep(self, inputs, term=7, ordinary=1.5):
        clock = Clock()
        with patch.object(scan, "time", clock), patch.object(scan, "scan", side_effect=inputs), \
                patch.object(scan.proc, "send") as send:
            cleared, trace = scan.sweep({}, ordinary, term, ())
        send.assert_not_called()
        return cleared, trace, clock.t

    def test_unknown_clears_after_old_round_limit(self):
        detail = [{"pid": 42, "comm": "python", "ppid": 7, "starttime": 123}]
        cleared, trace, end = self.sweep([(census(unknown=1), detail)] * 7 + [(census(), [])])
        self.assertTrue(cleared)
        self.assertEqual(len(trace), 8)
        self.assertEqual(trace[6]["unknown_details"], detail)
        self.assertEqual(end, 3.5)

    def test_persistent_unknown_respects_term_write_reserve(self):
        cleared, trace, end = self.sweep([(census(unknown=1), [])] * 12)
        self.assertFalse(cleared)
        self.assertEqual(len(trace), 12)
        self.assertEqual(trace[-1]["unknown_details_omitted"], 1)
        self.assertEqual(end, 6)

    def test_unreadable_alone_keeps_existing_ordinary_budget(self):
        cleared, trace, end = self.sweep([(census(unreadable=1), [])] * 3)
        self.assertFalse(cleared)
        self.assertEqual(len(trace), 3)
        self.assertEqual(end, 1.5)

    def test_trace_rollover_preserves_latest_census(self):
        details = [{"pid": pid, "comm": "x" * 16, "ppid": 1, "starttime": 123}
                   for pid in range(1, scan.UNKNOWN_DETAIL_CAP + 1)]
        cleared, trace, _ = self.sweep([(census(unknown=128), details)] * 12)
        self.assertFalse(cleared)
        self.assertGreater(trace[0]["round"], 1)
        self.assertEqual(trace[-1]["round"], 12)
        self.assertEqual(trace[-1]["unknown_details"], details)
        self.assertLessEqual(sum(len(scan.proc.canonical(row)) for row in trace), scan.TRACE_BYTES)


class HistoricalReconcile(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.live = reconcile.c.LIVE_POLICY.resolve()
        cls.initial = cls.live.read_bytes()
        cls.policy = json.loads(cls.initial)
        cls.plan = reconcile.attempt2.load_plan(reconcile.PLAN)
        cls.target_plan, marker = reconcile.attempt2.target_for(cls.policy, cls.plan)
        cls.target = reconcile.attempt2.v13.target_identity(cls.plan, cls.target_plan, reconcile.PLAN["sha256"], marker)
        cls.record = reconcile.attempt2.record_path(reconcile.PLAN, cls.live)
        cls.wire = json.loads((cls.record / "stdout.bin").read_bytes())
        cls.files = {name: (cls.record / "RETURNED" / name).read_bytes()
                     for name in ("stdout.bin", *reconcile.accept.FILES)}

    def test_three_evidence_requirements(self):
        for field in ("matches", "unreadable", "unknown"):
            wire = copy.deepcopy(self.wire)
            wire["census"][field] = [{}] if field == "matches" else 1
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "0/0/0"):
                reconcile.cleanup_proof(wire, self.target, self.target_plan, self.files)
        wire = copy.deepcopy(self.wire)
        wire["watchdog"]["status"] = "UNVERIFIED"
        with self.assertRaisesRegex(ValueError, "watchdog CLEARED"):
            reconcile.cleanup_proof(wire, self.target, self.target_plan, self.files)
        for name in reconcile.accept.FILES:
            files = dict(self.files)
            files[name] += b"x"
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, "replay SHA"):
                reconcile.cleanup_proof(self.wire, self.target, self.target_plan, files)
        stdout = json.loads(self.files["stdout.bin"])
        stdout["status"] = "FAILED"
        with self.assertRaisesRegex(ValueError, "REPLAY_COMPLETE"):
            reconcile.cleanup_proof(self.wire, self.target, self.target_plan,
                                    dict(self.files, **{"stdout.bin": reconcile.canonical(stdout)}))

    def test_cli_only_changes_two_fields_in_target_copy(self):
        with tempfile.TemporaryDirectory(dir=HERE / "test-evidence") as directory:
            copy_path, audit = (Path(directory) / name for name in ("policy.json", "audit.json"))
            copy_path.write_bytes(self.initial)
            command = [sys.executable, "-I", "-B", str(HERE / "a4_raw_replay_cleanup_reconcile_v1.py")]
            args = ["--before-sha256", reconcile.digest(self.initial), "--audit", str(audit)]
            refused = subprocess.run(command + ["--policy", str(self.live)] + args,
                                     capture_output=True, text=True, timeout=20)
            self.assertEqual(refused.returncode, 2)
            self.assertIn("only a policy copy", refused.stderr)
            self.assertFalse(audit.exists())
            completed = subprocess.run(command + ["--policy", str(copy_path)] + args,
                                       capture_output=True, text=True, timeout=20)
            self.assertEqual(completed.returncode, 0, completed.stderr)
            after = json.loads(copy_path.read_bytes())
            expected = copy.deepcopy(self.policy)
            row = after[reconcile.TARGET]
            proof = row[reconcile.FIELD]
            self.assertEqual(row["remote_occupancy"], "RELEASED")
            self.assertEqual(proof["outcome_preserved"], "UNRESOLVED")
            self.assertFalse(proof["hold_released"] or proof["eligible_for_u"] or proof["unlocks_output_only"])
            expected[reconcile.TARGET].update(remote_occupancy="RELEASED", **{reconcile.FIELD: proof})
            self.assertEqual(after, expected)
            self.assertEqual(self.live.read_bytes(), self.initial)
            self.assertTrue(json.loads(audit.read_bytes())["preview_only"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
