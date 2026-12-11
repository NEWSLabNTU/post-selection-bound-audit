"""Real Linux session, multiprocessing spawn, pidfd and watchdog fixtures."""
import json
import errno
import io
import multiprocessing
import os
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "POST_20261106_SHARED_GPU_V1"
sys.path[:0] = [str(HERE), str(SHARED)]
import a4_detached_process_v3 as proc
import a4_detached_remote_v4 as remote
import a4_detached_supervisor_v3 as sup

ENTRY = "a4_test_detached"
MARKER = ENTRY + ":1:" + "c" * 32


def wait_file(path, wait=5):
    deadline = time.monotonic() + wait
    while not path.is_file() and time.monotonic() < deadline:
        time.sleep(0.03)
    return json.loads(path.read_bytes())


def sleep_worker(path):
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    proc.atomic_file(path, proc.canonical({"pid": os.getpid(), "session": os.getsid(0)}), time.monotonic() + 2)
    time.sleep(50)


def stage(root, *, hold=False):
    child = multiprocessing.get_context("spawn").Process(target=sleep_worker, args=(root / "worker.json",))
    child.start()
    wait_file(root / "worker.json")
    if hold:
        time.sleep(50)
    os._exit(2)  # Intentionally bypass multiprocessing atexit and orphan the real worker.


def dispatch(argv):
    mode, root, path, *rest = argv
    root = Path(root)
    launch = json.loads(Path(path).read_bytes())
    if mode == "watchdog":
        supervisor_mode = rest[0]
        args = [sys.executable, "-I", "-B", __file__, supervisor_mode, str(root), path]
        if supervisor_mode == "unknown":
            real_scan = proc.scan

            def uncertain(*args, **kwargs):
                census = real_scan(*args, **kwargs)
                census["unreadable"] += 1
                return census

            with patch.object(proc, "scan", uncertain):
                return 0 if sup.watchdog(root, launch, args, test_session="isolated") else 2
        return 0 if sup.watchdog(root, launch, args, test_session="isolated") else 2
    if mode in {"stage", "long_stage"}:
        stage(root, hold=mode == "long_stage")
    elif mode in {"supervisor", "supervisor_hard"}:
        command = [sys.executable, "-I", "-B", __file__,
                   "long_stage" if mode == "supervisor_hard" else "stage", str(root), path]
        sup.supervise(root, launch, command, int(rest[0]), test_session=os.getsid(0))
    elif mode == "false_done":
        child = multiprocessing.get_context("spawn").Process(target=sleep_worker, args=(root / "worker.json",))
        child.start()
        wait_file(root / "worker.json")
        os.write(int(rest[0]), b"1")
        os._exit(0)
    elif mode == "unknown":
        os.write(int(rest[0]), b"1")
    elif mode == "late_child":
        return late_child(launch["marker"])
    elif mode == "slow_receipt":
        identity = sup.local_identity(time.monotonic() + 1)
        receipt = root / "slow_watchdog.json"
        start = time.monotonic()
        scope = proc.selector(launch["marker"])
        with patch.object(proc, "atomic_file", side_effect=lambda *_: time.sleep(8)):
            assert not proc.bounded_receipt(receipt, {}, start + 1, scope)
        assert time.monotonic() - start < 1.2 and not receipt.exists()
        assert proc.clear(proc.scan(scope, time.monotonic() + 1, session=os.getsid(0)), (identity,))
    return 0


def start(root, mode, digit):
    root.mkdir()
    marker = ENTRY + ":1:" + digit * 32
    limits = {"action_seconds": 2, "gate_overhead_seconds": 24,
              "return_bytes": 2 << 20, "output_bytes": 1 << 20}
    files = {}
    for name in remote.CONTROLS:
        raw = proc.canonical({"test_only": name})
        (root / name).write_bytes(raw)
        files[name] = remote.digest(raw)
    launch = {"origin": time.monotonic(), "timeouts": remote.timeouts(limits),
              "marker": marker, "entry": ENTRY, "plan_sha256": digit * 64,
              "server_started_at": sup.stamp(), "verified_files": {}, "gpu_memory_cap_mib": 7168,
              "limits": limits, "schema": remote.LAUNCH_SCHEMA, "attempt": 1,
              "remote_root": str(root), "files": files}
    config = root / "launch.json"
    config.write_bytes(proc.canonical(launch))
    # A short parent starts the detached watchdog. The false-done case lets
    # real GNU timeout kill that transport parent while its task stays alive.
    code = ("import os,subprocess,sys,time;"
            "p=subprocess.Popen(sys.argv[1:],start_new_session=True,close_fds=True,"
            "stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);"
            "print(p.pid,flush=True);time.sleep(float(os.environ.get('TEST_TRANSPORT_DELAY','0')))")
    env = dict(os.environ, **{proc.MARKER: marker})
    timeout_command = []
    if mode == "false_done":
        time.sleep(0.35)  # Pre-launch work must not shift the absolute TERM/KILL deadlines.
        timeout_command = ["/usr/bin/timeout", "1"]
        env["TEST_TRANSPORT_DELAY"] = "3"
    parent = subprocess.run([*timeout_command, sys.executable, "-I", "-B", "-c", code, sys.executable, "-I", "-B",
                             __file__, "watchdog", str(root), str(config), mode],
                            env=env, capture_output=True, timeout=4)
    assert parent.returncode == (124 if timeout_command else 0), parent.stderr
    return launch, int(parent.stdout)


