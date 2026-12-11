"""No-root process-group I/O and aggregate-output supervisor for one extraction.

Linux only.  The supervisor starts exactly one command in a fresh session,
polls /proc for that process group, and terminates the whole group when either
logical reads, physical reads, or bytes under the one approved output root
exceed their limits.  It does not retry or delete partial output.
"""
from __future__ import annotations

import argparse
import json
import os
import signal
import stat
import subprocess
import sys
import time
from datetime import datetime, timezone


class Refused(Exception):
    pass


READ_BYTES_MULTIPLIER = 3
RCHAR_MULTIPLIER = 8
OUTPUT_BYTES_LIMIT = 64 * 1024 * 1024


def require(condition, message):
    if not condition:
        raise Refused(message)


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def plain_parent(path, root, what):
    path, root = os.path.abspath(path), os.path.abspath(root)
    require(os.path.isabs(path) and os.path.normpath(path) == path, what + " must be absolute and normalized")
    require(os.path.isdir(root) and os.path.realpath(root) == root, "allowed work root must be a plain directory")
    require(os.path.commonpath((path, root)) == root, what + " is outside the allowed work root")
    parent = os.path.dirname(path)
    require(os.path.isdir(parent) and os.path.realpath(parent) == parent, what + " parent must be a plain directory")
    return path


def proc_identity(pid):
    with open("/proc/%d/stat" % pid, "r", encoding="ascii") as handle:
        raw = handle.read()
    end = raw.rfind(")")
    require(end > 0, "malformed /proc stat for pid %d" % pid)
    fields = raw[end + 2:].split()
    require(len(fields) > 19, "short /proc stat for pid %d" % pid)
    return int(fields[2]), int(fields[19])  # process group, starttime


def proc_io(pid):
    values = {}
    with open("/proc/%d/io" % pid, "r", encoding="ascii") as handle:
        for line in handle:
            key, value = line.split(":", 1)
            values[key] = int(value.strip())
    required = ("rchar", "wchar", "read_bytes", "write_bytes")
    require(all(key in values for key in required), "short /proc io for pid %d" % pid)
    return {key: values[key] for key in required}


def sample_group(pgid, seen):
    found = 0
    with os.scandir("/proc") as entries:
        for entry in entries:
            if not entry.name.isdigit():
                continue
            pid = int(entry.name)
            try:
                group, starttime = proc_identity(pid)
                if group != pgid:
                    continue
                counters = proc_io(pid)
            except (FileNotFoundError, ProcessLookupError, PermissionError):
                continue
            found += 1
            identity = "%d:%d" % (pid, starttime)
            prior = seen.setdefault(identity, {key: 0 for key in counters})
            for key, value in counters.items():
                require(value >= 0, "negative /proc counter")
                prior[key] = max(prior[key], value)
    totals = {key: sum(row[key] for row in seen.values()) for key in ("rchar", "wchar", "read_bytes", "write_bytes")}
    totals["processes_observed"] = len(seen)
    totals["processes_live"] = found
    return totals


def output_bytes(root):
    if not os.path.lexists(root):
        return 0
    require(os.path.isdir(root) and not os.path.islink(root) and os.path.realpath(root) == root,
            "output root became a link or non-directory")
    total = 0
    for base, dirs, files in os.walk(root, topdown=True, followlinks=False):
        for name in dirs:
            path = os.path.join(base, name)
            require(not os.path.islink(path), "linked directory under output root")
        for name in files:
            path = os.path.join(base, name)
            info = os.lstat(path)
            require(not stat.S_ISLNK(info.st_mode) and stat.S_ISREG(info.st_mode),
                    "non-regular output entry")
            total += info.st_size
    return total


def derived_limits(input_size_bytes):
    require(type(input_size_bytes) is int and input_size_bytes > 0, "positive integer input size is required")
    return {"read_bytes": READ_BYTES_MULTIPLIER * input_size_bytes,
            "rchar": RCHAR_MULTIPLIER * input_size_bytes,
            "output_bytes": OUTPUT_BYTES_LIMIT}


def exceeded_limit(totals, current_output, limits):
    for key in ("read_bytes", "rchar"):
        if totals[key] > limits[key]:
            return {"kind": key, "limit": limits[key], "observed": totals[key]}
    if current_output > limits["output_bytes"]:
        return {"kind": "output_bytes", "limit": limits["output_bytes"], "observed": current_output}
    return None


