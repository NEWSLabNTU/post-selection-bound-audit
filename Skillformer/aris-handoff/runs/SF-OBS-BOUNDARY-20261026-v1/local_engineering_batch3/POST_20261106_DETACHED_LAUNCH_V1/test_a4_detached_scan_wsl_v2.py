"""Real WSL non-dumpable process fixtures and PIDFD signal exclusion."""
import contextlib
import os
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "POST_20261106_SHARED_GPU_V1")]
import a4_detached_process_v3 as proc
import a4_detached_remote_v4 as remote
import a4_detached_supervisor_v3 as sup

PYTHON = """import ctypes,sys
assert ctypes.CDLL(None).prctl(4,0,0,0,0)==0
print('ready',flush=True)
sys.stdin.read(1)
"""
C = r"""
#include <sys/prctl.h>
#include <unistd.h>
int main(void) {
    char input;
    if (prctl(PR_SET_NAME, "(sd-pam)", 0, 0, 0) != 0 ||
        prctl(PR_SET_DUMPABLE, 0, 0, 0, 0) != 0) return 2;
    if (write(1, "ready\n", 6) != 6) return 3;
    return read(0, &input, 1) == 1 ? 0 : 4;
}
"""


def spawn(stack, argv, env):
    child = stack.enter_context(subprocess.Popen(argv, env=env, stdin=subprocess.PIPE,
                                                 stdout=subprocess.PIPE, start_new_session=True))

    def finish():
        if child.poll() is None:
            child.stdin.write(b"x")
            child.stdin.flush()
        child.wait(timeout=3)

    stack.callback(finish)
    assert child.stdout.readline() == b"ready\n"
    return child


def proc_view(directory, *children):
    directory.mkdir()
    (directory / "stat").symlink_to("/proc/stat")
    for child in children:
        (directory / str(child.pid)).symlink_to(f"/proc/{child.pid}", target_is_directory=True)
    return directory


def identity(child):
    return proc.proc_stat(Path("/proc") / str(child.pid), time.monotonic() + 3)


def denied(child):
    try:
        (Path("/proc") / str(child.pid) / "environ").read_bytes()
    except PermissionError:
        return
    raise AssertionError("non-dumpable fixture environ remained readable")


def readback_fixture(root, marker):
    root.mkdir()
    files = {}
    for name in remote.CONTROLS:
        raw = proc.canonical({"fixture": name})
        (root / name).write_bytes(raw)
        files[name] = remote.digest(raw)
    target = {"entry": root.name, "plan_sha256": "5" * 64, "remote_root": str(root), "marker": marker}
    config = {"target": target, "files": files, "gpu_memory_cap_mib": 7168}
    if marker is None:
        (root / "stderr.bin").write_bytes(b"extraction child failed: RuntimeError: synthetic\n")
        return config
    limits = {"action_seconds": 36000, "gate_overhead_seconds": 60,
              "output_bytes": 44 << 20, "return_bytes": 60 << 20}
    launch = dict(target, schema=remote.LAUNCH_SCHEMA, attempt=1, files=files, limits=limits,
                  timeouts=remote.timeouts(limits), verified_files={}, gpu_memory_cap_mib=7168)
    raw = proc.canonical(launch)
    (root / "launch.json").write_bytes(raw)
    config.update(task_limits=limits, bundle_files={}, launch_sha256=remote.digest(raw))
    return config


def readback(config, view, work):
    real_scan = proc.scan
    with patch.object(remote.base, "WORK", str(work)), patch.object(
            proc, "scan", lambda *args, **kwargs: real_scan(*args, **kwargs, proc=view)):
        return remote.readback(config, time.monotonic() + 3)


def projection(row):
    return {key: row[key] for key in ("pid", "comm", "ppid", "starttime")}


