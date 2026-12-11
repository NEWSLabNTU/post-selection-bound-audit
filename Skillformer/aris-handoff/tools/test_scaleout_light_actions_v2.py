"""Gate v7 and the light runner, with synthetic files and a local child in place of ssh.

No server connection.  The state machine runs on a copy of the real policy file.  The upload
scripts run in WSL against a temp tree, through ``bash -s`` under ``env -i`` as in production.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import formal_scaleout_driver_v11 as driver
import scaleout_light_runner_v2 as runner
import server_clock_measure_v2 as clock
import update_execution_policy_gate_v7 as gate


REAL_POLICY = Path(__file__).resolve().parents[1] / "config" / "execution_policy.json"
SCRIPTS = runner.PREP


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class GateCase:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.policy = self.root / "execution_policy.json"
        self.policy.write_bytes(REAL_POLICY.read_bytes())
        self.count = 0
        self.requests = {name: ("%x" % (i + 1)) * 64 for i, name in enumerate(gate.ACTION_ORDER)}
        init = self.root / "init.json"
        init.write_bytes(gate.canonical({
            "schema": "skillformer_scaleout_light_init_v1", "approved_gate_sha256": sha(gate.__file__),
            "approved_runner_sha256": sha(runner.__file__), "request_document_sha256": self.requests}))
        self.call("init", "--init-json", str(init), "--expected-before-sha256", sha(self.policy))

    def call(self, mode, *args):
        self.count += 1
        audit = self.root / ("audit_%d.json" % self.count)
        with mock.patch.object(gate, "RECORD_ROOT", self.root):
            code = gate.run(["--mode", mode, "--policy", str(self.policy), "--audit", str(audit)] + list(args))
        self.last_audit = audit
        return code

    def approval(self, action, attempt, minutes=20, **changes):
        path = self.root / ("approval_%s_%d_%d.json" % (action, attempt, self.count))
        value = {"schema": gate.APPROVAL_SCHEMA, "action": action, "attempt_number": attempt,
                 "user_approval_verbatim": "approved", "other_mainline_server_action_running_user_confirmed": False,
                 "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": minutes,
                 "request_document_sha256": self.requests[action], "runner_sha256": sha(runner.__file__),
                 "review_response_sha256": "9" * 64, "review_status": "PASS"}
        value.update(changes)
        path.write_bytes(gate.canonical(value))
        return path

    def open(self, action, attempt=1, **changes):
        return self.call("open", "--approval-json", str(self.approval(action, attempt, **changes)),
                         "--expected-before-sha256", sha(self.policy))

    def close(self, started):
        return self.call("close", "--open-audit", str(self.opened), "--execution-started", started)

    def entry(self):
        return json.loads(self.policy.read_bytes())[gate.POLICY_ENTRY]

    def run_and_result(self, action, attempt=1, result="PASS"):
        self.open(action, attempt)
        self.opened = self.last_audit
        directory = gate.record_directory(self.root, action, attempt)
        directory.mkdir()
        self.close("yes")
        status = gate.SUCCESS_STATUS[action] if result == "PASS" else "FAILED_X"
        (directory / "SUMMARY.json").write_bytes(gate.canonical({"schema": gate.SUMMARY_SCHEMA, "action": action, "status": status}))
        report = self.root / "acceptance.md"
        report.write_text("ok", encoding="utf-8")
        review = self.root / "review.md"
        review.write_text("ok", encoding="utf-8")
        return self.call("record-result", "--action", action, "--attempt-number", str(attempt), "--result", result,
                         "--summary-status", status, "--summary-sha256", sha(directory / "SUMMARY.json"),
                         "--acceptance-report", str(report), "--review-response", str(review),
                         "--review-response-sha256", sha(review), "--expected-before-sha256", sha(self.policy))


class GateV7Tests(unittest.TestCase):
    def test_init_adds_only_the_locked_entry_and_keeps_every_other_entry(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            before = json.loads(REAL_POLICY.read_bytes())
            after = json.loads(case.policy.read_bytes())
            self.assertEqual(list(after)[:-1], list(before))
            self.assertEqual(list(after)[-1], gate.POLICY_ENTRY)
            self.assertEqual({key: after[key] for key in before}, before)
            self.assertFalse(gate.true_switches(case.entry()))
            self.assertIs(case.entry()["execution_forbidden"], True)
            original = REAL_POLICY.read_bytes().rstrip()
            self.assertTrue(case.policy.read_bytes().startswith(original[:-1].rstrip()))

    def test_init_twice_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            init = case.root / "init.json"
            with self.assertRaisesRegex(gate.Refused, "already exists"):
                case.call("init", "--init-json", str(init), "--expected-before-sha256", sha(case.policy))

    def test_open_sets_exactly_the_action_switches_and_close_clears_them(self):
        for action in gate.ACTION_ORDER[:2]:
            with self.subTest(action=action), tempfile.TemporaryDirectory() as root:
                case = GateCase(root)
                case.open(action)
                case.opened = case.last_audit
                self.assertEqual(gate.true_switches(case.entry()), set(gate.ACTION_TRUE_SWITCHES[action]))
                self.assertIs(case.entry()["execution_forbidden"], False)
                case.close("no")
                self.assertFalse(gate.true_switches(case.entry()))
                self.assertIs(case.entry()["execution_forbidden"], True)
                self.assertEqual(case.entry()["actions"][action]["attempts_started"], 0)

    def test_only_tool_upload_may_write_to_the_server(self):
        self.assertIn("server_write_authorized", gate.ACTION_TRUE_SWITCHES["tool-upload"])
        for action in ("clock-measure", "handshake-probe"):
            self.assertNotIn("server_write_authorized", gate.ACTION_TRUE_SWITCHES[action])
        for action in gate.ACTION_ORDER:
            self.assertEqual(gate.ACTION_TRUE_SWITCHES[action], frozenset(runner.ACTION_TRUE_SWITCHES[action]))
            self.assertNotIn("real_data_read_authorized", gate.ACTION_TRUE_SWITCHES[action])
            self.assertNotIn("formal_extraction_authorized", gate.ACTION_TRUE_SWITCHES[action])

    def test_short_window_or_wrong_bindings_are_refused(self):
        cases = [({"minutes": 19}, "quiet-window"),
                 ({"other_mainline_server_action_running_user_confirmed": True}, "running confirmation"),
                 ({"review_status": "BLOCK"}, "review PASS"),
                 ({"runner_sha256": "0" * 64}, "runner differs"),
                 ({"request_document_sha256": "0" * 64}, "request document"),
                 ({"attempt": 2}, "next number")]
        for change, message in cases:
            with self.subTest(change=change), tempfile.TemporaryDirectory() as root:
                case = GateCase(root)
                attempt = change.pop("attempt", 1)
                with self.assertRaisesRegex(gate.Refused, message):
                    case.open("clock-measure", attempt, **change)
                self.assertFalse(gate.true_switches(case.entry()))

    def test_probe_needs_a_passed_tool_upload(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            with self.assertRaisesRegex(gate.Refused, "uploaded tools"):
                case.open("handshake-probe")
            self.assertEqual(case.run_and_result("tool-upload"), 0)
            self.assertEqual(case.open("handshake-probe"), 0)

    def test_pending_result_blocks_the_next_attempt_and_pass_is_final(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            case.open("clock-measure")
            case.opened = case.last_audit
            gate.record_directory(case.root, "clock-measure", 1).mkdir()
            case.close("yes")
            with self.assertRaisesRegex(gate.Refused, "not recorded"):
                case.open("clock-measure", 2)
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            self.assertEqual(case.run_and_result("clock-measure", 1, "FAILED"), 0)
            self.assertEqual(case.run_and_result("clock-measure", 2, "PASS"), 0)
            with self.assertRaisesRegex(gate.Refused, "reopening is forbidden"):
                case.open("clock-measure", 3)

    def test_close_cannot_lie_about_whether_it_started(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            case.open("clock-measure")
            case.opened = case.last_audit
            with self.assertRaisesRegex(gate.Refused, "requires the record directory"):
                case.close("yes")
            gate.record_directory(case.root, "clock-measure", 1).mkdir()
            with self.assertRaisesRegex(gate.Refused, "after a record appeared"):
                case.close("no")

    def test_failed_summary_cannot_be_recorded_as_pass(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            case.open("clock-measure")
            case.opened = case.last_audit
            directory = gate.record_directory(case.root, "clock-measure", 1)
            directory.mkdir()
            case.close("yes")
            (directory / "SUMMARY.json").write_bytes(gate.canonical({"schema": gate.SUMMARY_SCHEMA, "action": "clock-measure", "status": "FAILED_X"}))
            report = case.root / "r.md"
            report.write_text("x", encoding="utf-8")
            with self.assertRaisesRegex(gate.Refused, "fixed success status"):
                case.call("record-result", "--action", "clock-measure", "--attempt-number", "1", "--result", "PASS",
                          "--summary-status", "FAILED_X", "--summary-sha256", sha(directory / "SUMMARY.json"),
                          "--acceptance-report", str(report), "--review-response", str(report),
                          "--review-response-sha256", sha(report), "--expected-before-sha256", sha(case.policy))

    def test_write_that_touches_another_entry_is_refused_and_policy_is_kept(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            before = case.policy.read_bytes()
            real = gate.find_value_span
            first_key = next(iter(json.loads(before)))
            def wrong_span(text, wanted):
                # A bug that edits another entry instead of the target.
                span, closing = real(text, first_key)
                return span, closing
            with mock.patch.object(gate, "find_value_span", side_effect=wrong_span):
                with self.assertRaisesRegex(gate.Refused, "non-target entry"):
                    case.open("clock-measure")
            self.assertEqual(case.policy.read_bytes(), before)

    def test_gate_and_runner_share_one_production_record_root(self):
        self.assertEqual(gate.RECORD_ROOT, runner.PREP)
        self.assertEqual(gate.RECORD_PREFIX, runner.RECORD_PREFIX)
        self.assertEqual(gate.POLICY_ENTRY, runner.POLICY_ENTRY)
        for action in gate.ACTION_ORDER:
            self.assertEqual(gate.record_directory(gate.RECORD_ROOT, action, 3),
                             runner.PREP / (runner.RECORD_PREFIX[action] + "3"))
        with self.assertRaises(SystemExit), mock.patch("sys.stderr"):
            gate.run(["--mode", "close", "--policy", "p", "--audit", "a", "--record-root", "elsewhere"])

    def test_record_made_by_the_real_runner_cannot_be_closed_as_not_run(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            case.open("clock-measure")
            case.opened = case.last_audit
            script = case.root / "date.py"
            script.write_text("import time\nprint('%.9f' % (time.time() - 240))\n", encoding="utf-8")
            transport = FakeTransport([sys.executable, "-I", "-B", str(script)])
            with mock.patch.object(runner, "POLICY", case.policy), mock.patch.object(runner, "PREP", case.root):
                self.assertEqual(runner.clock_measure(transport), 0)
            with self.assertRaisesRegex(gate.Refused, "after a record appeared"):
                case.close("no")
            self.assertEqual(case.close("yes"), 0)
            self.assertFalse(gate.true_switches(case.entry()))

    def test_open_with_a_missing_audit_directory_leaves_the_policy_closed(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            before = case.policy.read_bytes()
            approval = case.approval("clock-measure", 1)
            with mock.patch.object(gate, "RECORD_ROOT", case.root), self.assertRaisesRegex(gate.Refused, "audit directory"):
                gate.run(["--mode", "open", "--policy", str(case.policy), "--audit", str(case.root / "missing" / "a.json"),
                          "--approval-json", str(approval), "--expected-before-sha256", sha(case.policy)])
            self.assertEqual(case.policy.read_bytes(), before)

    def test_failed_audit_write_leaves_the_policy_closed(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            before = case.policy.read_bytes()
            with mock.patch.object(gate, "write_audit", side_effect=OSError("disk full")):
                with self.assertRaisesRegex(OSError, "disk full"):
                    case.open("clock-measure")
            self.assertEqual(case.policy.read_bytes(), before)
            self.assertFalse(gate.true_switches(case.entry()))

    def test_audit_of_a_failed_commit_cannot_close_anything(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            before = case.policy.read_bytes()
            with mock.patch.object(gate.os, "replace", side_effect=OSError("locked")):
                with self.assertRaisesRegex(OSError, "locked"):
                    case.open("clock-measure")
            self.assertEqual(case.policy.read_bytes(), before)
            case.opened = case.root / ("audit_%d.json" % case.count)
            self.assertEqual(json.loads(case.opened.read_bytes())["mode"], "open")
            with self.assertRaisesRegex(gate.Refused, "before SHA-256 differs"):
                case.close("no")

    def test_open_audit_is_complete_on_disk_before_the_policy_opens(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            seen = []
            real = gate.os.replace
            def replace(source, destination):
                audit = json.loads(case.root.joinpath("audit_%d.json" % case.count).read_bytes())
                seen.append((audit["policy_sha256_after"], sha(source)))
                real(source, destination)
            with mock.patch.object(gate.os, "replace", side_effect=replace):
                case.open("clock-measure")
            self.assertEqual(len(seen), 1)
            self.assertEqual(seen[0][0], seen[0][1])

    def test_changed_gate_bytes_are_refused(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            with mock.patch.object(gate, "sha256_file", return_value="0" * 64):
                with self.assertRaisesRegex(gate.Refused, "gate bytes"):
                    case.open("clock-measure")


class FakeTransport:
    """Runs a local child instead of ssh; the runner's own logic is the real code."""
    HOST = "synthetic-host"
    SCP = "scp"
    SCP_OPTIONS = []

    def __init__(self, child):
        self.child = child
        self.commands = []

    def ssh_argv(self, command):
        self.commands.append(command)
        return self.child

    def make_record(self, path):
        Path(path).mkdir()
        return Path(path)

    def write_json_new(self, path, value):
        Path(path).write_text(json.dumps(value), encoding="utf-8")

    def utc_now(self):
        return "2026-11-01T00:00:00+00:00"