def stop_group(pgid, process, grace):
    actions = []
    if process.poll() is None:
        try:
            os.killpg(pgid, signal.SIGTERM)
            actions.append({"signal": "SIGTERM", "at_utc": utc_now()})
        except ProcessLookupError:
            pass
    deadline = time.monotonic() + grace
    while process.poll() is None and time.monotonic() < deadline:
        time.sleep(min(0.05, max(0.0, deadline - time.monotonic())))
    if process.poll() is None:
        try:
            os.killpg(pgid, signal.SIGKILL)
            actions.append({"signal": "SIGKILL", "at_utc": utc_now()})
        except ProcessLookupError:
            pass
    try:
        process.wait(timeout=max(1.0, grace))
    except subprocess.TimeoutExpired:
        actions.append({"signal": "WAIT_TIMEOUT", "at_utc": utc_now()})
    return actions


def write_receipt(path, report):
    data = (json.dumps(report, sort_keys=True, indent=2) + "\n").encode("utf-8")
    pending = path + ".pending"
    with open(pending, "xb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(pending, path)


def supervise(command, record, output_root, work_root, input_size_bytes, poll_seconds=0.1, grace_seconds=5.0):
    require(sys.platform.startswith("linux") and os.path.isdir("/proc"), "Linux /proc is required")
    require(command and all(isinstance(item, str) and item for item in command), "a non-empty argv command is required")
    require(0.02 <= poll_seconds <= 1.0 and 0.1 <= grace_seconds <= 30.0, "invalid polling/grace interval")
    limits = derived_limits(input_size_bytes)
    record = plain_parent(record, work_root, "record")
    output_root = plain_parent(output_root, work_root, "output root")
    require(not os.path.lexists(record) and not os.path.lexists(record + ".pending"), "record path already exists")
    require(not os.path.lexists(output_root), "output root must be new")
    started_utc, started = utc_now(), time.monotonic()
    seen, maxima, samples = {}, {"rchar": 0, "wchar": 0, "read_bytes": 0, "write_bytes": 0,
                                 "output_bytes": 0, "processes_observed": 0}, 0
    process, trigger, actions, monitor_error = None, None, [], None
    try:
        process = subprocess.Popen(command, stdin=subprocess.DEVNULL, start_new_session=True)
        pgid = process.pid
        while True:
            try:
                totals = sample_group(pgid, seen)
                current_output = output_bytes(output_root)
                samples += 1
                for key in ("rchar", "wchar", "read_bytes", "write_bytes", "processes_observed"):
                    maxima[key] = max(maxima[key], totals[key])
                maxima["output_bytes"] = max(maxima["output_bytes"], current_output)
                trigger = exceeded_limit(totals, current_output, limits)
                if trigger is not None:
                    trigger["at_utc"] = utc_now()
                if trigger is not None or process.poll() is not None:
                    break
            except (OSError, Refused, ValueError) as exc:
                monitor_error = type(exc).__name__ + ": " + str(exc)
                break
            time.sleep(poll_seconds)
        if trigger is not None or monitor_error is not None:
            actions = stop_group(pgid, process, grace_seconds)
        child_code = process.wait() if process.poll() is None else process.returncode
    except BaseException:
        if process is not None and process.poll() is None:
            actions.extend(stop_group(process.pid, process, grace_seconds))
        raise
    status = "limit_exceeded" if trigger else "supervisor_error" if monitor_error else \
             "completed" if child_code == 0 else "child_failed"
    report = {"schema": "skillformer_proc_io_supervisor_receipt_v1", "status": status,
              "started_at_utc": started_utc, "finished_at_utc": utc_now(),
              "elapsed_seconds": round(time.monotonic() - started, 6), "command": command,
              "process_group": pgid, "child_exit_code": child_code,
              "input_size_bytes": input_size_bytes,
              "limit_derivation": {"read_bytes": "3 * input_size_bytes",
                                   "rchar": "8 * input_size_bytes", "output_bytes": "fixed 64 MiB"},
              "limits": limits,
              "poll_seconds": poll_seconds, "termination_grace_seconds": grace_seconds,
              "sampling_limitation": "a process that starts and exits entirely between polls may be missed",
              "max_observed": maxima, "samples": samples, "trigger": trigger,
              "monitor_error": monitor_error, "termination_actions": actions,
              "partial_output_deleted": False, "retry_performed": False}
    write_receipt(record, report)
    return 3 if trigger else 4 if monitor_error else 0 if child_code == 0 else min(125, max(1, child_code))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", required=True)
    parser.add_argument("--output-root", required=True)
    parser.add_argument("--work-root", required=True)
    parser.add_argument("--input-size-bytes", type=int, required=True)
    parser.add_argument("--poll-seconds", type=float, default=0.1)
    parser.add_argument("--term-grace-seconds", type=float, default=5.0)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    try:
        return supervise(command, args.record, args.output_root, args.work_root, args.input_size_bytes,
                         args.poll_seconds, args.term_grace_seconds)
    except (Refused, OSError, ValueError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