def detached_readback(root, launch, pid):
    target = {key: launch[key] for key in ("entry", "plan_sha256", "marker", "remote_root")}
    config = {"target": target, "files": launch["files"], "gpu_memory_cap_mib": 7168,
              "task_limits": launch["limits"], "bundle_files": {}, "task_return_bytes": 2 << 20,
              "output_bytes": 1 << 20, "launch_sha256": remote.digest(proc.canonical(launch))}
    real_scan = proc.scan
    with patch.object(remote.base, "WORK", str(root.parent)), patch.object(
            proc, "scan", lambda *args, **kwargs: real_scan(*args, **kwargs, session=pid)):
        return remote.readback(config, time.monotonic() + 3)


def test_pidfd():
    proc.supported()
    env = dict(os.environ, **{proc.MARKER: MARKER})
    original = proc.pidfd_send_signal
    with subprocess.Popen([sys.executable, "-I", "-B", "-c", "import sys;sys.stdin.read(1)"],
                          env=env, stdin=subprocess.PIPE, start_new_session=True) as child, \
            subprocess.Popen([sys.executable, "-I", "-B", "-c", "import sys;sys.stdin.read(1)"],
                             env=env, stdin=subprocess.PIPE, start_new_session=True) as replacement:
        deadline = time.monotonic() + 4
        row = proc.proc_stat(Path("/proc") / str(child.pid), deadline)
        calls = []

        def exit_then_signal(fd, sig):
            child.stdin.write(b"x")
            child.stdin.flush()
            child.wait(timeout=2)
            calls.append("exited_after_final_identity_check")
            return original(fd, sig)

        with patch.object(proc, "pidfd_send_signal", exit_then_signal):
            outcome = proc.send(row, proc.selector(MARKER), signal.SIGKILL, deadline)
        assert outcome == "EXITED" and calls and replacement.poll() is None
        replacement_row = proc.proc_stat(Path("/proc") / str(replacement.pid), deadline)
        stale = dict(replacement_row, starttime=replacement_row["starttime"] + 1)
        assert proc.send(stale, proc.selector(MARKER), signal.SIGKILL, deadline) == "UNVERIFIED"
        assert replacement.poll() is None
        replacement.stdin.write(b"x")
        replacement.stdin.flush()
    try:
        proc.pidfd_send_signal(-1, 0)
    except OSError as exc:
        assert exc.errno == errno.EBADF and not isinstance(exc, ProcessLookupError)
    else:
        raise AssertionError("invalid pidfd accepted")
    with patch.object(proc, "native_pidfd", return_value=False), \
            patch.object(proc.platform, "machine", return_value="aarch64"), \
            patch.object(proc, "libc_syscall") as syscall:
        try:
            proc.supported()
        except ValueError as exc:
            assert "requires Linux x86_64" in str(exc)
        else:
            raise AssertionError("unsupported syscall architecture accepted")
        syscall.assert_not_called()
    try:
        proc.times(1, {"remote_hard": 34, "inner": 2}, rounds=20)
    except ValueError as exc:
        assert "budgets exceed" in str(exc)
    else:
        raise AssertionError("excess rounds accepted")


