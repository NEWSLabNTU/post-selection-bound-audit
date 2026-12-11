"""Local synthetic proof that a waitid(WNOWAIT) zombie exposes /proc/PID/io."""
from __future__ import annotations

import argparse
import json
import os
import tempfile
from pathlib import Path


def parse_io(text):
    values = {}
    for line in text.splitlines():
        key, value = line.split(":", 1)
        values[key] = int(value.strip())
    return {key: values[key] for key in ("rchar", "wchar", "read_bytes", "write_bytes")}


def read_io(pid):
    return parse_io(Path("/proc/%d/io" % pid).read_text(encoding="ascii"))


def state(pid):
    for line in Path("/proc/%d/status" % pid).read_text(encoding="ascii").splitlines():
        if line.startswith("State:"):
            return line.split()[1]
    raise RuntimeError("process state missing")


def run(output):
    if not all(hasattr(os, name) for name in ("fork", "waitid", "wait4", "WNOWAIT", "WEXITED", "WNOHANG")):
        raise RuntimeError("Linux waitid/wait4 APIs are required")
    with tempfile.TemporaryDirectory() as root:
        payload = Path(root, "payload.bin")
        payload.write_bytes(b"z" * (2 * 1024 * 1024))
        ready_read, ready_write = os.pipe()
        go_read, go_write = os.pipe()
        pid = os.fork()
        if pid == 0:
            os.close(ready_read)
            os.close(go_write)
            os.write(ready_write, b"1")
            os.close(ready_write)
            os.read(go_read, 1)
            os.close(go_read)
            with open(payload, "rb", buffering=0) as handle:
                while handle.read(65536):
                    pass
            os._exit(0)
        os.close(ready_write)
        os.close(go_read)
        if os.read(ready_read, 1) != b"1":
            raise RuntimeError("child readiness handshake failed")
        os.close(ready_read)
        preopened = open("/proc/%d/io" % pid, "r", encoding="ascii")
        os.write(go_write, b"1")
        os.close(go_write)
        info = os.waitid(os.P_PID, pid, os.WEXITED | os.WNOWAIT)
        zombie_state = state(pid)
        direct_error = None
        try:
            direct_io = read_io(pid)
        except PermissionError as exc:
            direct_io = None
            direct_error = "PermissionError: " + str(exc)
        preopened.seek(0)
        final_io = parse_io(preopened.read())
        preopened.close()
        waited_pid, wait_status, usage = os.wait4(pid, os.WNOHANG)
        if waited_pid != pid:
            raise RuntimeError("wait4 did not reap the WNOWAIT child immediately")
    report = {"schema": "skillformer_zombie_final_io_probe_v1", "child_pid": pid,
              "waitid_pid": info.si_pid, "state_before_reap": zombie_state,
              "direct_proc_io_readable_before_reap": direct_io is not None,
              "direct_proc_io": direct_io, "direct_proc_io_error": direct_error,
              "preopened_proc_io_readable_before_reap": True, "final_proc_io": final_io,
              "wait4": {"status": wait_status, "exit_code": os.waitstatus_to_exitcode(wait_status),
                        "ru_inblock": usage.ru_inblock, "ru_oublock": usage.ru_oublock,
                        "ru_maxrss_kib": usage.ru_maxrss}}
    with open(output, "x", encoding="utf-8") as handle:
        json.dump(report, handle, sort_keys=True, indent=2)
        handle.write("\n")
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    try:
        report = run(os.path.abspath(args.output))
    except (OSError, RuntimeError, ValueError) as exc:
        print(str(exc), file=os.sys.stderr)
        return 2
    print(json.dumps(report, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
