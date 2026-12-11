"""No-root process-session I/O and aggregate-output supervisor for one extraction.

Linux only.  The supervisor starts exactly one command in a fresh session,
polls /proc for that session's original process group, and terminates the whole
group when logical reads, physical reads, or visible bytes under the one new
output root exceed fixed limits derived from the approved input size.  Polling
is an observed-overrun stop mechanism, not an unbreakable kernel byte quota.
It never retries or deletes partial output.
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


IO_KEYS = ("rchar", "wchar", "read_bytes", "write_bytes")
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
    require(os.path.isdir(parent) and os.path.realpath(parent) == parent,
            what + " parent must be a plain directory")
    return path


def proc_identity(pid):
    with open("/proc/%d/stat" % pid, "r", encoding="ascii") as handle:
        raw = handle.read()
    end = raw.rfind(")")
    require(end > 0, "malformed /proc stat for pid %d" % pid)
    fields = raw[end + 2:].split()
    require(len(fields) > 19, "short /proc stat for pid %d" % pid)
    return int(fields[2]), int(fields[3]), int(fields[19]), fields[0]  # pgrp, session, starttime, state


def proc_io(pid):
    values = {}
    with open("/proc/%d/io" % pid, "r", encoding="ascii") as handle:
        for line in handle:
            key, value = line.split(":", 1)
            values[key] = int(value.strip())
    require(all(key in values for key in IO_KEYS), "short /proc io for pid %d" % pid)
    return {key: values[key] for key in IO_KEYS}


def aggregate_rows(rows):
    """One instantaneous sum; waited-child I/O must not be retained separately."""
    return {key: sum(row[key] for row in rows) for key in IO_KEYS}


def sample_group(pgid, observed, previous_live):
    """Sample the original session/group and recheck identity after reading io.

    /proc/<pid>/io can transfer a waited child's counters to its parent.  The
    correct group quantity is therefore the instantaneous sum of current group
    members, followed by a maximum across samples--not a sum of per-PID maxima.
    """
    rows, live = [], {}
    with os.scandir("/proc") as entries:
        for entry in entries:
            if not entry.name.isdigit():
                continue
            pid = int(entry.name)
            try:
                before = proc_identity(pid)
            except (FileNotFoundError, ProcessLookupError):
                continue
            except PermissionError as exc:
                if pid in previous_live:
                    raise Refused("lost permission to meter known group pid %d" % pid) from exc
                continue  # an unrelated hidepid entry; group membership was never established
            group, session, starttime, state = before
            if group != pgid or session != pgid:
                continue
            identity = "%d:%d" % (pid, starttime)
            if state == "Z":
                observed.add(identity)
                continue  # a zombie cannot perform further I/O and is not an active cleanup blocker
            try:
                counters = proc_io(pid)
            except (FileNotFoundError, ProcessLookupError):
                continue
            except PermissionError as exc:
                time.sleep(0.002)  # a just-signalled task can become a zombie between stat and io
                try:
                    current = proc_identity(pid)
                except (FileNotFoundError, ProcessLookupError):
                    continue
                if current[:3] == before[:3] and current[3] == "Z":
                    observed.add(identity)
                    continue
                if current[:3] != before[:3]:
                    continue
                try:
                    counters = proc_io(pid)
                except (FileNotFoundError, ProcessLookupError):
                    continue
                except PermissionError as retry_exc:
                    raise Refused("cannot meter known group pid %d" % pid) from retry_exc
                before = current
            try:
                after = proc_identity(pid)
            except (FileNotFoundError, ProcessLookupError):
                continue
            except PermissionError as exc:
                raise Refused("cannot recheck known group pid %d" % pid) from exc
            if after[:3] != before[:3]:  # exited/PID reused between stat and io; do not misattribute
                continue
            observed.add(identity)
            rows.append(counters)
            if after[3] != "Z":
                live[pid] = identity
    totals = aggregate_rows(rows)
    totals["processes_observed"] = len(observed)
    totals["processes_live"] = len(live)
    return totals, live


def _walk_error(exc):
    raise Refused("cannot enumerate output root: %s" % exc) from exc


def _output_bytes_once(root):
    if not os.path.lexists(root):
        return 0
    require(os.path.isdir(root) and not os.path.islink(root) and os.path.realpath(root) == root,
            "output root became a link or non-directory")
    total = 0
    for base, dirs, files in os.walk(root, topdown=True, followlinks=False, onerror=_walk_error):
        require(os.path.realpath(base) == base, "linked directory under output root")
        for name in dirs:
            path = os.path.join(base, name)
            info = os.lstat(path)
            require(stat.S_ISDIR(info.st_mode) and not os.path.islink(path),
                    "linked or non-directory entry under output root")
        for name in files:
            path = os.path.join(base, name)
            info = os.lstat(path)
            require(stat.S_ISREG(info.st_mode) and not stat.S_ISLNK(info.st_mode) and info.st_nlink == 1,
                    "linked or non-regular output entry")
            total += info.st_size
    return total


def output_bytes(root):
    """Retry one rename race; persistent enumeration failure is fail-closed."""
    try:
        return _output_bytes_once(root)
    except FileNotFoundError:
        return _output_bytes_once(root)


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


def update_maxima(maxima, totals, current_output):
    for key in IO_KEYS + ("processes_observed",):
        maxima[key] = max(maxima[key], totals[key])
    maxima["output_bytes"] = max(maxima["output_bytes"], current_output)


def send_group_signal(pgid, sig, actions):
    try:
        os.killpg(pgid, sig)
        actions.append({"signal": signal.Signals(sig).name, "at_utc": utc_now()})
        return True
    except ProcessLookupError:
        return False


def terminate_and_measure(pgid, process, output_root, observed, previous_live, maxima,
                          samples, poll_seconds, grace_seconds):
    """Terminate the whole original group while continuing best-effort metering."""
    actions, errors = [], []
    send_group_signal(pgid, signal.SIGTERM, actions)
    deadline = time.monotonic() + grace_seconds
    live = previous_live
    while time.monotonic() < deadline:
        process.poll()  # reap the leader if it has exited
        try:
            totals, live = sample_group(pgid, observed, live)
            current_output = output_bytes(output_root)
            samples += 1
            update_maxima(maxima, totals, current_output)
            if not live:
                break
        except (OSError, Refused, ValueError) as exc:
            errors.append(type(exc).__name__ + ": " + str(exc))
            break  # inability to prove group exit escalates immediately to KILL
        time.sleep(poll_seconds)
    if live:
        send_group_signal(pgid, signal.SIGKILL, actions)
        kill_deadline = time.monotonic() + max(1.0, poll_seconds * 3)
        while time.monotonic() < kill_deadline:
            process.poll()
            try:
                totals, live = sample_group(pgid, observed, live)
                current_output = output_bytes(output_root)
                samples += 1
                update_maxima(maxima, totals, current_output)
                if not live:
                    break
            except (OSError, Refused, ValueError) as exc:
                errors.append(type(exc).__name__ + ": " + str(exc))
                break
            time.sleep(poll_seconds)
    try:
        process.wait(timeout=max(1.0, grace_seconds))
    except subprocess.TimeoutExpired:
        errors.append("leader wait timed out after group termination")
        actions.append({"signal": "WAIT_TIMEOUT", "at_utc": utc_now()})
    if live:
        errors.append("active process-group members remained after SIGKILL observation window")
    return actions, errors, samples, live


def write_receipt(path, report):
    data = (json.dumps(report, sort_keys=True, indent=2) + "\n").encode("utf-8")
    pending = path + ".pending"
    with open(pending, "xb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(pending, path)


def supervise(command, record, output_root, work_root, input_size_bytes,
              poll_seconds=0.1, grace_seconds=5.0):
    require(sys.platform.startswith("linux") and os.path.isdir("/proc"), "Linux /proc is required")
    require(command and all(isinstance(item, str) and item for item in command), "a non-empty argv command is required")
    require(0.02 <= poll_seconds <= 1.0 and 0.1 <= grace_seconds <= 30.0,
            "invalid polling/grace interval")
    limits = derived_limits(input_size_bytes)
    record = plain_parent(record, work_root, "record")
    output_root = plain_parent(output_root, work_root, "output root")
    require(not os.path.lexists(record) and not os.path.lexists(record + ".pending"),
            "record path already exists")
    require(not os.path.lexists(output_root), "output root must be new")
    started_utc, started = utc_now(), time.monotonic()
    observed, live = set(), {}
    maxima = {key: 0 for key in IO_KEYS + ("output_bytes", "processes_observed")}
    samples, process, trigger, monitor_error = 0, None, None, None
    actions, termination_errors = [], []
    try:
        process = subprocess.Popen(command, stdin=subprocess.DEVNULL, start_new_session=True)
        pgid = process.pid
        while True:
            leader_code = process.poll()
            try:
                totals, live = sample_group(pgid, observed, live)
                current_output = output_bytes(output_root)
                samples += 1
                update_maxima(maxima, totals, current_output)
                trigger = exceeded_limit(totals, current_output, limits)
                if trigger is not None:
                    trigger["at_utc"] = utc_now()
                    break
                if leader_code is not None:
                    if live:
                        monitor_error = "leader exited while original process-group members remained"
                    break
                if samples > 1 and not live:
                    monitor_error = "original process group disappeared while leader was still running"
                    break
            except (OSError, Refused, ValueError) as exc:
                monitor_error = type(exc).__name__ + ": " + str(exc)
                break
            time.sleep(poll_seconds)
        if trigger is not None or monitor_error is not None:
            actions, termination_errors, samples, live = terminate_and_measure(
                pgid, process, output_root, observed, live, maxima, samples, poll_seconds, grace_seconds)
        child_code = process.wait() if process.poll() is None else process.returncode
    except BaseException:
        if process is not None:
            send_group_signal(process.pid, signal.SIGKILL, actions)
            try:
                process.wait(timeout=1.0)
            except (subprocess.TimeoutExpired, ProcessLookupError):
                pass
        raise
    if termination_errors and monitor_error is None:
        monitor_error = "termination metering incomplete: " + "; ".join(termination_errors)
    elif termination_errors:
        monitor_error += "; termination metering incomplete: " + "; ".join(termination_errors)
    status = ("limit_exceeded" if trigger and not termination_errors else
              "supervisor_error" if monitor_error else
              "completed" if child_code == 0 else "child_failed")
    report = {"schema": "skillformer_proc_io_supervisor_receipt_v2", "status": status,
              "started_at_utc": started_utc, "finished_at_utc": utc_now(),
              "elapsed_seconds": round(time.monotonic() - started, 6), "command": command,
              "process_group": pgid, "session": pgid, "child_exit_code": child_code,
              "input_size_bytes": input_size_bytes,
              "limit_derivation": {"read_bytes": "3 * input_size_bytes",
                                   "rchar": "8 * input_size_bytes", "output_bytes": "fixed 64 MiB"},
              "limits": limits, "poll_seconds": poll_seconds,
              "termination_grace_seconds": grace_seconds,
              "sampling_limitations": [
                  "polling stops only after an overrun is observed; it is not an unbreakable kernel byte quota",
                  "sampling interval includes scan time and scheduler delay, so no fixed maximum overshoot is claimed",
                  "a process that starts and exits entirely between polls may be missed",
                  "an unobserved hidepid entry cannot be classified, but every established same-session member is fail-closed"
              ],
              "aggregation": "maximum over instantaneous process-group sums; avoids waited-child double counting",
              "max_observed": maxima, "samples": samples, "trigger": trigger,
              "monitor_error": monitor_error, "termination_actions": actions,
              "termination_metering_errors": termination_errors,
              "group_members_remaining_after_cleanup": len(live),
              "partial_output_deleted": False, "retry_performed": False}
    write_receipt(record, report)
    return 3 if status == "limit_exceeded" else 4 if status == "supervisor_error" else \
        0 if child_code == 0 else min(125, max(1, child_code))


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