class UploadTransport(FakeTransport):
    """Records each step's timeout and advances a fake monotonic clock by a fixed step time."""

    def __init__(self, clock_value, step_seconds, finalize_output=b""):
        super().__init__(["unused"])
        self.clock_value, self.step_seconds, self.finalize_output = clock_value, step_seconds, finalize_output
        self.steps = []

    def run_step(self, record, name, argv, timeout_seconds, payload=None, payload_sha=None):
        self.steps.append((name, timeout_seconds))
        self.clock_value["now"] += self.step_seconds
        stdout = Path(record) / (name + ".stdout.bin")
        stdout.write_bytes(self.finalize_output)
        return {"name": name, "returncode": 0, "transport_error": None, "stream_complete": True,
                "stdout_path": str(stdout)}


class RunnerTests(unittest.TestCase):
    def setup_policy(self, root, action):
        policy = Path(root) / "policy.json"
        switches = {key: False for key in gate.AUTHORIZATION_SWITCHES}
        switches.update({key: True for key in gate.ACTION_TRUE_SWITCHES[action]})
        policy.write_text(json.dumps({runner.POLICY_ENTRY: dict(
            switches, schema=runner.ENTRY_SCHEMA, active_action=action, execution_forbidden=False,
            approved_runner_sha256=sha(runner.__file__),
            actions={action: {"attempts_started": 1, "active_approval": {"action": action}}})}), encoding="utf-8")
        return mock.patch.object(runner, "POLICY", policy), mock.patch.object(runner, "PREP", Path(root))

    def test_closed_policy_refuses_every_action(self):
        with tempfile.TemporaryDirectory() as root:
            policy = Path(root) / "policy.json"
            policy.write_text("{}", encoding="utf-8")
            with mock.patch.object(runner, "POLICY", policy):
                for action in runner.ACTION_TRUE_SWITCHES:
                    with self.assertRaisesRegex(runner.Refused, "absent"):
                        runner.require_policy(action)

    def test_other_action_open_does_not_authorize_this_one(self):
        with tempfile.TemporaryDirectory() as root:
            patch_policy, patch_prep = self.setup_policy(root, "clock-measure")
            with patch_policy:
                with self.assertRaisesRegex(runner.Refused, "not open"):
                    runner.require_policy("tool-upload")

    def test_clock_measure_records_a_driver_acceptable_measurement(self):
        with tempfile.TemporaryDirectory() as root:
            root = str(Path(root).resolve())
            patch_policy, patch_prep = self.setup_policy(root, "clock-measure")
            script = Path(root) / "date.py"
            script.write_text("import time\nprint('%.9f' % (time.time() - 240))\n", encoding="utf-8")
            transport = FakeTransport([sys.executable, "-I", "-B", str(script)])
            with patch_policy, patch_prep:
                self.assertEqual(runner.clock_measure(transport), 0)
            record = Path(root) / "SCALEOUT_LIGHT_CLOCK_MEASURE_ATTEMPT1"
            summary = json.loads((record / "SUMMARY.json").read_bytes())
            self.assertEqual(summary["status"], "CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE")
            self.assertEqual(transport.commands, [clock.REMOTE_COMMAND])
            value = json.loads((record / "clock_measurement.json").read_bytes())
            self.assertIn(value["server_clock_offset_seconds"], (-241, -240))
            parsed = driver.parse_time(value["measured_at_utc"], "time")
            pin = {"path": str(record / "clock_measurement.json"), "sha256": sha(record / "clock_measurement.json")}
            driver.validate_clock_measurement(pin, value["server_clock_offset_seconds"], parsed)

    def clock_failure(self, root, child_text, *patches):
        root = str(Path(root).resolve())
        patch_policy, patch_prep = self.setup_policy(root, "clock-measure")
        script = Path(root) / "child.py"
        script.write_text(child_text, encoding="utf-8")
        transport = FakeTransport([sys.executable, "-I", "-B", str(script)])
        with patch_policy, patch_prep:
            self.assertEqual(runner.clock_measure(transport), 2)
        record = Path(root) / "SCALEOUT_LIGHT_CLOCK_MEASURE_ATTEMPT1"
        self.assertIn("CLOCK_MEASURE_FAILED_NO_RETRY", json.loads((record / "SUMMARY.json").read_bytes())["status"])
        self.assertFalse((record / "clock_measurement.json").exists())
        return record, json.loads((record / "ssh_outcome.json").read_bytes())

    def test_failed_clock_measure_keeps_the_raw_response(self):
        with tempfile.TemporaryDirectory() as root:
            record, outcome = self.clock_failure(
                root, "import sys\nsys.stdout.write('odd');sys.stderr.write('denied');sys.exit(3)\n")
            self.assertEqual(outcome["returncode"], 3)
            self.assertIs(outcome["timed_out"], False)
            self.assertEqual((record / "ssh.stdout.bin").read_bytes(), b"odd")
            self.assertEqual((record / "ssh.stderr.bin").read_bytes(), b"denied")

    def test_timed_out_clock_measure_records_the_timeout(self):
        with tempfile.TemporaryDirectory() as root, mock.patch.object(clock, "SSH_TIMEOUT_SECONDS", 1):
            record, outcome = self.clock_failure(root, "import time\ntime.sleep(30)\n")
            self.assertIs(outcome["timed_out"], True)
            self.assertIsNone(outcome["returncode"])

    def upload(self, root, step_seconds, finalize_output=None):
        root = str(Path(root).resolve())
        patch_policy, patch_prep = self.setup_policy(root, "tool-upload")
        names = ["formal_scaleout_remote_worker_v11.py", "proc_io_supervisor_v7.py", "formal_parent_receipt_v3.py",
                 "scaleout_handshake_probe_v2.py"]
        files = [{"name": name, "sha256": sha(runner.TOOLS / name)} for name in names]
        manifest = Path(root) / "manifest.json"
        manifest.write_text(json.dumps({"files": files, "prepare_sha256": "0" * 64, "finalize_sha256": "0" * 64}), encoding="utf-8")
        output = b"".join(("FINAL %s %s mode=400 nlink=1\n" % (row["name"], row["sha256"])).encode("ascii") for row in files)
        value = {"now": 1000.0}
        transport = UploadTransport(value, step_seconds, output if finalize_output is None else finalize_output)
        with patch_policy, patch_prep, mock.patch.object(runner, "UPLOAD_MANIFEST", manifest):
            code = runner.tool_upload(transport, mono_fn=lambda: value["now"])
        summary = json.loads((Path(root) / "SCALEOUT_LIGHT_TOOL_UPLOAD_ATTEMPT1" / "SUMMARY.json").read_bytes())
        return code, summary, transport

    def test_upload_within_the_budget_passes_with_the_step_limits(self):
        with tempfile.TemporaryDirectory() as root:
            code, summary, transport = self.upload(root, 1.0)
            self.assertEqual(code, 0, summary)
            self.assertEqual(summary["status"], "TOOL_UPLOAD_PASS_PENDING_ACCEPTANCE")
            self.assertEqual([row[1] for row in transport.steps], [240, 300, 300, 300, 300, 240])

    def test_upload_stops_before_the_next_connection_when_the_budget_is_spent(self):
        # No step reaches its own limit, yet four of them use up the shared budget.
        with tempfile.TemporaryDirectory() as root:
            code, summary, transport = self.upload(root, 200.0)
            self.assertEqual(code, 2)
            self.assertEqual(summary["status"], "UPLOAD_BUDGET_EXHAUSTED_PARTIAL_PRESERVED_NO_RETRY")
            self.assertEqual([row[1] for row in transport.steps], [240, 300, 300, 180])
            self.assertFalse(any("finalize" in row[0] for row in transport.steps))

    def test_expired_kill_wait_is_named_in_the_summary(self):
        with tempfile.TemporaryDirectory() as root:
            def stuck(*_args, **_kwargs):
                raise subprocess.TimeoutExpired("ssh", 30)
            with mock.patch.object(UploadTransport, "run_step", stuck):
                code, summary, _ = self.upload(root, 1.0)
            self.assertEqual(code, 2)
            self.assertEqual(summary["status"], "TRANSPORT_KILL_WAIT_EXPIRED_PARTIAL_PRESERVED_NO_RETRY")

    def test_upload_worst_case_fits_the_quiet_window(self):
        # A step may start just before the budget ends.  Kill waits are the transport's two 30 s
        # waits; the remote script ends by its own timeout -k 5.  120 s stay for approval to start.
        local_end = runner.UPLOAD_BUDGET_SECONDS + 60
        remote_end = runner.UPLOAD_BUDGET_SECONDS - runner.MIN_STEP_SECONDS + runner.REMOTE_SCRIPT_TIMEOUT_SECONDS + 5
        self.assertLessEqual(max(local_end, remote_end) + 120, gate.QUIET_WINDOW_MINUTES * 60)
        self.assertLess(runner.PROBE_TIMEOUT_SECONDS + 30 + 60, gate.QUIET_WINDOW_MINUTES * 60)

    def probe_child(self, root, script_text):
        script = Path(root) / "probe_child.py"
        script.write_text(script_text, encoding="utf-8")
        return [sys.executable, "-I", "-B", str(script)]

    def run_probe(self, root, ready_sha, body):
        root = str(Path(root).resolve())
        patch_policy, patch_prep = self.setup_policy(root, "handshake-probe")
        manifest = Path(root) / "manifest.json"
        tool = "formal_scaleout_remote_worker_v11.py"
        manifest.write_text(json.dumps({"files": [{"name": tool, "sha256": sha(runner.TOOLS / tool)}]}), encoding="utf-8")
        self.marker = Path(root) / "received_line"
        child = self.probe_child(root, body % {"sha": ready_sha, "marker": str(self.marker)})
        transport = FakeTransport(child)
        with patch_policy, patch_prep, mock.patch.object(runner, "UPLOAD_MANIFEST", manifest):
            code = runner.handshake_probe(transport)
        record = Path(root) / "SCALEOUT_LIGHT_HANDSHAKE_PROBE_ATTEMPT1"
        return code, json.loads((record / "SUMMARY.json").read_bytes()), transport

    GOOD = ("import sys,json\nsys.stdout.buffer.write(b'SKILLFORMER_READY %(sha)s\\n');sys.stdout.buffer.flush()\n"
            "line=sys.stdin.buffer.readline()\nopen(r'%(marker)s','wb').write(line)\nassert line==b'SKILLFORMER_GO\\n'\n"
            "sys.stdout.buffer.write(json.dumps({'schema':'skillformer_handshake_probe_result_v1','go_accepted':True,"
            "'seconds_from_ready_to_go':0.1,'data_opened':False,'files_written':False}).encode());sys.stdout.buffer.flush()\n")

    def test_probe_passes_over_real_pipes(self):
        tool = runner.TOOLS / "formal_scaleout_remote_worker_v11.py"
        with tempfile.TemporaryDirectory() as root:
            code, summary, transport = self.run_probe(root, sha(tool), self.GOOD)
            self.assertEqual(code, 0, summary)
            self.assertEqual(summary["status"], "HANDSHAKE_PROBE_PASS_PENDING_ACCEPTANCE")
            self.assertIn("/tools/scaleout_v2/scaleout_handshake_probe_v2.py", transport.commands[0])
            self.assertTrue(all(driver.SAFE_REMOTE_TOKEN.fullmatch(token) for token in transport.commands[0].split(" ")))

    def test_probe_with_another_worker_gets_no_go_and_fails(self):
        with tempfile.TemporaryDirectory() as root:
            code, summary, _ = self.run_probe(root, "0" * 64, self.GOOD)
            self.assertEqual(code, 2)
            self.assertIn("HANDSHAKE_PROBE_FAILED_NO_RETRY", summary["status"])
            self.assertEqual(self.marker.read_bytes(), driver.NO_GO_LINE)

    def test_upload_manifest_refuses_a_changed_tool(self):
        with tempfile.TemporaryDirectory() as root:
            manifest = Path(root) / "manifest.json"
            manifest.write_text(json.dumps({"files": [{"name": "formal_scaleout_remote_worker_v11.py", "sha256": "0" * 64}]}), encoding="utf-8")
            with mock.patch.object(runner, "UPLOAD_MANIFEST", manifest):
                with self.assertRaisesRegex(runner.Refused, "SHA differs"):
                    runner.load_manifest()


