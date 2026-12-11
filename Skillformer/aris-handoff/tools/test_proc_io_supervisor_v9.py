import json
import os
import signal
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

import proc_io_supervisor_v9 as target


@unittest.skipUnless(sys.platform.startswith("linux") and hasattr(os, "waitid"), "Linux waitid/wait4 required")
class SupervisorV7Tests(unittest.TestCase):
    def run_case(self, root, code, poll=0.02, residual=0.3, output_limit=64 * 1024 * 1024):
        work = os.path.realpath(root)
        output = os.path.join(work, "output")
        record = os.path.join(work, "receipt.json")
        result = target.supervise([sys.executable, "-I", "-B", "-c", code], record, output, work,
                                  1024, 1024, output_limit, poll_seconds=poll, term_grace_seconds=0.2,
                                  residual_grace_seconds=residual, kill_grace_seconds=0.5)
        report = json.loads(Path(record).read_text(encoding="utf-8"))
        return result, report, output

    def test_success_uses_final_waitid_proc_io_wait4_record(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            code = ("import pathlib; p=pathlib.Path(%r); p.mkdir(); "
                    "(p/'x').write_bytes(b'x'*4096)" % output)
            result, report, _ = self.run_case(root, code)
            self.assertEqual(result, 0, report)
            self.assertEqual(report["status"], "completed")
            self.assertTrue(report["final_measurement_complete"])
            self.assertEqual(len(report["final_records"]), 1)
            self.assertIn("waitid_WNOWAIT", report["final_records"][0]["final_measurement"])
            self.assertIsInstance(report["final_records"][0]["wait4"]["ru_inblock"], int)
            self.assertIsNone(report["early_stop_trigger"])
            self.assertTrue(report["group_clear"])
            self.assertTrue(report["killpg_pid_reuse_risk_disclosed"])
            self.assertTrue(report["pid_max"] is None or
                            isinstance(report["pid_max"], int))

    def test_exit_tail_output_limit_is_caught_by_final_not_polling(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            code = ("import pathlib; p=pathlib.Path(%r); p.mkdir(); "
                    "(p/'x').write_bytes(b'x'*(2*1024*1024))" % output)
            result, report, _ = self.run_case(root, code, poll=0.5, output_limit=1024 * 1024)
            self.assertEqual(result, 3, report)
            self.assertEqual(report["final_limit_trigger"]["kind"], "output_bytes")
            self.assertIsNone(report["early_stop_trigger"])
            self.assertTrue(report["final_measurement_complete"])

    def test_exit_tail_rchar_limit_is_caught_by_final_not_polling(self):
        with tempfile.TemporaryDirectory() as root:
            source = os.path.join(root, "source.bin")
            Path(source).write_bytes(b"x" * (2 * 1024 * 1024))
            output = os.path.join(root, "output")
            code = ("import pathlib; pathlib.Path(%r).mkdir(); "
                    "open(%r, 'rb').read()" % (output, source))
            small_limits = {"read_bytes": 1 << 60, "rchar": 1024 * 1024,
                            "output_bytes": 1 << 60}
            with mock.patch.object(target, "derived_limits", return_value=small_limits):
                result, report, _ = self.run_case(root, code, poll=0.5)
            self.assertEqual(result, 3, report)
            self.assertEqual(report["final_limit_trigger"]["kind"], "rchar")
            self.assertIsNone(report["early_stop_trigger"])
            self.assertTrue(report["final_measurement_complete"])

    def test_first_sample_failure_kills_with_bounded_wait_and_writes_receipt(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            ready = os.path.join(root, "child_ready")
            code = ("import pathlib,signal,time; pathlib.Path(%r).mkdir(); "
                    "signal.signal(signal.SIGTERM,signal.SIG_IGN); pathlib.Path(%r).touch(); "
                    "time.sleep(30)" % (output, ready))

            def fail_after_child_installs_handler(*_args, **_kwargs):
                deadline = time.monotonic() + 2.0
                while time.monotonic() < deadline:
                    if os.path.exists(ready):
                        raise target.Refused("synthetic first sample failure")
                    time.sleep(0.01)
                raise target.Refused("child readiness timeout before synthetic first sample failure")

            started = time.monotonic()
            with mock.patch.object(target, "sample_group", side_effect=fail_after_child_installs_handler):
                result, report, _ = self.run_case(root, code)
            self.assertLess(time.monotonic() - started, 3.0)
            self.assertEqual(result, 4, report)
            self.assertEqual(report["status"], "supervisor_error")
            self.assertIn("synthetic first sample failure", report["monitor_error"])
            signals = [row["signal"] for row in report["termination_actions"]]
            self.assertIn("SIGTERM", signals)
            self.assertIn("SIGKILL", signals)
            self.assertTrue(report["final_records"])

    def test_unavailable_final_proc_accounting_fails_closed_with_receipt(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            code = ("import pathlib; pathlib.Path(%r).mkdir()" % output)
            original = target.read_meter

            def fail_only_for_zombie(entry):
                if target.proc_identity(entry["pid"])["state"] == "Z":
                    raise PermissionError("synthetic zombie io denial")
                return original(entry)

            with mock.patch.object(target, "read_meter", side_effect=fail_only_for_zombie):
                result, report, _ = self.run_case(root, code)
            self.assertEqual(result, 4, report)
            self.assertEqual(report["status"], "supervisor_error")
            self.assertFalse(report["final_measurement_complete"])
            self.assertTrue(any("final measurement failed" in row for row in report["errors"]))

    def test_launch_failure_writes_receipt_without_unbounded_wait(self):
        with tempfile.TemporaryDirectory() as root:
            work = os.path.realpath(root)
            output = os.path.join(work, "output")
            record = os.path.join(work, "receipt.json")
            started = time.monotonic()
            result = target.supervise([os.path.join(work, "missing-command")], record, output,
                                      work, 1024, 1024, 64 * 1024 * 1024, poll_seconds=0.02,
                                      term_grace_seconds=0.2, residual_grace_seconds=0.2,
                                      kill_grace_seconds=0.2)
            self.assertLess(time.monotonic() - started, 2.0)
            report = json.loads(Path(record).read_text(encoding="utf-8"))
            self.assertEqual(result, 4, report)
            self.assertEqual(report["status"], "supervisor_error")
            self.assertTrue(any("FileNotFoundError" in row for row in report["errors"]))

    def test_residual_sample_failure_kills_term_ignoring_descendant(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            descendant_pid_file = os.path.join(root, "descendant_pid")
            descendant = (
                "import os,pathlib,signal,time; "
                "signal.signal(signal.SIGTERM,signal.SIG_IGN); "
                "pathlib.Path(%r).write_text(str(os.getpid())); time.sleep(30)" %
                descendant_pid_file)
            code = ("import pathlib,subprocess,sys,time; p=pathlib.Path(%r); p.mkdir(); "
                    "(p/'trigger').write_text('xx'); "
                    "subprocess.Popen([sys.executable,'-I','-B','-c',%r]); time.sleep(30)" %
                    (output, descendant))
            original = target.sample_group
            calls = {"count": 0}

            def fail_first_residual_sample(*args, **kwargs):
                if calls["count"] == 0:
                    deadline = time.monotonic() + 2.0
                    while time.monotonic() < deadline and not os.path.exists(descendant_pid_file):
                        time.sleep(0.01)
                    if not os.path.exists(descendant_pid_file):
                        raise target.Refused("descendant readiness timeout")
                    calls["count"] += 1
                    return original(*args, **kwargs)
                if calls["count"] == 1:
                    calls["count"] += 1
                    raise target.Refused("synthetic residual sample failure")
                calls["count"] += 1
                return original(*args, **kwargs)

            with mock.patch.object(target, "sample_group", side_effect=fail_first_residual_sample):
                result, report, _ = self.run_case(root, code, residual=0.2, output_limit=1)
            descendant_pid = int(Path(descendant_pid_file).read_text(encoding="utf-8"))
            deadline = time.monotonic() + 2.0
            while time.monotonic() < deadline and os.path.exists("/proc/%d" % descendant_pid):
                time.sleep(0.01)
            self.assertFalse(os.path.exists("/proc/%d" % descendant_pid), report)
            self.assertEqual(result, 4, report)
            self.assertEqual(report["status"], "supervisor_error")
            self.assertTrue(report["group_clear"])
            self.assertTrue(any("residual group measurement failed" in row
                                for row in report["errors"]))
            self.assertIn("SIGKILL", [row["signal"] for row in report["termination_actions"]])

    def test_killpg_permission_error_is_recorded_and_receipt_is_written(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            ready = os.path.join(root, "ready")
            code = ("import pathlib,signal,time; pathlib.Path(%r).mkdir(); "
                    "signal.signal(signal.SIGTERM,signal.SIG_IGN); pathlib.Path(%r).touch(); "
                    "time.sleep(30)" % (output, ready))
            original_killpg = target.os.killpg
            signal_calls = {"count": 0}

            def deny_first_signal(pgid, sig):
                signal_calls["count"] += 1
                if signal_calls["count"] == 1:
                    raise PermissionError("synthetic killpg denial")
                return original_killpg(pgid, sig)

            def fail_after_ready(*_args, **_kwargs):
                deadline = time.monotonic() + 2.0
                while time.monotonic() < deadline:
                    if os.path.exists(ready):
                        raise target.Refused("synthetic monitor failure")
                    time.sleep(0.01)
                raise target.Refused("child readiness timeout")

            with mock.patch.object(target, "sample_group", side_effect=fail_after_ready), \
                    mock.patch.object(target.os, "killpg", side_effect=deny_first_signal):
                result, report, _ = self.run_case(root, code)
            self.assertEqual(result, 4, report)
            self.assertEqual(report["status"], "supervisor_error")
            self.assertTrue(any("PermissionError" in row and "signal SIGTERM" in row
                                for row in report["errors"]))
            denied = [row for row in report["termination_actions"]
                      if row.get("error_type") == "PermissionError"]
            self.assertEqual(len(denied), 1, report)
            self.assertFalse(denied[0]["delivered"])

    def test_previously_metered_pid_stat_permission_loss_is_fail_closed(self):
        process = __import__("subprocess").Popen(
            [sys.executable, "-I", "-B", "-c", "import time; time.sleep(30)"],
            start_new_session=True)
        handles = {}
        try:
            row = target.proc_identity(process.pid)
            target.open_meter(row, handles)
            original = target.proc_identity

            def deny_known_pid(pid):
                if pid == process.pid:
                    raise PermissionError("synthetic stat denial")
                return original(pid)

            with mock.patch.object(target, "proc_identity", side_effect=deny_known_pid):
                with self.assertRaisesRegex(target.Refused, "previously metered pid"):
                    target.sample_group(process.pid, handles, set())
        finally:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.wait(timeout=2.0)
            for entry in handles.values():
                entry["handle"].close()

    def record_order(self):
        """Log each killpg and wait4 in order, so a test can see which came first."""
        events, real_killpg, real_wait4 = [], os.killpg, os.wait4
        def killpg(pgid, sig):
            events.append(("kill", pgid))
            return real_killpg(pgid, sig)
        def wait4(pid, options):
            result = real_wait4(pid, options)
            if result[0] == pid:
                events.append(("reap", pid))
            return result
        return events, mock.patch.object(target.os, "killpg", killpg), mock.patch.object(target.os, "wait4", wait4)

    def assert_no_signal_after_leader_reap(self, events, report):
        leader = report["leader_pid"]
        self.assertIn(("reap", leader), events)
        reap_at = events.index(("reap", leader))
        self.assertEqual([row for row in events[reap_at:] if row[0] == "kill"], [])

    def test_lingering_descendant_is_signalled_before_the_leader_is_reaped(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            code = ("import pathlib,subprocess,sys; pathlib.Path(%r).mkdir(); "
                    "subprocess.Popen([sys.executable,'-c','import time; time.sleep(30)'])" % output)
            events, patch_kill, patch_wait = self.record_order()
            with patch_kill, patch_wait:
                result, report, _ = self.run_case(root, code, residual=0.2)
            self.assertIn(("kill", report["process_group"]), events)
            self.assert_no_signal_after_leader_reap(events, report)
            self.assertTrue(report["group_clear"], report)

    def test_sampling_failures_after_leader_exit_signal_only_before_its_reap(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            code = "import pathlib; pathlib.Path(%r).mkdir()" % output
            events, patch_kill, patch_wait = self.record_order()
            with patch_kill, patch_wait, \
                    mock.patch.object(target, "sample_group", side_effect=target.Refused("synthetic sample failure")):
                result, report, _ = self.run_case(root, code, poll=0.5, residual=0.2)
            self.assertNotEqual(result, 0)
            self.assertGreaterEqual(len([row for row in events if row[0] == "kill"]), 1)
            self.assert_no_signal_after_leader_reap(events, report)

    def test_failure_after_the_leader_reap_sends_no_signal(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            code = "import pathlib; pathlib.Path(%r).mkdir()" % output
            events, patch_kill, patch_wait = self.record_order()
            real = target.reap_ready_children
            def failing(handles, pgid, final_records, errors, keep_pid=None):
                if keep_pid is None:
                    raise RuntimeError("synthetic failure after the leader reap")
                return real(handles, pgid, final_records, errors, keep_pid)
            with patch_kill, patch_wait, mock.patch.object(target, "reap_ready_children", side_effect=failing):
                result, report, _ = self.run_case(root, code)
            self.assertEqual(report["status"], "supervisor_error")
            self.assertIn(("reap", report["leader_pid"]), events)
            self.assertEqual([row for row in events if row[0] == "kill"], [])

    def scan_one(self, pid, stat_lines, denied=True):
        """sample_group over one fake /proc entry whose counters are denied."""
        stat_iter = iter(stat_lines)
        real_open = open

        def fake_open(path, *args, **kwargs):
            if path == "/proc/%d/stat" % pid:
                line = next(stat_iter)
                if isinstance(line, Exception):
                    raise line
                return mock.mock_open(read_data=line)()
            if path == "/proc/%d/io" % pid and denied:
                raise PermissionError(13, "Permission denied", path)
            return real_open(path, *args, **kwargs)

        entry = mock.Mock()
        entry.name = str(pid)
        scan = mock.MagicMock()
        scan.__enter__.return_value = [entry]
        with mock.patch.object(target.os, "scandir", return_value=scan), mock.patch("builtins.open", fake_open):
            return target.sample_group(pid, {}, set())

    @staticmethod
    def stat_line(pid, state, vsize, rss):
        return ("%d (python3.9) %s 1 %d %d 0 -1 4194316 1 0 0 0 5 1 0 0 39 19 1 0 7110 %d %d 18446744073709551615\n"
                % (pid, state, pid, pid, vsize, rss))

    def test_process_that_released_its_memory_is_not_counted_but_stays_present(self):
        # The real line caught under load: running, no cmdline, vsize 0, rss 0.
        line = self.stat_line(972, "R", 0, 0)
        totals, live = self.scan_one(972, [line, line])
        self.assertEqual(list(live), [972])
        self.assertEqual(totals["rchar"], 0)
        self.assertEqual(totals["processes_live"], 1)

    def adopted_case(self, root, denied_meter):
        """A real orphan that outlives the leader, reads a known file, and is denied while not yet a zombie."""
        data = os.path.join(root, "data.bin")
        with open(data, "wb") as handle:
            handle.write(b"x" * (3 << 20))
        child = "import time; time.sleep(0.8); open(%r,'rb').read()" % data
        code = ("import pathlib,subprocess,sys,time; pathlib.Path(%r).mkdir(); "
                "subprocess.Popen([sys.executable,'-I','-B','-c',%r]); time.sleep(0.3)"
                % (os.path.join(root, "output"), child))
        real_stage, denials = target.exit_stage, []

        def stage(pid):
            value = real_stage(pid)
            return "releasing" if value == "live" else value

        with mock.patch.object(target, "exit_stage", side_effect=stage):
            with denied_meter(denials):
                return self.run_case(root, code, residual=3.0) + (denials,)

    def test_adopted_child_with_a_meter_is_waited_for_and_counted(self):
        real = target.read_meter

        def denied_meter(denials):
            def read(entry):
                row = target.proc_identity(entry["pid"])
                if (row["pid"] != row["pgrp"] and row["state"] != "Z"
                        and target.peek_exit(row["pgrp"]) is not None):
                    denials.append(row["pid"])
                    raise PermissionError(13, "synthetic denial while releasing")
                return real(entry)
            return mock.patch.object(target, "read_meter", side_effect=read)

        with tempfile.TemporaryDirectory() as root:
            result, report, _, denials = self.adopted_case(root, denied_meter)
            self.assertTrue(denials, report)
            self.assertEqual(result, 0, report)
            self.assertEqual(report["status"], "completed")
            self.assertIn(denials[0], [row["pid"] for row in report["final_records"]])
            self.assertGreaterEqual(report["final_cumulative"]["rchar"], 3 << 20)
            self.assertGreater(report["residual_grace_observed_seconds"], 0.1)

    def test_adopted_child_without_a_meter_is_refused(self):
        real = target.open_meter

        def denied_meter(denials):
            def open_it(row, handles):
                if row["pid"] != row["pgrp"]:
                    denials.append(row["pid"])
                    raise PermissionError(13, "synthetic denial before the first meter")
                return real(row, handles)
            return mock.patch.object(target, "open_meter", side_effect=open_it)

        with tempfile.TemporaryDirectory() as root:
            result, report, _, denials = self.adopted_case(root, denied_meter)
            self.assertTrue(denials, report)
            self.assertNotEqual(result, 0, report)
            self.assertEqual(report["status"], "supervisor_error")
            self.assertTrue([row for row in report["errors"] if "no pre-opened" in row], report)

    def test_direct_child_left_after_finalization_fails_the_run(self):
        # A wrong "clear" must not pass: nothing was measured for the child still running.
        with tempfile.TemporaryDirectory() as root:
            code = ("import pathlib,subprocess,sys; pathlib.Path(%r).mkdir(); "
                    "subprocess.Popen([sys.executable,'-c','import time; time.sleep(1.5)'])"
                    % os.path.join(root, "output"))
            real = target.sample_group

            def clear_after_leader_exit(pgid, handles, observed):
                totals, live = real(pgid, handles, observed)
                return totals, ({} if target.peek_exit(pgid) is not None else live)

            with mock.patch.object(target, "sample_group", side_effect=clear_after_leader_exit):
                result, report, _ = self.run_case(root, code)
            self.assertNotEqual(result, 0, report)
            self.assertEqual(report["status"], "supervisor_error")
            self.assertTrue([row for row in report["errors"] if "direct children remain" in row], report)
            self.assertFalse(report["final_measurement_complete"])
            # This test process is the subreaper, so the child it left must not reach the next test.
            for pid in target.direct_child_pids():
                os.kill(pid, signal.SIGKILL)
                os.waitpid(pid, 0)

    def test_denied_counters_of_a_zombie_are_skipped(self):
        totals, live = self.scan_one(972, [self.stat_line(972, "Z", 0, 0), self.stat_line(972, "Z", 0, 0)])
        self.assertEqual(live, {})

    def test_process_gone_while_its_denial_is_handled_is_skipped(self):
        totals, live = self.scan_one(972, [self.stat_line(972, "R", 0, 0), FileNotFoundError(2, "gone")])
        self.assertEqual(live, {})

    def test_denied_counters_of_a_live_process_still_fail_the_sample(self):
        line = self.stat_line(972, "R", 4096 * 1000, 500)
        with self.assertRaises(PermissionError):
            self.scan_one(972, [line, line])

    def test_denied_counters_with_memory_but_no_resident_pages_still_fail_the_sample(self):
        line = self.stat_line(972, "S", 4096 * 1000, 0)
        with self.assertRaises(PermissionError):
            self.scan_one(972, [line, line])

    def test_io_denied_for_a_zombie_does_not_fail_sampling_but_fails_final_accounting(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            code = "import pathlib; pathlib.Path(%r).mkdir()" % output
            real, samples_after_exit = target.read_meter, []
            def denied_for_zombies(entry):
                if target.proc_identity(entry["pid"])["state"] == "Z":
                    samples_after_exit.append(entry["pid"])
                    raise PermissionError("synthetic zombie io denial")
                return real(entry)
            with mock.patch.object(target, "read_meter", side_effect=denied_for_zombies):
                result, report, _ = self.run_case(root, code)
            self.assertTrue(samples_after_exit)
            self.assertTrue(report["group_clear"], report)
            self.assertFalse([row for row in report["errors"] if "group measurement" in row])
            self.assertTrue([row for row in report["errors"] if "leader final measurement" in row])
            self.assertEqual(report["status"], "supervisor_error")

    def test_io_denied_for_a_live_process_still_fails_sampling(self):
        with tempfile.TemporaryDirectory() as root:
            code = "import time; time.sleep(30)"
            with mock.patch.object(target, "read_meter", side_effect=PermissionError("synthetic denial")):
                result, report, _ = self.run_case(root, code)
            self.assertEqual(report["status"], "supervisor_error")
            self.assertIn("polling failure", report["monitor_error"])

    def test_exited_leader_stays_a_zombie_during_the_residual_phase(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            code = "import pathlib; pathlib.Path(%r).mkdir()" % output
            states = []
            real = target.sample_group
            def observing(pgid, handles, observed):
                if target.peek_exit(pgid) is not None:
                    states.append(target.proc_identity(pgid)["state"])
                return real(pgid, handles, observed)
            with mock.patch.object(target, "sample_group", side_effect=observing):
                result, report, _ = self.run_case(root, code)
            self.assertEqual(result, 0, report)
            self.assertEqual(set(states), {"Z"})
            self.assertEqual(report["leader_exit_code"], 0)

    def test_budget_formula_includes_shards_map_and_fixed_environment(self):
        limits = target.derived_limits(100, 200, 123456)
        self.assertEqual(limits["read_bytes"], 300 + 2 * 1024 * 1024 * 1024)
        self.assertEqual(limits["rchar"], 4 * 300 + 512 * 1024 * 1024)
        self.assertEqual(limits["output_bytes"], 123456)

    def test_complete_wrapper_runs_real_formal_v5_entry_and_spawn(self):
        tools = Path(__file__).resolve().parent
        python = Path(sys.executable).resolve()
        required = ["/usr/bin/nice", "/usr/bin/timeout", "/usr/bin/env", "/usr/bin/choom",
                    "/usr/bin/prlimit", "/usr/bin/time"]
        if not all(Path(path).is_file() for path in required):
            self.skipTest("complete util-linux/GNU wrapper unavailable")
        with tempfile.TemporaryDirectory() as root:
            work = os.path.realpath(root)
            case = os.path.join(work, "full_case")
            record = os.path.join(work, "full_receipt.json")
            time_report = os.path.join(work, "time.txt")
            home = os.path.join(work, "home")
            temp = os.path.join(work, "tmp")
            os.mkdir(home)
            os.mkdir(temp)
            command = [
                "/usr/bin/nice", "-n", "19", "/usr/bin/timeout", "-k", "5", "120",
                "/usr/bin/env", "-i", "PATH=/usr/bin:/bin", "HOME=" + home,
                "XDG_CACHE_HOME=" + os.path.join(home, ".cache"),
                "XDG_CONFIG_HOME=" + os.path.join(home, ".config"),
                "MPLCONFIGDIR=" + os.path.join(home, ".mpl"), "TMPDIR=" + temp,
                "LANG=C.UTF-8", "LC_ALL=C.UTF-8", "CUDA_VISIBLE_DEVICES=", "OMP_NUM_THREADS=1",
                "MKL_NUM_THREADS=1", "OPENBLAS_NUM_THREADS=1",
                "/usr/bin/choom", "-n", "1000", "--", "/usr/bin/prlimit",
                "--as=8589934592", "--fsize=50331648", "--", "/usr/bin/time", "-v", "-o", time_report,
                str(python), "-E", "-s", "-B", str(tools / "synthetic_formal_data_extract_v5_entry_v1.py"),
                "--root", case,
            ]
            result = target.supervise(command, record, case, work, 1024, 1024, 96 * 1024 * 1024,
                                      poll_seconds=0.05, term_grace_seconds=1.0,
                                      residual_grace_seconds=2.0, kill_grace_seconds=1.0)
            report = json.loads(Path(record).read_text(encoding="utf-8"))
            self.assertEqual(result, 0, report)
            self.assertEqual(report["status"], "completed")
            self.assertTrue(report["final_measurement_complete"])
            self.assertGreaterEqual(report["polling_max_observed"]["processes_observed"], 3)
            self.assertLessEqual(report["residual_grace_observed_seconds"], 2.1)
            self.assertTrue(Path(time_report).is_file())
            summary = Path(case, "formal_output", "D0", "summary.json")
            self.assertTrue(summary.is_file())
            self.assertEqual(json.loads(summary.read_bytes())["schema"], "skillformer_formal_extract_summary_v5")
            joined = " ".join(report["command"])
            for token in ("/usr/bin/nice", "/usr/bin/timeout", "/usr/bin/env", "/usr/bin/choom",
                          "/usr/bin/prlimit", "/usr/bin/time", "formal_data_extract_v5"):
                self.assertIn(token, joined)


if __name__ == "__main__":
    unittest.main()



