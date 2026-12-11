"""Local Linux process tests. All workers are synthetic sleepers."""
import json
import os
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[3] / "tools")]
from a4_action_wire_v2 import transport_once
from a4_action_remote_v2 import check_task_child
from formal_data_boundary_v3 import BoundaryError
from formal_data_supervisor_v3 import bounded_call


def sleeper(pid_path):
    Path(pid_path).write_text(str(os.getpid()))
    time.sleep(120)


def assert_gone(path):
    pid = int(path.read_text())
    stop = time.monotonic() + 2
    while time.monotonic() < stop:
        state = Path(f"/proc/{pid}/stat")
        try:
            if state.read_text().rsplit(")", 1)[1].split()[0] == "Z":
                return "terminated, awaiting OS reap"
        except FileNotFoundError:
            return "reaped"
        time.sleep(0.03)
    raise AssertionError(f"live synthetic child remains: {pid}")


def invoke(root, mode, seconds, limit):
    root.mkdir()
    pid_file = root / "pid"
    argv = [sys.executable, "-I", "-B", __file__, mode, str(pid_file), str(seconds)]
    code, errors = transport_once(argv, payload=None, timeout=limit, record=root,
                                  stdout_cap=4096, stderr_cap=4096, process_group=True)
    return pid_file, code, errors


def main():
    assert sys.platform.startswith("linux")
    with tempfile.TemporaryDirectory(prefix="a4-local-test-") as td:
        base = Path(td)
        inner = base / "inner"
        pid_file, code, errors = invoke(inner, "slow", 1.5, 26.5)
        assert code == 2 and not errors, (code, errors)
        try:
            check_task_child(inner, code, errors)
        except ValueError as exc:
            message = str(exc)
            assert message == "A4 inner time budget: extraction time budget exceeded; child terminated"
        else:
            raise AssertionError("inner deadline not recorded")
        inner_state = assert_gone(pid_file)
        pid_file, code, errors = invoke(base / "fallback", "descendant", 0, 6.5)
        assert code == -signal.SIGKILL and "process timeout; no retry" in errors, (code, errors)
        outer_state = assert_gone(pid_file)
        gnu = base / "gnu"
        result = subprocess.run(
            ["/usr/bin/timeout", "-k", "5", "2", sys.executable, "-I", "-B", __file__, "controller", str(gnu)],
            capture_output=True, timeout=9)
        assert result.returncode == 124, (result.returncode, result.stderr)
        gnu_state = assert_gone(gnu / "pid")
        print(json.dumps({"status": "PASS", "inner_failure": message, "inner_worker": inner_state,
                          "outer_group_timeout": errors, "outer_descendant": outer_state,
                          "gnu_watchdog_exit": result.returncode, "gnu_descendant": gnu_state}, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) == 1:
        main()
    elif sys.argv[1] == "slow":
        try:
            bounded_call(sleeper, (sys.argv[2],), time.monotonic() + float(sys.argv[3]))
        except BoundaryError as exc:
            print(str(exc), file=sys.stderr)
            raise SystemExit(2)
    elif sys.argv[1] == "descendant":
        child = subprocess.Popen([sys.executable, "-I", "-B", __file__, "sleep", sys.argv[2]])
        child.wait()
    elif sys.argv[1] == "sleep":
        sleeper(sys.argv[2])
    elif sys.argv[1] == "controller":
        _, code, errors = invoke(Path(sys.argv[2]), "descendant", 0, 30)
        assert code == -signal.SIGKILL and "remote watchdog terminated process group; no retry" in errors