def main():
    with tempfile.TemporaryDirectory(prefix="a4_scan_wsl_") as scratch, contextlib.ExitStack() as stack:
        work = Path(scratch)
        native = work / "nonpython"
        subprocess.run(["/usr/bin/cc", "-x", "c", "-o", str(native), "-"], input=C.encode(), check=True)
        marker = "a4_scan_detached:1:" + "a" * 32
        env = dict(os.environ, **{proc.MARKER: marker, "SYNTHETIC_ENV_SECRET": "must-not-be-in-evidence"})
        args = [sys.executable, "-I", "-B", "-c", PYTHON]
        inside = spawn(stack, args, env)
        outside = spawn(stack, args, env)
        other = spawn(stack, [str(native)], env)
        for child in (inside, outside, other):
            denied(child)
        assert identity(inside)["session"] == inside.pid and identity(outside)["session"] != inside.pid
        assert identity(other)["comm"] == "(sd-pam)"

        root = work / "a4_scan_detached"
        detached = readback_fixture(root, marker)
        proof = dict(detached["target"], attempt=1, schema=sup.WATCHDOG_SCHEMA, status="CLEARED",
                     signals=[{"status": "SENT"}], scans=[], watchdog=identity(inside))
        (root / "watchdog.json").write_bytes(proc.canonical(proof))
        both = readback(detached, proc_view(work / "both", inside, outside, other), work)
        census = both["census"]
        assert both["outcome"] == "UNRESOLVED" and census["unreadable"] == 1 and census["unknown"] == 0
        assert census["excluded"] == sorted([projection(identity(outside)), projection(identity(other))],
                                             key=lambda row: row["pid"])
        view = proc_view(work / "outside", outside, other)
        no_inside = readback(detached, view, work)
        assert no_inside["outcome"] == "WATCHDOG_KILLED" and proc.clear(no_inside["census"])
        assert b"must-not-be-in-evidence" not in proc.canonical(census)

        # Unknown task session cannot be used to exclude an unreadable process.
        (root / "watchdog.json").unlink()
        unknown_session = readback(detached, view, work)
        assert unknown_session["outcome"] == "UNRESOLVED"
        assert unknown_session["census"]["unreadable"] == 2 and unknown_session["census"]["excluded"] == []

        legacy = readback_fixture(work / "a4_scan_legacy", None)
        nonpython = readback(legacy, proc_view(work / "nonpython_only", other), work)
        assert nonpython["outcome"] == "FAILED_CONFIRMED_BY_READBACK"
        assert nonpython["census"]["excluded"] == [projection(identity(other))]
        python = readback(legacy, view, work)
        assert python["outcome"] == "UNRESOLVED" and python["census"]["unreadable"] == 1
        missing_view = proc_view(work / "missing_stat")
        missing = missing_view / str(outside.pid)
        missing.mkdir()
        (missing / "status").symlink_to(f"/proc/{outside.pid}/status")
        no_stat = readback(legacy, missing_view, work)
        assert no_stat["outcome"] == "UNRESOLVED" and no_stat["census"]["unknown"] == 1

        protected = spawn(stack, [sys.executable, "-I", "-B", "-c",
                                  "import sys;print('ready',flush=True);sys.stdin.read(1)", "unitraj_av2_v1"],
                          dict(env, HOME=legacy["target"]["remote_root"], TMPDIR=legacy["target"]["remote_root"]))
        protected_view = proc_view(work / "protected", protected)
        scopes = (proc.selector(marker), proc.selector(legacy_root=legacy["target"]["remote_root"]))
        for scope in scopes:
            census = proc.scan(scope, time.monotonic() + 3, proc=protected_view, task_session=inside.pid)
            assert [row["pid"] for row in proc.active(census)] == [protected.pid]
            with patch.object(proc, "pidfd_send_signal", wraps=proc.pidfd_send_signal) as syscall:
                assert proc.send(census["matches"][0], scope, signal.SIGKILL, time.monotonic() + 3) == "UNVERIFIED"
                syscall.assert_not_called()
            assert protected.poll() is None
        with patch.object(proc, "pidfd_send_signal", wraps=proc.pidfd_send_signal) as syscall:
            assert proc.send(identity(inside), scopes[0], signal.SIGTERM, time.monotonic() + 3) == "UNVERIFIED"
            syscall.assert_not_called()
        assert inside.poll() is None

    proof = {"status": "PASS", "real_pr_set_dumpable": True, "nonpython_comm": "(sd-pam)",
             "python": sys.executable, "python_version": sys.version.split()[0],
             "task_session_unreadable": both["census"]["unreadable"], "outside_session_excluded": 2,
             "excluded_stat_examples": both["census"]["excluded"],
             "detached_readback_before": both["outcome"], "detached_readback_after": no_inside["outcome"],
             "legacy_nonpython_only": nonpython["outcome"], "legacy_python": python["outcome"],
             "legacy_stat_unavailable": no_stat["outcome"], "unbound_session_keeps_unreadable": True,
             "protected_marker_and_legacy_candidates_unsignaled": True, "unreadable_unsignaled": True}
    path = HERE / "test-evidence" / f"WSL_PIDFD_NON_DUMPABLE_{time.time_ns()}.json"
    with path.open("xb") as stream:
        stream.write(proc.canonical(proof))
    print(path)


if __name__ == "__main__":
    main()