def test_legacy_readback(scratch):
    root = scratch / "a4_fixture_legacy"
    root.mkdir()
    files = {}
    for name in remote.CONTROLS:
        raw = proc.canonical({"test_only": name})
        (root / name).write_bytes(raw)
        files[name] = remote.digest(raw)
    (root / "stdout.bin").write_bytes(b"")
    (root / "stderr.bin").write_bytes(b"extraction child failed: RuntimeError: synthetic nonfinite norm\n")
    target = {"entry": root.name, "plan_sha256": "f" * 64, "remote_root": str(root), "marker": None}
    config = {"target": target, "files": files, "gpu_memory_cap_mib": 7168}
    real_scan = proc.scan
    with patch.object(remote.base, "WORK", str(scratch)), subprocess.Popen(
            [sys.executable, "-I", "-B", "-c", "import sys;sys.stdin.read(1)"],
            stdin=subprocess.PIPE, env=remote.base.child_environment(root), start_new_session=True) as child:
        with patch.object(proc, "scan", lambda *args, **kwargs: real_scan(*args, **kwargs, session=child.pid)):
            unresolved = remote.readback(config, time.monotonic() + 3)
            assert unresolved["outcome"] == "UNRESOLVED"
            assert child.pid in {row["pid"] for row in unresolved["census"]["matches"]}
            child.stdin.write(b"x")
            child.stdin.flush()
            child.wait(timeout=3)
            terminal = remote.readback(config, time.monotonic() + 3)
            assert terminal["outcome"] == "FAILED_CONFIRMED_BY_READBACK" and proc.clear(terminal["census"])
            assert all(value is None for value in terminal["legacy_unknown"].values())
    return {"worker_alive": unresolved["outcome"], "worker_absent": terminal["outcome"]}


def test_handshakes(scratch):
    root = scratch / "handshake"
    root.mkdir()
    target = {"entry": ENTRY, "plan_sha256": "a" * 64, "marker": MARKER, "attempt": 1}
    sha = "b" * 64
    assert remote.launch_ack(root, target, 7168, time.monotonic() + 0.03, sha)["outcome"] == "LAUNCH_UNKNOWN"
    obs = {"schema": "skillformer_gpu_capacity_observation_v1", "phase": "startup", "checked_at_utc": sup.stamp(),
           "gpu_count": 1, "memory_total_mib": 32768, "memory_used_mib": 0, "free_mib": 32768,
           "utilization_gpu_pct": 0, "compute_process_count": 0, "cap_mib": 7168, "required_free_mib": 9216,
           "decision": "PASS", "reason": "capacity_sufficient", "unknown_fields": []}
    (root / "gpu_checks").mkdir()
    (root / "gpu_checks" / "startup.json").write_bytes(proc.canonical(obs))
    doc = dict(target, schema=sup.STATE_SCHEMA, status="RUNNING", startup=obs)
    (root / "state.json").write_bytes(proc.canonical(doc))
    assert remote.launch_ack(root, target, 7168, time.monotonic() + 1, sha)["outcome"] == "LAUNCHED"
    doc["status"] = "GPU_INSUFFICIENT"
    (root / "state.json").write_bytes(proc.canonical(doc))
    assert remote.launch_ack(root, target, 7168, time.monotonic() + 1, sha)["outcome"] == "LAUNCH_TERMINAL"
    cfg = {"entry": ENTRY, "plan_sha256": "a" * 64, "action": "task-launch", "target": target,
           "transport_seconds": 1, "return_bytes": 65536, "cutoff": "2099-01-01T00:00:00+00:00"}
    stdout = io.BytesIO()
    with patch.dict(os.environ, {"SF_A4_MONOTONIC_ORIGIN": str(time.monotonic())}), \
            patch.object(proc, "supported", side_effect=OSError("pidfd fixture unavailable")), \
            patch.object(remote, "launch") as disabled, patch.object(sys, "stdout", SimpleNamespace(buffer=stdout)):
        assert remote.run(cfg) == 2
        disabled.assert_not_called()
    assert json.loads(stdout.getvalue())["outcome"] == "LAUNCH_REFUSED"
    return {"running": True, "quick_terminal": True, "timeout": True, "unsupported_pidfd_refuses": True}


def late_child(marker):
    """Introduce another marked child between actual cleanup scans."""
    command = [sys.executable, "-I", "-B", "-c", "import time;time.sleep(10)"]
    children = [subprocess.Popen(command)]
    sweep_calls = 0
    deadline = time.monotonic() + 4
    identity = sup.local_identity(deadline)

    def reap_and_inject():
        nonlocal sweep_calls
        sweep_calls += 1
        for child in children:
            child.poll()
        if sweep_calls == 2:
            children.append(subprocess.Popen(command))

    cleared, scans = proc.sweep(proc.selector(marker), deadline, (identity,),
                                session=os.getsid(0), reap=reap_and_inject)
    signaled = {item["pid"] for scan in scans for item in scan["signals"] if item["status"] == "SENT"}
    assert cleared and len(children) == 2 and signaled == {child.pid for child in children}
    assert all(child.poll() == -signal.SIGKILL for child in children)
    return 0


def run_isolated_case(scratch, mode, digit):
    marker = ENTRY + ":1:" + digit * 32
    cfg = scratch / (mode + "_fixture.json")
    cfg.write_bytes(proc.canonical({"marker": marker}))
    done = subprocess.run([sys.executable, "-I", "-B", __file__, mode, str(scratch), str(cfg)],
                          env=dict(os.environ, **{proc.MARKER: marker}), start_new_session=True,
                          check=True, timeout=8)
    return done.returncode == 0