@unittest.skipUnless(sys.platform.startswith("linux"), "the upload scripts run on Linux")
class UploadScriptTests(unittest.TestCase):
    def run_script(self, name, work):
        text = (SCRIPTS / name).read_text(encoding="ascii")
        real = "WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
        self.assertEqual(text.count(real), 1)
        return subprocess.run(["/usr/bin/env", "-i", "PATH=/usr/bin:/bin", "HOME=" + str(work), "LANG=C.UTF-8",
                               "/bin/bash", "--noprofile", "--norc", "-s"],
                              input=text.replace(real, "WORK=" + str(work)).encode("ascii"),
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)

    def test_prepare_then_finalize_installs_every_pinned_file_read_only(self):
        manifest = json.loads((SCRIPTS / "tool_upload_manifest.json").read_bytes())
        with tempfile.TemporaryDirectory() as root:
            work = Path(os.path.realpath(root))
            (work / "tools").mkdir()
            done = self.run_script("tool_upload_prepare_v2.sh", work)
            self.assertEqual(done.returncode, 0, done.stderr)
            target = work / "tools" / "scaleout_v2"
            self.assertTrue(target.is_dir())
            for row in manifest["files"]:
                shutil.copy2(str(runner.TOOLS / row["name"]), str(target / (row["name"] + ".partial")))
            done = self.run_script("tool_upload_finalize_v2.sh", work)
            self.assertEqual(done.returncode, 0, done.stderr)
            for row in manifest["files"]:
                line = "FINAL %s %s mode=400 nlink=1" % (row["name"], row["sha256"])
                self.assertIn(line.encode(), done.stdout)
                self.assertEqual(sha(target / row["name"]), row["sha256"])
                self.assertEqual(oct((target / row["name"]).stat().st_mode & 0o777), "0o400")
            self.assertEqual(self.run_script("tool_upload_prepare_v2.sh", work).returncode != 0, True)

    def test_finalize_refuses_a_changed_file_and_keeps_it(self):
        manifest = json.loads((SCRIPTS / "tool_upload_manifest.json").read_bytes())
        with tempfile.TemporaryDirectory() as root:
            work = Path(os.path.realpath(root))
            (work / "tools").mkdir()
            self.run_script("tool_upload_prepare_v2.sh", work)
            target = work / "tools" / "scaleout_v2"
            for row in manifest["files"]:
                (target / (row["name"] + ".partial")).write_bytes(b"changed\n")
            done = self.run_script("tool_upload_finalize_v2.sh", work)
            self.assertNotEqual(done.returncode, 0)
            self.assertTrue((target / (manifest["files"][0]["name"] + ".partial")).exists())
            self.assertFalse((target / manifest["files"][0]["name"]).exists())

    def test_probe_runs_for_real_with_the_uploaded_tools_layout(self):
        with tempfile.TemporaryDirectory() as root:
            tools = Path(root) / "scaleout_v2"
            tools.mkdir()
            for name in ("formal_scaleout_remote_worker_v11.py", "scaleout_handshake_probe_v2.py"):
                shutil.copy2(str(runner.TOOLS / name), str(tools / name))
            worker_sha = sha(runner.TOOLS / "formal_scaleout_remote_worker_v11.py")
            done = subprocess.run(["/usr/bin/env", "-i", "PATH=/usr/bin:/bin", os.path.realpath(sys.executable),
                                   "-E", "-s", "-B", str(tools / "scaleout_handshake_probe_v2.py")],
                                  input=b"SKILLFORMER_GO\n", stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
            self.assertEqual(done.returncode, 0, done.stderr)
            first, rest = done.stdout.split(b"\n", 1)
            self.assertEqual(first, b"SKILLFORMER_READY " + worker_sha.encode("ascii"))
            value = json.loads(rest)
            self.assertIs(value["go_accepted"], True)
            self.assertIs(value["files_written"], False)
            done = subprocess.run(["/usr/bin/env", "-i", "PATH=/usr/bin:/bin", os.path.realpath(sys.executable),
                                   "-E", "-s", "-B", str(tools / "scaleout_handshake_probe_v2.py")],
                                  input=b"SKILLFORMER_NO\n", stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
            self.assertEqual(done.returncode, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
