"""Gate v8, the batch preparation tool and the batch runner, offline.

No server connection.  The state machine runs on a copy of the real policy with the driver's own
policy check applied to what the gate writes.  Bundles use real local reports and the real builder.
The control script runs in WSL against a temp tree.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import base64
import subprocess
import sys
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path
from unittest import mock

import formal_extraction_ledger_v2 as ledger_v2
import formal_scaleout_driver_v11 as driver
import prepare_scaleout_batch_v1 as prepare
import scaleout_batch_runner_v1 as runner
import scaleout_release_check_v2 as release
import update_execution_policy_gate_v8 as gate
from test_formal_scaleout_batch_builder_v2 import CALIBRATION, NOW, Bundle


REAL_POLICY = Path(__file__).resolve().parents[1] / "config" / "execution_policy.json"
BATCH = "calib01"
ENTRY = "scaleout_batch_" + BATCH


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class GateCase:
    def __init__(self, root, plan_sha="a" * 64, role="D0"):
        self.root = Path(root).resolve()
        self.batches = self.root / "batches"
        (self.batches / BATCH).mkdir(parents=True)
        self.policy = self.root / "execution_policy.json"
        self.policy.write_bytes(REAL_POLICY.read_bytes())
        self.count = 0
        self.plan_sha, self.role = plan_sha, role
        self.request = "b" * 64
        init = self.root / "init.json"
        init.write_bytes(gate.canonical(self.init_value()))
        self.call("init", "--init-json", str(init), "--expected-before-sha256", sha(self.policy))

    def init_value(self):
        return {"schema": "skillformer_scaleout_batch_init_v1", "batch_id": BATCH, "approved_gate_sha256": sha(gate.__file__),
                "approved_runner_sha256": sha(runner.__file__), "approved_plan_sha256": self.plan_sha,
                "approved_driver_sha256": sha(driver.__file__), "approved_ledger_v2_sha256": sha(ledger_v2.__file__),
                "approved_role": self.role, "approved_upload_manifest_sha256": "c" * 64, "request_document_sha256": self.request}

    def call(self, mode, *args):
        self.count += 1
        audit = self.root / ("audit_%d.json" % self.count)
        with mock.patch.object(gate, "BATCHES_ROOT", self.batches):
            code = gate.run(["--mode", mode, "--entry", ENTRY, "--policy", str(self.policy), "--audit", str(audit)] + list(args))
        self.last_audit = audit
        return code

    def approval(self, action, **changes):
        path = self.root / ("approval_%s_%d.json" % (action, self.count))
        value = {"schema": gate.APPROVAL_SCHEMA, "batch_id": BATCH, "action": action, "attempt_number": 1,
                 "user_approval_verbatim": "approved", "other_mainline_hold_until_release_verbatim": "held",
                 "other_mainline_server_action_running_user_confirmed": False,
                 "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": gate.QUIET_WINDOW_MINUTES[action],
                 "request_document_sha256": self.request, "runner_sha256": sha(runner.__file__), "plan_sha256": self.plan_sha,
                 "review_response_sha256": "9" * 64, "review_status": "PASS"}
        value.update(changes)
        path.write_bytes(gate.canonical(value))
        return path

    def open(self, action, **changes):
        code = self.call("open", "--approval-json", str(self.approval(action, **changes)), "--expected-before-sha256", sha(self.policy))
        self.opened = self.last_audit
        return code

    def close(self, started):
        return self.call("close", "--open-audit", str(self.opened), "--execution-started", started)

    def entry(self):
        return json.loads(self.policy.read_bytes())[ENTRY]

    def directory(self, action):
        return self.batches / BATCH / (gate.RECORD_PREFIX[action] + "1")

    def record(self, action, result="PASS", status=None, summary=None):
        directory = self.directory(action)
        name = gate.SUMMARY_NAME[action]
        status = status or gate.SUCCESS_STATUS[action]
        value = {"schema": gate.SUMMARY_SCHEMA[action], "status": status}
        if action == "batch-extract":
            value.update(plan_sha256=self.plan_sha, role=self.role)
        value.update(summary or {})
        (directory / name).write_bytes(gate.canonical(value))
        report = self.root / "report.md"
        report.write_text("ok", encoding="utf-8")
        return self.call("record-result", "--action", action, "--attempt-number", "1", "--result", result,
                         "--summary-status", status, "--summary-sha256", sha(directory / name),
                         "--acceptance-report", str(report), "--review-response", str(report),
                         "--review-response-sha256", sha(report), "--expected-before-sha256", sha(self.policy))

    def pass_control(self):
        self.open("control-upload")
        self.directory("control-upload").mkdir()
        self.close("yes")
        self.record("control-upload")


class GateV8Tests(unittest.TestCase):
    def test_init_is_locked_and_keeps_every_other_entry(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            before, after = json.loads(REAL_POLICY.read_bytes()), json.loads(case.policy.read_bytes())
            self.assertEqual({key: after[key] for key in before}, before)
            self.assertEqual(list(after)[-1], ENTRY)
            self.assertFalse(gate.true_switches(case.entry()))
            self.assertIs(case.entry()["execution_forbidden"], True)

    def test_control_upload_cannot_read_data_or_run_the_driver(self):
        switches = gate.ACTION_TRUE_SWITCHES["control-upload"]
        for name in ("real_data_read_authorized", "formal_extraction_authorized", "batch_driver_execution_authorized"):
            self.assertNotIn(name, switches)
        for action in gate.ACTION_ORDER:
            self.assertEqual(gate.ACTION_TRUE_SWITCHES[action], frozenset(runner.ACTION_TRUE_SWITCHES[action]))
            self.assertEqual(gate.RECORD_PREFIX[action], runner.RECORD_PREFIX[action])
        for name in ("B_access_authorized", "mini_read_authorized", "gpu_authorized", "loader_execution_authorized",
                     "automatic_retry_authorized", "automatic_cleanup_authorized"):
            self.assertFalse(any(name in row for row in gate.ACTION_TRUE_SWITCHES.values()))

    def test_gate_and_runner_share_the_batches_root(self):
        self.assertEqual(gate.BATCHES_ROOT, runner.BATCHES_ROOT)
        self.assertEqual(gate.BATCHES_ROOT, prepare.BATCHES_ROOT)

    def test_policy_the_gate_opens_passes_the_drivers_own_check(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            case.pass_control()
            case.open("batch-extract")
            entry = driver.validate_policy(str(case.policy), sha(case.policy), ENTRY, case.plan_sha, "D0")
            self.assertIs(entry["real_data_read_authorized"], True)

    def test_driver_refuses_the_policy_while_only_the_control_upload_is_open(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            case.open("control-upload")
            with self.assertRaisesRegex(driver.Refused, "switch is closed"):
                driver.validate_policy(str(case.policy), sha(case.policy), ENTRY, case.plan_sha, "D0")

    def test_closed_policy_is_refused_by_the_driver(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            with self.assertRaisesRegex(driver.Refused, "switch is closed"):
                driver.validate_policy(str(case.policy), sha(case.policy), ENTRY, case.plan_sha, "D0")

    def test_extraction_needs_a_passed_control_upload(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            with self.assertRaisesRegex(gate.Refused, "uploaded control files"):
                case.open("batch-extract")

    def refused_open(self, action, message, **changes):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            with self.assertRaisesRegex(gate.Refused, message):
                case.open(action, **changes)
            self.assertFalse(gate.true_switches(case.entry()))

    def test_hold_confirmation_is_required(self):
        self.refused_open("control-upload", "hold confirmation is empty", other_mainline_hold_until_release_verbatim=" ")

    def test_window_differs_by_action(self):
        self.refused_open("control-upload", "quiet-window", other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed=19)
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            case.pass_control()
            with self.assertRaisesRegex(gate.Refused, "quiet-window"):
                case.open("batch-extract", other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed=59)
            self.assertEqual(case.open("batch-extract"), 0)

    def test_wrong_bindings_are_refused(self):
        for change, message in (({"plan_sha256": "0" * 64}, "plan differs"), ({"batch_id": "other"}, "another batch"),
                                ({"runner_sha256": "0" * 64}, "runner differs"), ({"request_document_sha256": "0" * 64}, "request document"),
                                ({"review_status": "BLOCK"}, "review PASS"), ({"attempt_number": 2}, "exactly one attempt"),
                                ({"other_mainline_server_action_running_user_confirmed": True}, "running confirmation")):
            self.refused_open("control-upload", message, **change)

    def test_an_action_never_runs_twice_even_after_failing(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            case.open("control-upload")
            case.directory("control-upload").mkdir()
            case.close("yes")
            case.record("control-upload", "FAILED", "CONTROL_UPLOAD_FAILED_PARTIAL_PRESERVED_NO_RETRY")
            with self.assertRaisesRegex(gate.Refused, "exactly one attempt"):
                case.open("control-upload")
            with self.assertRaisesRegex(gate.Refused, "exactly one attempt"):
                case.open("control-upload", attempt_number=2)
            with self.assertRaisesRegex(gate.Refused, "uploaded control files"):
                case.open("batch-extract")

    def test_not_run_can_be_reopened_but_a_record_cannot_be_called_not_run(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            case.open("control-upload")
            self.assertEqual(case.close("no"), 0)
            self.assertEqual(case.open("control-upload"), 0)
            case.directory("control-upload").mkdir()
            with self.assertRaisesRegex(gate.Refused, "after a record appeared"):
                case.close("no")

    def test_failed_batch_cannot_be_recorded_as_pass(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            case.pass_control()
            case.open("batch-extract")
            case.directory("batch-extract").mkdir()
            case.close("yes")
            with self.assertRaisesRegex(gate.Refused, "fixed success status"):
                case.record("batch-extract", "PASS", "STOPPED_PARENT_FAILURE")

    def test_summary_of_another_plan_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            case.pass_control()
            case.open("batch-extract")
            case.directory("batch-extract").mkdir()
            case.close("yes")
            with self.assertRaisesRegex(gate.Refused, "another plan"):
                case.record("batch-extract", summary={"plan_sha256": "0" * 64})

    def test_role_b_entry_cannot_be_initialized(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            init = case.root / "init_b.json"
            init.write_bytes(gate.canonical(dict(case.init_value(), approved_role="B")))
            policy = case.root / "fresh.json"
            policy.write_bytes(REAL_POLICY.read_bytes())
            with mock.patch.object(gate, "BATCHES_ROOT", case.batches), self.assertRaisesRegex(gate.Refused, "init record differs"):
                gate.run(["--mode", "init", "--entry", ENTRY, "--policy", str(policy), "--audit", str(case.root / "a.json"),
                          "--init-json", str(init), "--expected-before-sha256", sha(policy)])

    def test_entry_name_must_match_the_init_record(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            policy = case.root / "fresh.json"
            policy.write_bytes(REAL_POLICY.read_bytes())
            with mock.patch.object(gate, "BATCHES_ROOT", case.batches), self.assertRaisesRegex(gate.Refused, "init record differs"):
                gate.run(["--mode", "init", "--entry", "scaleout_batch_other", "--policy", str(policy), "--audit", str(case.root / "a.json"),
                          "--init-json", str(case.root / "init.json"), "--expected-before-sha256", sha(policy)])

    def test_audit_is_written_before_the_policy_opens(self):
        with tempfile.TemporaryDirectory() as root:
            case = GateCase(root)
            before = case.policy.read_bytes()
            with mock.patch.object(gate, "write_audit", side_effect=OSError("disk full")):
                with self.assertRaisesRegex(OSError, "disk full"):
                    case.open("control-upload")
            self.assertEqual(case.policy.read_bytes(), before)


class PrepareTests(unittest.TestCase):
    def spec(self, bundle, role="D0", parents=None, **changes):
        value = {"schema": "skillformer_scaleout_batch_request_spec_v1", "batch_id": BATCH, "role": role,
                 "parents": parents or [CALIBRATION[0][1]], "clock_offset_measurement": bundle.clock,
                 "true_start_deadline_utc": (NOW + timedelta(hours=8)).isoformat(),
                 "true_next_mainline_action_utc": (NOW + timedelta(hours=12)).isoformat(),
                 "mainline_time_clock_basis": "local", "policy_expires_at": "2026-12-31T23:00:00+08:00"}
        value.update(changes)
        return value

    def prepared(self, root, **changes):
        bundle = Bundle(root)
        batches = bundle.work / "batches"
        batches.mkdir()
        return bundle, batches, prepare.prepare(self.spec(bundle, **changes), bundle.sources, root=batches, created_at=NOW.isoformat())

    def test_prepare_builds_the_bundle_script_and_manifest_for_one_batch(self):
        with tempfile.TemporaryDirectory() as root:
            bundle, batches, result = self.prepared(root)
            batch_dir = batches / BATCH
            plan = json.loads((batch_dir / "bundle" / "plan.json").read_bytes())
            self.assertEqual(plan["role"], "D0")
            self.assertEqual(result["plan"]["sha256"], sha(batch_dir / "bundle" / "plan.json"))
            manifest = json.loads((batch_dir / "control_upload_manifest.json").read_bytes())
            self.assertEqual(manifest["script_sha256"], sha(batch_dir / "control_upload.sh"))
            self.assertEqual(len(manifest["files"]), 3)
            self.assertEqual(plan["jobs"][0]["worker_request"]["path"], [row["remote"] for row in manifest["files"] if row["remote"].endswith("worker_request.json")][0])
            self.assertEqual(result["jobs"], 1)

    def test_upload_script_carries_exactly_the_files_and_no_other_project_path_in_its_commands(self):
        with tempfile.TemporaryDirectory() as root:
            bundle, batches, result = self.prepared(root)
            batch_dir = batches / BATCH
            manifest = json.loads((batch_dir / "control_upload_manifest.json").read_bytes())
            text = (batch_dir / "control_upload.sh").read_text(encoding="ascii")
            rows = re.findall(r"^receive_one (\S+) (\S+) <<'SKILLFORMER_END_OF_FILE'\n(.*?)^SKILLFORMER_END_OF_FILE$", text, re.M | re.S)
            self.assertEqual([(a, b) for a, b, _ in rows], [(row["remote"], row["sha256"]) for row in manifest["files"]])
            for _, value, body in rows:
                self.assertEqual(hashlib.sha256(base64.b64decode(body)).hexdigest(), value)
            self.assertNotIn("unitraj", re.sub(r"<<'SKILLFORMER_END_OF_FILE'\n.*?^SKILLFORMER_END_OF_FILE$", "", text, flags=re.M | re.S))

    def test_second_batch_of_a_role_uses_the_same_ledger_and_the_batch_id_cannot_repeat(self):
        with tempfile.TemporaryDirectory() as root:
            bundle, batches, first = self.prepared(root)
            second = prepare.prepare(self.spec(bundle, batch_id="calib02", parents=[CALIBRATION[3][1]]), bundle.sources, root=batches, created_at=NOW.isoformat())
            self.assertEqual(first["role_ledger"], second["role_ledger"])
            with self.assertRaises(FileExistsError):
                prepare.prepare(self.spec(bundle), bundle.sources, root=batches, created_at=NOW.isoformat())

    def test_newest_ledger_revision_is_used(self):
        with tempfile.TemporaryDirectory() as root:
            bundle, batches, first = self.prepared(root)
            directory = Path(first["role_ledger"]["path"]).parent
            value = json.loads(Path(first["role_ledger"]["path"]).read_bytes())
            self.assertEqual(value["revision"], 0)
            newer = directory / "ledger_revision_000001.json"
            newer.write_bytes(Path(first["role_ledger"]["path"]).read_bytes())
            self.assertEqual(prepare.latest_ledger(bundle.sources, "D0", batches / "ledgers", NOW.isoformat())["path"], str(newer))

    def test_every_role_prepares_and_b_does_not(self):
        with tempfile.TemporaryDirectory() as root:
            bundle = Bundle(root)
            batches = bundle.work / "batches"
            batches.mkdir()
            for index, (role, parent) in enumerate((("V0", CALIBRATION[1][1]), ("A", CALIBRATION[5][1]))):
                result = prepare.prepare(self.spec(bundle, role=role, parents=[parent], batch_id="c%d" % index), bundle.sources, root=batches, created_at=NOW.isoformat())
                self.assertEqual(result["jobs"], 1)
            with self.assertRaises(ValueError):
                prepare.prepare(self.spec(bundle, role="B", batch_id="cb"), bundle.sources, root=batches, created_at=NOW.isoformat())

    def test_file_changed_after_the_build_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            data = Path(root) / "x"
            data.write_bytes(b"x")
            row = {"local": str(data), "sha256": "0" * 64, "remote": "/w/requests/b/p/x.json"}
            with self.assertRaisesRegex(prepare.Refused, "upload file SHA differs"):
                prepare.upload_script("b", [row], "/w")

    def test_bad_batch_id_or_role_creates_nothing(self):
        with tempfile.TemporaryDirectory() as root:
            bundle = Bundle(root)
            batches = bundle.work / "batches" / "inner"
            batches.mkdir(parents=True)
            for change in ({"batch_id": "../outside"}, {"batch_id": "A/b"}, {"role": "B"}):
                with self.subTest(change=change), self.assertRaises(prepare.Refused):
                    prepare.prepare(self.spec(bundle, **change), bundle.sources, root=batches, created_at=NOW.isoformat())
            self.assertEqual(list(batches.iterdir()), [])
            self.assertEqual([item.name for item in batches.parent.iterdir()], ["inner"])

    def test_unsafe_upload_path_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            data = Path(root) / "x"
            data.write_bytes(b"x")
            row = {"local": str(data), "sha256": sha(data)}
            for remote in ("/w/requests/other/p/x.json", "/w/requests/b/../p/x.json", "/w/requests/b/x.json", "/w/requests/b/p/a b.json"):
                with self.subTest(remote=remote), self.assertRaises(prepare.Refused):
                    prepare.upload_script("b", [dict(row, remote=remote)], "/w")


class FakeTransport:
    HOST = "synthetic-host"

    def __init__(self, child):
        self.child, self.commands = child, []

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


class RunnerTests(unittest.TestCase):
    SERVER = ("import re,sys\ntext=sys.stdin.buffer.read().decode('ascii')\n"
              "rows=re.findall(r'^receive_one (\\S+) (\\S+) <<',text,re.M)\nskip=%d\n"
              "for name,value in rows[skip:]:\n    print('FINAL %%s %%s mode=400 nlink=1'%%(name,value))\nsys.exit(%d)\n")

    def case(self, root, action="control-upload"):
        case = GateCase(root)
        batch_dir = case.batches / BATCH
        script = batch_dir / "control_upload.sh"
        rows = [("/w/requests/%s/p/%s" % (BATCH, name), "%x" % (index + 1) * 64) for index, name in enumerate(("a.json", "b.json"))]
        script.write_text("".join("receive_one %s %s <<'E'\nE\n" % row for row in rows), encoding="ascii")
        manifest = batch_dir / "control_upload_manifest.json"
        manifest.write_bytes(driver.canonical({"schema": "x", "batch_id": BATCH, "script_sha256": sha(script),
                                               "plan": {"path": "p", "sha256": case.plan_sha},
                                               "files": [{"remote": a, "sha256": b} for a, b in rows]}))
        init = case.root / "init2.json"
        fresh = case.root / "policy2.json"
        fresh.write_bytes(REAL_POLICY.read_bytes())
        init.write_bytes(gate.canonical(dict(case.init_value(), approved_upload_manifest_sha256=sha(manifest))))
        case.policy = fresh
        case.call("init", "--init-json", str(init), "--expected-before-sha256", sha(fresh))
        return case

    def light(self):
        return runner.load_light()

    def run_upload(self, root, skip=0, exit_code=0, noise=""):
        case = self.case(root)
        case.open("control-upload")
        server = case.root / "server.py"
        server.write_text(noise + self.SERVER % (skip, exit_code), encoding="utf-8")
        transport = FakeTransport([sys.executable, "-I", "-B", str(server)])
        with mock.patch.object(runner, "POLICY", case.policy), mock.patch.object(runner, "BATCHES_ROOT", case.batches):
            try:
                code = runner.control_upload(BATCH, self.light(), transport)
            except runner.Refused as exc:
                code = str(exc)
        record = case.batches / BATCH / "CONTROL_UPLOAD_ATTEMPT1"
        return code, json.loads((record / "SUMMARY.json").read_bytes()), transport, case, record

    def test_control_upload_uses_one_connection_with_a_remote_limit(self):
        with tempfile.TemporaryDirectory() as root:
            code, summary, transport, case, record = self.run_upload(root)
            self.assertEqual(code, 0, summary)
            self.assertEqual(summary["status"], gate.SUCCESS_STATUS["control-upload"])
            self.assertEqual(summary["schema"], gate.SUMMARY_SCHEMA["control-upload"])
            self.assertEqual(len(transport.commands), 1)
            self.assertIn("/usr/bin/timeout -k 5 60 ", transport.commands[0])
            self.assertNotIn("unitraj", transport.commands[0])
            self.assertTrue((record / "001_control_upload.outcome.json").is_file())
            self.assertEqual(case.close("yes"), 0)
            self.assertEqual(case.record("control-upload", summary=summary), 0)

    def test_missing_readback_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            code, summary, _, _, _ = self.run_upload(root, skip=1)
            self.assertIn("does not prove", code)
            self.assertEqual(summary["status"], "CONTROL_UPLOAD_RETURNED_PENDING_LOCAL_VALIDATION")

    def test_nonempty_stderr_is_a_failure_even_with_a_full_readback(self):
        with tempfile.TemporaryDirectory() as root:
            code, summary, _, _, _ = self.run_upload(root, noise="import sys\nsys.stderr.write('warning')\n")
            self.assertEqual(code, 2)
            self.assertEqual(summary["status"], "CONTROL_UPLOAD_STDERR_NOT_EMPTY_NO_RETRY")
            self.assertEqual(summary["result"], None)

    def test_nonzero_is_a_failure(self):
        with tempfile.TemporaryDirectory() as root:
            code, summary, _, _, _ = self.run_upload(root, exit_code=3)
            self.assertEqual(code, 2)
            self.assertEqual(summary["status"], "CONTROL_UPLOAD_FAILED_PARTIAL_PRESERVED_NO_RETRY")

    def test_transport_error_leaves_a_failed_summary_with_the_reason(self):
        with tempfile.TemporaryDirectory() as root:
            case = self.case(root)
            case.open("control-upload")
            light = self.light()
            with mock.patch.object(runner, "POLICY", case.policy), mock.patch.object(runner, "BATCHES_ROOT", case.batches), \
                    mock.patch.object(light, "run_step", side_effect=OSError("cannot create the output file")):
                self.assertEqual(runner.control_upload(BATCH, light, FakeTransport(["unused"])), 2)
            summary = json.loads((case.batches / BATCH / "CONTROL_UPLOAD_ATTEMPT1" / "SUMMARY.json").read_bytes())
            self.assertIn("CONTROL_UPLOAD_ERROR_NO_RETRY", summary["status"])
            self.assertIn("cannot create the output file", summary["status"])

    def test_closed_or_other_action_refuses_before_any_connection(self):
        with tempfile.TemporaryDirectory() as root:
            case = self.case(root)
            with mock.patch.object(runner, "POLICY", case.policy), mock.patch.object(runner, "BATCHES_ROOT", case.batches):
                with self.assertRaisesRegex(runner.Refused, "not open"):
                    runner.control_upload(BATCH, self.light(), FakeTransport(["unused"]))
                with self.assertRaisesRegex(runner.Refused, "not open"):
                    runner.batch_extract(BATCH)

    def test_upload_refuses_changed_script_or_manifest(self):
        with tempfile.TemporaryDirectory() as root:
            case = self.case(root)
            case.open("control-upload")
            transport = FakeTransport(["unused"])
            script = case.batches / BATCH / "control_upload.sh"
            original = script.read_bytes()
            script.write_bytes(original + b"# changed\n")
            with mock.patch.object(runner, "POLICY", case.policy), mock.patch.object(runner, "BATCHES_ROOT", case.batches):
                with self.assertRaisesRegex(runner.Refused, "differs from the manifest"):
                    runner.control_upload(BATCH, self.light(), transport)
                script.write_bytes(original)
                manifest = case.batches / BATCH / "control_upload_manifest.json"
                manifest.write_bytes(manifest.read_bytes() + b" ")
                with self.assertRaisesRegex(runner.Refused, "manifest is not approved"):
                    runner.control_upload(BATCH, self.light(), transport)
            self.assertEqual(transport.commands, [])

    def test_runner_hands_the_approved_plan_and_the_live_policy_sha_to_the_driver(self):
        with tempfile.TemporaryDirectory() as root:
            case = self.case(root)
            case.open("control-upload")
            case.directory("control-upload").mkdir()
            case.close("yes")
            case.record("control-upload")
            case.open("batch-extract")
            seen = {}

            def fake_run(plan, plan_sha, policy, policy_sha, entry, output):
                seen.update(plan=plan, plan_sha=plan_sha, policy=policy, policy_sha=policy_sha, entry=entry, output=output)
                return {"status": "STOPPED_PARENT_FAILURE", "accepted_parents": [], "unclosed_running_parent": None, "reason": "x"}

            with mock.patch.object(runner, "POLICY", case.policy), mock.patch.object(runner, "BATCHES_ROOT", case.batches), \
                    mock.patch.object(driver, "run_batch", side_effect=fake_run):
                self.assertEqual(runner.batch_extract(BATCH), 2)
            self.assertEqual(seen["plan_sha"], case.plan_sha)
            self.assertEqual(seen["policy_sha"], sha(case.policy))
            self.assertEqual(seen["entry"], ENTRY)
            self.assertTrue(seen["output"].endswith("BATCH_EXTRACT_ATTEMPT1"))
            self.assertEqual(Path(seen["output"]), case.directory("batch-extract"))

    def test_changed_driver_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            case = self.case(root)
            case.open("control-upload")
            case.directory("control-upload").mkdir()
            case.close("yes")
            case.record("control-upload")
            case.open("batch-extract")
            real = runner.sha256_file

            def changed(path):
                return "0" * 64 if Path(path).name == "formal_scaleout_driver_v11.py" else real(path)

            with mock.patch.object(runner, "POLICY", case.policy), mock.patch.object(runner, "BATCHES_ROOT", case.batches), \
                    mock.patch.object(runner, "sha256_file", side_effect=changed):
                with self.assertRaisesRegex(runner.Refused, "driver bytes"):
                    runner.batch_extract(BATCH)


@unittest.skipUnless(sys.platform.startswith("linux"), "the control script runs on Linux")
class ControlScriptTests(unittest.TestCase):
    def run_script(self, script, work):
        return subprocess.run(["/usr/bin/env", "-i", "PATH=/usr/bin:/bin", "HOME=" + str(work), "LANG=C.UTF-8",
                               "/bin/bash", "--noprofile", "--norc", "-s"], input=script, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, timeout=120)

    def rows(self, root):
        rows = []
        for index, name in enumerate(("extraction_request.json", "control_policy.json", "worker_request.json")):
            path = Path(root) / name
            path.write_bytes(("{\"n\": %d}\n" % index).encode("ascii"))
            rows.append({"local": str(path), "sha256": sha(path)})
        return rows

    def setup_case(self, root):
        work = Path(os.path.realpath(root)) / "work"
        (work / "requests").mkdir(parents=True)
        rows = [dict(row, remote="%s/requests/b1/2021.08.25.18.10.09_veh-28/%s" % (work, Path(row["local"]).name)) for row in self.rows(root)]
        return work, rows

    def test_script_installs_read_only_files_and_refuses_a_second_run(self):
        with tempfile.TemporaryDirectory() as root:
            work, rows = self.setup_case(root)
            script = prepare.upload_script("b1", rows, str(work))
            done = self.run_script(script, work)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual(done.stderr, b"")
            for row in rows:
                self.assertIn(("FINAL %s %s mode=400 nlink=1" % (row["remote"], row["sha256"])).encode(), done.stdout)
                self.assertEqual(sha(row["remote"]), row["sha256"])
                self.assertEqual(oct(os.stat(row["remote"]).st_mode & 0o777), "0o400")
            self.assertIn(b"CONTROL_UPLOAD_COMPLETE files=3", done.stdout)
            self.assertNotEqual(self.run_script(script, work).returncode, 0)

    def test_script_cut_off_installs_nothing_unverified(self):
        with tempfile.TemporaryDirectory() as root:
            work, rows = self.setup_case(root)
            script = prepare.upload_script("b1", rows, str(work))
            marker = b"<<'SKILLFORMER_END_OF_FILE'\n"
            done = self.run_script(script[:script.rindex(marker) + len(marker) + 4], work)
            self.assertNotEqual(done.returncode, 0)
            self.assertNotIn(b"CONTROL_UPLOAD_COMPLETE", done.stdout)
            self.assertFalse(os.path.exists(rows[-1]["remote"]))

    def test_script_refuses_a_changed_file(self):
        with tempfile.TemporaryDirectory() as root:
            work, rows = self.setup_case(root)
            changed = prepare.upload_script("b1", [dict(rows[0], sha256=rows[0]["sha256"])], str(work))
            changed = changed.replace(rows[0]["sha256"].encode(), b"0" * 64)
            done = self.run_script(changed, work)
            self.assertNotEqual(done.returncode, 0)
            self.assertFalse(os.path.exists(rows[0]["remote"]))
            self.assertTrue(os.path.exists(rows[0]["remote"] + ".partial"))


class ReleaseCheckTests(unittest.TestCase):
    def output(self, sshd="  500   490       1 sshd\n", files="", args="  600 sh -c echo SELF=600 skillformer_obs_boundary_v1\n  602 grep -F skillformer_obs_boundary_v1\n"):
        return ("SELF=600\nSELFPARENT=500\nBEGIN_SSHD\n%sBEGIN_FILES\n%sBEGIN_ARGS\n%sEND_QUERY\n" % (sshd, files, args))

    def test_the_tool_has_no_release_result(self):
        self.assertFalse(hasattr(release, "RELEASE"))
        self.assertEqual(release.judge(self.output()), (release.NOTHING_FOUND, []))
        self.assertIn("NOT_A_RELEASE", release.NOTHING_FOUND)

    def test_exit_status_is_never_success_and_the_message_says_so(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "out.txt"
            path.write_text(self.output(), encoding="utf-8")
            with mock.patch("builtins.print") as printed:
                self.assertNotEqual(release.main([str(path)]), 0)
            self.assertTrue(any("does not lift the hold" in str(row) for row in printed.call_args_list))

    def test_failed_ps_with_every_marker_present_is_not_a_release(self):
        # Review 129's counterexample: the later checks failed, and the sections are simply empty.
        result, _ = release.judge("SELF=600\nSELFPARENT=500\nBEGIN_SSHD\n500 490 1 sshd\nBEGIN_FILES\nBEGIN_ARGS\nEND_QUERY\n")
        self.assertEqual(result, release.NOTHING_FOUND)
        self.assertIn("NOT_A_RELEASE", result)

    def test_old_sshd_is_found_even_with_no_path_of_this_project_anywhere(self):
        result, details = release.judge(self.output(sshd="  500   490       1 sshd\n  444   430     900 sshd\n"))
        self.assertEqual(result, release.RESIDUE_FOUND)
        self.assertIn("another sshd", details[0])

    def test_extraction_left_running_is_found_through_its_open_files(self):
        result, details = release.judge(self.output(files="lrwx------ 1 thsxw users 64 /proc/700/fd/1 -> /mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/b/p/stdout.bin\n"))
        self.assertEqual(result, release.RESIDUE_FOUND)
        self.assertIn("holds a path", details[0])

    def test_process_naming_this_tree_is_found(self):
        result, _ = release.judge(self.output(args="  600 sh -c x\n  701 /mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/bin/python worker\n"))
        self.assertEqual(result, release.RESIDUE_FOUND)

    def test_own_sshd_missing_or_unreadable_row_is_incomplete(self):
        self.assertEqual(release.judge(self.output(sshd=""))[0], release.INCOMPLETE)
        self.assertEqual(release.judge(self.output(sshd="  500   490       1 sshd\\ngarbage\\n".replace("\\n", "\n")))[0], release.INCOMPLETE)
        self.assertEqual(release.judge(self.output(args="garbage\n"))[0], release.INCOMPLETE)

    def test_incomplete_output_is_reported(self):
        full = self.output()
        for cut in ("END_QUERY\n", "BEGIN_FILES\n", "SELF=600\n", "SELFPARENT=500\n"):
            self.assertEqual(release.judge(full.replace(cut, ""))[0], release.INCOMPLETE, cut)
        self.assertEqual(release.judge("")[0], release.INCOMPLETE)

    def test_query_names_no_other_project_path_and_writes_nothing(self):
        self.assertNotIn("unitraj", release.QUERY)
        self.assertNotIn(">", release.QUERY.replace("2>/dev/null", ""))
        self.assertIsNone(re.search(r"\b(rm|kill|pkill|mv|cp|chmod|mkdir|touch|tee)\b", release.QUERY))

    @unittest.skipUnless(sys.platform.startswith("linux"), "the query runs on Linux")
    def test_query_runs_in_a_real_shell_and_its_output_parses(self):
        done = subprocess.run(["/bin/sh", "-c", release.QUERY.replace("-u thsxw", "-u " + str(os.getuid()))],
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
        text = done.stdout.decode()
        for mark in ("BEGIN_SSHD", "BEGIN_FILES", "BEGIN_ARGS", "END_QUERY"):
            self.assertIn(mark + "\n", text)
        result, details = release.judge(text)
        # No sshd of this run is its parent, so the list cannot be trusted.
        self.assertIn(result, (release.INCOMPLETE, release.RESIDUE_FOUND))
        self.assertTrue(any("own sshd" in row for row in details), details)


@unittest.skipUnless(sys.platform == "win32", "the sources file holds this machine's Windows paths")
class RealSourcesTests(unittest.TestCase):
    SOURCES = gate.BATCHES_ROOT / "batch_sources_v1.json"

    def test_real_sources_are_consistent_with_the_accepted_reports_and_uploaded_tools(self):
        if not self.SOURCES.is_file():
            self.skipTest("the real sources file is not present")
        sources = json.loads(self.SOURCES.read_bytes())
        prepare.builder.validate_sources(sources)
        for name in ("parents_csv", "freeze", "contract", "stat_report", "template_request", "template_policy"):
            self.assertEqual(sha(sources[name]["path"]), sources[name]["sha256"], name)
        for pin in sources["map_reports"].values():
            self.assertEqual(sha(pin["path"]), pin["sha256"])
        tools = runner.TOOLS
        for name, filename in (("worker", "formal_scaleout_remote_worker_v11.py"), ("supervisor", "proc_io_supervisor_v9.py"),
                               ("receipt", "formal_parent_receipt_v3.py"), ("extractor", "formal_data_extract_v5.py")):
            self.assertEqual(sources["remote_tools"][name]["sha256"], sha(tools / filename), name)
        self.assertTrue(sources["remote_tools"]["worker"]["path"].endswith("/tools/scaleout_v2/formal_scaleout_remote_worker_v11.py"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