def main():
    test_pidfd()
    with tempfile.TemporaryDirectory(prefix="a4_detached_wsl_") as scratch:
        root = Path(scratch)
        legacy = test_legacy_readback(root)
        handshakes = test_handshakes(root)
        late = run_isolated_case(root, "late_child", "5")
        timed_receipt = run_isolated_case(root, "slow_receipt", "6")
        modes = [("supervisor", "a", "NOT_NEEDED"), ("false_done", "b", "CLEARED"),
                 ("unknown", "d", "UNVERIFIED"), ("supervisor_hard", "e", "NOT_NEEDED")]
        runs = [(mode, expect, *start(root / ("a4_" + mode), mode, digit)) for mode, digit, expect in modes]
        alive = wait_file(root / "a4_false_done" / "worker.json")
        _, _, launch, watchdog_pid = runs[1]
        census = proc.scan(proc.selector(launch["marker"]), time.monotonic() + 2, session=watchdog_pid)
        assert alive["pid"] in {row["pid"] for row in census["matches"]}
        assert watchdog_pid in {row["pid"] for row in census["matches"]}
        assert alive["session"] == watchdog_pid
        before_cleanup = detached_readback(root / "a4_false_done", launch, watchdog_pid)
        assert before_cleanup["outcome"] == "UNRESOLVED"
        assert alive["pid"] in {row["pid"] for row in before_cleanup["census"]["matches"]}
        outcomes = {}
        for mode, expect, launch, pid in runs:
            proof = wait_file(root / ("a4_" + mode) / "watchdog.json", wait=35)
            assert proof["status"] == expect, (mode, proof)
            assert proof["written_monotonic"] < launch["origin"] + 34
            assert all(row["pid"] != pid for row in proof["signals"])
            assert all(row["pid"] != pid for scan in proof["scans"] for row in scan.get("signals", []))
            outcomes[mode] = proof
        assert outcomes["false_done"]["scans"][0]["phase"] == "cancel"
        original = runs[1][2]["origin"]
        term = next(row["at_monotonic"] for row in outcomes["false_done"]["scans"] if row.get("phase") == "term")
        assert 24 <= term - original < 24.30, term - original
        assert any(row["signal"] == "TERM" for row in outcomes["false_done"]["signals"])
        assert any(row["status"] == "SENT" for scan in outcomes["false_done"]["scans"]
                   for row in scan.get("signals", []))
        assert outcomes["unknown"]["scans"][0]["census"]["unreadable"] > 0
        hard_state = wait_file(root / "a4_supervisor_hard" / "state.json")
        assert hard_state["status"] == "CHILD_HARD_KILLED"
        terminal_expected = {"supervisor": "FAILED", "false_done": "WATCHDOG_KILLED",
                             "unknown": "UNRESOLVED", "supervisor_hard": "CHILD_HARD_KILLED"}
        readbacks = {}
        for mode, _, launch, pid in runs:
            stop = time.monotonic() + 3
            while True:
                readback = detached_readback(root / ("a4_" + mode), launch, pid)
                if proc.clear(readback["census"]) or time.monotonic() >= stop:
                    break
                time.sleep(0.03)
            assert proc.clear(readback["census"]), (mode, readback["census"])
            assert readback["outcome"] == terminal_expected[mode], (mode, readback["outcome"])
            readbacks[mode] = readback["outcome"]
        result = {"status": "PASS", "pidfd_esrch_after_final_identity_check": True,
                  "pidfd_backend": "native" if proc.native_pidfd() else "libc.syscall",
                  "python": sys.executable, "python_version": sys.version.split()[0],
                  "real_pid_reuse_forced": False, "real_spawn_orphan_observed": alive,
                  "real_transport_timeout_exit_124": True,
                  "legacy_readback": legacy, "handshake_paths": handshakes, "child_hard": hard_state["status"],
                  "late_child_during_cleanup": late,
                  "bounded_receipt_writer": timed_receipt,
                  "detached_readback": {"orphan_alive": before_cleanup["outcome"], **readbacks},
                  "term_elapsed_with_prior_delay": term - original, "watchdogs": outcomes}
        evidence = HERE / "test-evidence" / ("WSL_PIDFD_" + str(time.time_ns()) + ".json")
        evidence.parent.mkdir(exist_ok=True)
        with evidence.open("xb") as stream:
            stream.write(proc.canonical(result))
        print(json.dumps({"status": "PASS", "evidence": str(evidence), "legacy": legacy,
                          "watchdogs": {name: item["status"] for name, item in outcomes.items()}}))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        raise SystemExit(dispatch(sys.argv[1:]))
    main()
