"""Final-accounting process supervisor v9 for one formal extraction.

Version 9 keeps the v5 final accounting and receipt schema, the v6 path where SIGTERM to
the supervisor stops the extraction's own process group, and the v7 rule that the exited
group leader stays an unreaped zombie until the last group signal has been sent.  A zombie
holds its PID and process group number, so no signal can reach a reused number.  Polling
tolerates a process that is on its way out when /proc denies its counters, but that process
stays present until it can be waited for, and finalization fails if a direct child remains.

Linux only. Polling is used solely for an early-stop signal. Completion uses
waitid(WNOWAIT), a pre-opened /proc/PID/io descriptor, and wait4 rusage before
the child is reaped. The supervisor is a child subreaper so an orphaned Python
resource tracker can be measured and reaped separately. No wait is unbounded.
"""
from __future__ import annotations

import argparse
import ctypes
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
PR_SET_CHILD_SUBREAPER = 36
ENVIRONMENT_PHYSICAL_ALLOWANCE = 2 * 1024 * 1024 * 1024
ENVIRONMENT_LOGICAL_ALLOWANCE = 512 * 1024 * 1024
MAX_METERED_IDENTITIES = 128


def require(condition, message):
    if not condition:
        raise Refused(message)


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def plain_parent(path, root, what):
    require(isinstance(path, str) and os.path.isabs(path) and os.path.normpath(path) == path,
            what + " must be absolute and normalized")
    root = os.path.abspath(root)
    require(os.path.isdir(root) and os.path.realpath(root) == root,
            "allowed work root must be a plain directory")
    require(os.path.commonpath((path, root)) == root, what + " is outside the allowed work root")
    parent = os.path.dirname(path)
    require(os.path.isdir(parent) and os.path.realpath(parent) == parent,
            what + " parent must be a plain directory")
    return path


def enable_subreaper():
    libc = ctypes.CDLL(None, use_errno=True)
    result = libc.prctl(PR_SET_CHILD_SUBREAPER, 1, 0, 0, 0)
    if result != 0:
        error = ctypes.get_errno()
        raise OSError(error, os.strerror(error))


def proc_identity(pid):
    with open("/proc/%d/stat" % pid, "r", encoding="ascii") as handle:
        raw = handle.read()
    end = raw.rfind(")")
    require(end > 0, "malformed /proc stat for pid %d" % pid)
    fields = raw[end + 2:].split()
    require(len(fields) > 19, "short /proc stat for pid %d" % pid)
    return {"pid": pid, "state": fields[0], "ppid": int(fields[1]), "pgrp": int(fields[2]),
            "session": int(fields[3]), "starttime": int(fields[19])}


def exit_stage(pid):
    """Where a process stands when /proc denied its counters.  The kernel treats a process
    with no memory as owned by root.  "releasing" does no more user I/O, but it cannot be
    waited for yet, so it is still present; only "zombie" and "gone" are finished."""
    try:
        with open("/proc/%d/stat" % pid, "r", encoding="ascii") as handle:
            raw = handle.read()
    except (FileNotFoundError, ProcessLookupError):
        return "gone"
    fields = raw[raw.rfind(")") + 2:].split()
    if fields[0] == "Z":
        return "zombie"
    return "releasing" if fields[20] == "0" and fields[21] == "0" else "live"


def identity_key(row):
    return "%d:%d" % (row["pid"], row["starttime"])


def parse_io(text, pid):
    values = {}
    for line in text.splitlines():
        key, value = line.split(":", 1)
        values[key] = int(value.strip())
    require(all(key in values for key in IO_KEYS), "short /proc io for pid %d" % pid)
    return {key: values[key] for key in IO_KEYS}


def open_meter(row, handles):
    key = identity_key(row)
    if key in handles:
        return key
    require(len(handles) < MAX_METERED_IDENTITIES, "too many process identities for fixed metering budget")
    handle = open("/proc/%d/io" % row["pid"], "r", encoding="ascii")
    handles[key] = {"pid": row["pid"], "starttime": row["starttime"], "handle": handle}
    return key


def read_meter(entry):
    entry["handle"].seek(0)
    return parse_io(entry["handle"].read(), entry["pid"])


def aggregate(rows):
    return {key: sum(row[key] for row in rows) for key in IO_KEYS}


def sample_group(pgid, handles, observed):
    rows, live = [], {}
    known_pids = {entry["pid"] for entry in handles.values()}
    with os.scandir("/proc") as entries:
        for entry in entries:
            if not entry.name.isdigit():
                continue
            pid = int(entry.name)
            try:
                before = proc_identity(pid)
            except PermissionError as exc:
                if pid in known_pids:
                    raise Refused("lost /proc stat access for previously metered pid %d" % pid) from exc
                continue
            except (FileNotFoundError, ProcessLookupError):
                continue
            if before["pgrp"] != pgid or before["session"] != pgid:
                continue
            try:
                key = open_meter(before, handles)
                counters = read_meter(handles[key])
                after = proc_identity(pid)
            except (FileNotFoundError, ProcessLookupError):
                continue
            except PermissionError:
                # The kernel denies /proc/PID/io once a process has released its memory, which
                # a short-lived child can be seen doing before it is a zombie, and for a zombie
                # GNU timeout made non-dumpable.  This sample does not count it, which only
                # affects the early stop.  A denied process that still holds memory is a failure.
                stage = exit_stage(pid)
                if stage == "live":
                    raise
                if stage == "releasing":
                    live[pid] = identity_key(before)
                continue
            require(identity_key(after) == key and after["pgrp"] == pgid and after["session"] == pgid,
                    "process identity changed during /proc sample")
            observed.add(key)
            rows.append(counters)
            if after["state"] != "Z":
                live[pid] = key
    totals = aggregate(rows)
    totals.update(processes_observed=len(observed), processes_live=len(live))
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
            info = os.lstat(os.path.join(base, name))
            require(stat.S_ISDIR(info.st_mode), "non-directory entry under output root")
        for name in files:
            info = os.lstat(os.path.join(base, name))
            require(stat.S_ISREG(info.st_mode) and not stat.S_ISLNK(info.st_mode) and info.st_nlink == 1,
                    "linked or non-regular output entry")
            total += info.st_size
    return total


def output_bytes(root):
    try:
        return _output_bytes_once(root)
    except FileNotFoundError:
        return _output_bytes_once(root)


def derived_limits(shard_bytes, map_bytes, output_bytes_limit):
    require(type(shard_bytes) is int and shard_bytes > 0, "positive integer shard bytes required")
    require(type(map_bytes) is int and map_bytes > 0, "positive integer map bytes required")
    require(type(output_bytes_limit) is int and output_bytes_limit > 0,
            "positive integer output bytes limit required")
    return {"read_bytes": shard_bytes + map_bytes + ENVIRONMENT_PHYSICAL_ALLOWANCE,
            "rchar": 4 * (shard_bytes + map_bytes) + ENVIRONMENT_LOGICAL_ALLOWANCE,
            "output_bytes": output_bytes_limit}


def exceeded_limit(totals, current_output, limits):
    for key in ("read_bytes", "rchar"):
        if totals[key] > limits[key]:
            return {"kind": key, "limit": limits[key], "observed": totals[key]}
    if current_output > limits["output_bytes"]:
        return {"kind": "output_bytes", "limit": limits["output_bytes"], "observed": current_output}
    return None


def update_polling_max(maxima, totals, current_output):
    for key in IO_KEYS + ("processes_observed",):
        maxima[key] = max(maxima[key], totals[key])
    maxima["output_bytes"] = max(maxima["output_bytes"], current_output)


def peek_exit(pid):
    return os.waitid(os.P_PID, pid, os.WEXITED | os.WNOHANG | os.WNOWAIT)


def read_pid_max():
    try:
        with open("/proc/sys/kernel/pid_max", "r", encoding="ascii") as handle:
            value = int(handle.read().strip())
        if value <= 0:
            raise ValueError("pid_max must be positive")
        return value, None
    except Exception as exc:
        return None, "%s: %s" % (type(exc).__name__, exc)


def signal_group(pgid, sig, actions, errors):
    row = {"signal": signal.Signals(sig).name, "at_utc": utc_now()}
    try:
        os.killpg(pgid, sig)
        row["delivered"] = True
        actions.append(row)
        return True
    except ProcessLookupError:
        row.update(delivered=False, result="process_group_not_found")
        actions.append(row)
        return False
    except OSError as exc:
        row.update(delivered=False, error_type=type(exc).__name__, error=str(exc))
        actions.append(row)
        errors.append("signal %s to process group %d failed: %s: %s" %
                      (row["signal"], pgid, type(exc).__name__, exc))
        return False


def bounded_wait_for_leader(pid, deadline, poll_seconds):
    while time.monotonic() < deadline:
        info = peek_exit(pid)
        if info is not None:
            return info
        time.sleep(min(poll_seconds, max(0.0, deadline - time.monotonic())))
    return None


def final_io_for_pid(pid, handles):
    identity = proc_identity(pid)
    key = identity_key(identity)
    require(key in handles, "no pre-opened /proc io descriptor for final pid %d" % pid)
    return key, read_meter(handles[key]), identity


def reap_final(pid, handles, pgid):
    info = peek_exit(pid)
    require(info is not None and info.si_pid == pid, "waitid(WNOWAIT) did not expose exited pid %d" % pid)
    key, counters, identity = final_io_for_pid(pid, handles)
    require(identity["pgrp"] == pgid and identity["session"] == pgid and identity["state"] == "Z",
            "final process identity/session/state differs")
    waited, status, usage = os.wait4(pid, os.WNOHANG)
    require(waited == pid, "wait4 did not immediately reap WNOWAIT pid %d" % pid)
    exit_code = os.waitstatus_to_exitcode(status)
    crosscheck = ("both_zero" if counters["read_bytes"] == 0 and usage.ru_inblock == 0 else
                  "both_nonzero" if counters["read_bytes"] > 0 and usage.ru_inblock > 0 else "zero_nonzero_mismatch")
    return {"pid": pid, "identity": key, "exit_code": exit_code, "wait_status": status,
            "proc_io": counters, "wait4": {"ru_inblock": usage.ru_inblock,
                                             "ru_oublock": usage.ru_oublock,
                                             "ru_maxrss_kib": usage.ru_maxrss},
            "physical_io_crosscheck": crosscheck,
            "final_measurement": "waitid_WNOWAIT + preopened_/proc/PID/io + wait4_before_reap"}


def direct_child_pids():
    me, found = os.getpid(), []
    with os.scandir("/proc") as entries:
        for entry in entries:
            if not entry.name.isdigit():
                continue
            try:
                if proc_identity(int(entry.name))["ppid"] == me:
                    found.append(int(entry.name))
            except (FileNotFoundError, ProcessLookupError, PermissionError, Refused):
                continue
    return found


def reap_ready_children(handles, pgid, final_records, errors, keep_pid=None):
    """Reap exited children one by one, leaving ``keep_pid`` unreaped."""
    for pid in direct_child_pids():
        if pid == keep_pid:
            continue
        try:
            info = os.waitid(os.P_PID, pid, os.WEXITED | os.WNOHANG | os.WNOWAIT)
        except ChildProcessError:
            continue
        if info is None:
            continue
        try:
            final_records.append(reap_final(pid, handles, pgid))
        except BaseException as exc:
            errors.append("final measurement failed for pid %d: %s: %s" % (pid, type(exc).__name__, exc))
            try:
                os.wait4(pid, os.WNOHANG)
            except (ChildProcessError, OSError):
                pass


def write_receipt(path, report):
    data = (json.dumps(report, sort_keys=True, indent=2) + "\n").encode("utf-8")
    pending = path + ".pending"
    with open(pending, "xb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(pending, path)


def supervise(command, record, output_root, work_root, shard_bytes, map_bytes, output_bytes_limit,
              poll_seconds=0.1, term_grace_seconds=5.0, residual_grace_seconds=2.0,
              kill_grace_seconds=2.0):
    require(sys.platform.startswith("linux") and os.path.isdir("/proc"), "Linux /proc is required")
    require(command and all(isinstance(item, str) and item for item in command), "a non-empty argv command is required")
    require(0.02 <= poll_seconds <= 1.0 and 0.1 <= term_grace_seconds <= 30.0,
            "invalid poll/TERM grace")
    require(0.1 <= residual_grace_seconds <= 10.0 and 0.1 <= kill_grace_seconds <= 10.0,
            "invalid residual/KILL grace")
    limits = derived_limits(shard_bytes, map_bytes, output_bytes_limit)
    record = plain_parent(record, work_root, "record")
    output_root = plain_parent(output_root, work_root, "output root")
    require(not os.path.lexists(record) and not os.path.lexists(record + ".pending"), "record already exists")
    require(not os.path.lexists(output_root), "output root must be new")

    started_utc, started = utc_now(), time.monotonic()
    handles, observed, live = {}, set(), {}
    polling_max = {key: 0 for key in IO_KEYS + ("output_bytes", "processes_observed")}
    samples, process, pgid, leader_pid = 0, None, None, None
    early_trigger, final_trigger, monitor_error = None, None, None
    errors, actions, final_records = [], [], []
    leader_exit_code, residual_grace_observed = None, 0.0
    group_clear = False
    pid_max, pid_max_read_error = read_pid_max()
    termination = {"requested": False}
    leader_reaped = False

    def reap_leader():
        """Runs after the last group signal: from here on the group number is not ours."""
        nonlocal leader_exit_code, leader_reaped
        if leader_reaped or leader_pid is None or peek_exit(leader_pid) is None:
            return
        try:
            leader_record = reap_final(leader_pid, handles, pgid)
            final_records.append(leader_record)
            leader_exit_code = leader_record["exit_code"]
            process.returncode = leader_exit_code
            leader_reaped = True
        except BaseException as exc:
            errors.append("leader final measurement failed: %s: %s" % (type(exc).__name__, exc))
            try:
                waited, status, _ = os.wait4(leader_pid, os.WNOHANG)
                if waited == leader_pid:
                    leader_reaped = True
                    leader_exit_code = os.waitstatus_to_exitcode(status)
                    process.returncode = leader_exit_code
            except (ChildProcessError, OSError):
                pass

    def request_termination(_signum, _frame):
        termination["requested"] = True

    signal.signal(signal.SIGTERM, request_termination)

    try:
        enable_subreaper()
        process = subprocess.Popen(command, stdin=subprocess.DEVNULL, start_new_session=True)
        leader_pid = pgid = process.pid
        leader_identity = proc_identity(leader_pid)
        require(leader_identity["pgrp"] == pgid and leader_identity["session"] == pgid,
                "new child did not enter its fixed session/process group")
        open_meter(leader_identity, handles)  # must exist before the leader can become a zombie

        while True:
            if peek_exit(leader_pid) is not None:
                break
            if termination["requested"]:
                monitor_error = "external termination requested by SIGTERM"
                break
            try:
                totals, live = sample_group(pgid, handles, observed)
                current_output = output_bytes(output_root)
                samples += 1
                update_polling_max(polling_max, totals, current_output)
                early_trigger = exceeded_limit(totals, current_output, limits)
                if early_trigger is not None:
                    early_trigger["at_utc"] = utc_now()
                    break
            except BaseException as exc:
                monitor_error = "polling failure: %s: %s" % (type(exc).__name__, exc)
                break
            time.sleep(poll_seconds)

        if early_trigger is not None or monitor_error is not None:
            signal_group(pgid, signal.SIGTERM, actions, errors)  # unconditional; never gated by a sampled live set
            exit_info = bounded_wait_for_leader(leader_pid, time.monotonic() + term_grace_seconds, poll_seconds)
            if exit_info is None or monitor_error is not None:
                # A sampling failure cannot establish that only the leader existed.
                # After the bounded TERM wait, KILL the group unconditionally.
                signal_group(pgid, signal.SIGKILL, actions, errors)  # unconditional after bounded TERM wait
                if exit_info is None:
                    exit_info = bounded_wait_for_leader(
                        leader_pid, time.monotonic() + kill_grace_seconds, poll_seconds)
            if exit_info is None:
                errors.append("leader did not become waitable within TERM+KILL deadlines")


        # The subreaper now owns any orphaned resource tracker. Give it a short,
        # measured natural-exit grace, then fail closed and terminate leftovers.
        grace_started = time.monotonic()
        residual_deadline = grace_started + residual_grace_seconds
        cleanup_sample_failed = False
        term_sent = False
        while time.monotonic() < residual_deadline:
            reap_ready_children(handles, pgid, final_records, errors, keep_pid=leader_pid)
            try:
                _, live = sample_group(pgid, handles, observed)
                group_clear = not bool(live)
            except BaseException as exc:
                errors.append("residual group measurement failed: %s: %s" % (type(exc).__name__, exc))
                group_clear = False
                cleanup_sample_failed = True
                signal_group(pgid, signal.SIGTERM, actions, errors)
                term_sent = True
                break
            if group_clear:
                break
            time.sleep(poll_seconds)
        residual_grace_observed = time.monotonic() - grace_started

        if not group_clear:
            if not cleanup_sample_failed:
                errors.append("active descendants exceeded residual grace")
            if not term_sent:
                signal_group(pgid, signal.SIGTERM, actions, errors)
                term_sent = True
            term_deadline = time.monotonic() + min(1.0, term_grace_seconds)
            while time.monotonic() < term_deadline:
                reap_ready_children(handles, pgid, final_records, errors, keep_pid=leader_pid)
                try:
                    _, live = sample_group(pgid, handles, observed)
                    group_clear = not bool(live)
                except BaseException as exc:
                    errors.append("TERM-grace group measurement failed: %s: %s" %
                                  (type(exc).__name__, exc))
                    group_clear = False
                    cleanup_sample_failed = True
                    signal_group(pgid, signal.SIGTERM, actions, errors)
                if group_clear and not cleanup_sample_failed:
                    break
                time.sleep(min(poll_seconds, max(0.0, term_deadline - time.monotonic())))

            if cleanup_sample_failed or not group_clear:
                # A sampling failure can never prove the group clear.  After the
                # bounded TERM grace, SIGKILL is mandatory even if a later sample
                # happened to observe no live member.
                signal_group(pgid, signal.SIGKILL, actions, errors)
                group_clear = False
                post_kill_sample_failed = False
                kill_deadline = time.monotonic() + kill_grace_seconds
                while time.monotonic() < kill_deadline:
                    reap_ready_children(handles, pgid, final_records, errors, keep_pid=leader_pid)
                    try:
                        _, live = sample_group(pgid, handles, observed)
                        group_clear = not bool(live)
                    except BaseException as exc:
                        errors.append("post-KILL group measurement failed: %s: %s" %
                                      (type(exc).__name__, exc))
                        group_clear = False
                        post_kill_sample_failed = True
                        signal_group(pgid, signal.SIGTERM, actions, errors)
                        break
                    if group_clear:
                        break
                    time.sleep(min(poll_seconds, max(0.0, kill_deadline - time.monotonic())))

                if post_kill_sample_failed:
                    # The post-KILL sample also failed: honor the same rule once
                    # more with a bounded wait and an unconditional final KILL.
                    retry_deadline = time.monotonic() + min(1.0, term_grace_seconds)
                    while time.monotonic() < retry_deadline:
                        reap_ready_children(handles, pgid, final_records, errors, keep_pid=leader_pid)
                        time.sleep(min(poll_seconds, max(0.0, retry_deadline - time.monotonic())))
                    signal_group(pgid, signal.SIGKILL, actions, errors)
                    group_clear = False

        reap_leader()
        reap_ready_children(handles, pgid, final_records, errors)
        unreaped = direct_child_pids()
        if unreaped:
            errors.append("final measurement incomplete: direct children remain: %s" % sorted(unreaped))
        if not group_clear:
            errors.append("process group was not confirmed clear after bounded cleanup")
    except BaseException as exc:
        errors.append("supervisor failure: %s: %s" % (type(exc).__name__, exc))
        if pgid is not None and not leader_reaped:
            signal_group(pgid, signal.SIGTERM, actions, errors)
            time.sleep(min(0.1, term_grace_seconds))
            signal_group(pgid, signal.SIGKILL, actions, errors)
        if leader_pid is not None and not leader_reaped:
            bounded_wait_for_leader(leader_pid, time.monotonic() + kill_grace_seconds, poll_seconds)
            reap_leader()
        if pgid is not None:
            try:
                reap_ready_children(handles, pgid, final_records, errors)
            except BaseException as final_exc:
                errors.append("failure-path child reap failed: %s: %s" %
                              (type(final_exc).__name__, final_exc))

    try:
        final_output = output_bytes(output_root)
    except BaseException as exc:
        final_output = None
        errors.append("final output measurement failed: %s: %s" % (type(exc).__name__, exc))
    final_io = aggregate([row["proc_io"] for row in final_records]) if final_records else {key: 0 for key in IO_KEYS}
    if final_records:
        final_trigger = exceeded_limit(final_io, final_output if final_output is not None else 0, limits)
        if final_trigger is not None:
            final_trigger["at_utc"] = utc_now()
    else:
        errors.append("no complete waitid/proc-io/wait4 final measurement record")
    crosschecks = [row["physical_io_crosscheck"] for row in final_records]
    if any(value == "zero_nonzero_mismatch" for value in crosschecks):
        errors.append("wait4 ru_inblock and final /proc read_bytes disagree on zero versus nonzero")
    if leader_exit_code is None:
        errors.append("leader exit code unavailable after bounded finalization")

    final_error_markers = ("final measurement", "final output measurement",
                           "no complete waitid/proc-io/wait4", "wait4 ru_inblock",
                           "leader exit code unavailable")
    final_measurement_error = any(any(marker in row for marker in final_error_markers)
                                  for row in errors)

    if errors or monitor_error:
        status, exit_code = "supervisor_error", 4
    elif early_trigger is not None or final_trigger is not None:
        status, exit_code = "limit_exceeded", 3
    elif leader_exit_code == 0:
        status, exit_code = "completed", 0
    else:
        status, exit_code = "child_failed", min(125, max(1, leader_exit_code))
    report = {"schema": "skillformer_proc_io_supervisor_receipt_v5", "status": status,
              "started_at_utc": started_utc, "finished_at_utc": utc_now(),
              "elapsed_seconds": round(time.monotonic() - started, 6), "command": command,
              "leader_pid": leader_pid, "process_group": pgid, "session": pgid,
              "leader_exit_code": leader_exit_code, "shard_bytes": shard_bytes, "map_bytes": map_bytes,
              "limit_derivation": {"read_bytes": "shard_bytes + map_bytes + fixed 2 GiB environment allowance",
                                   "rchar": "4 * (shard_bytes + map_bytes) + fixed 512 MiB environment allowance",
                                    "output_bytes": "caller-supplied positive integer visible-output cap"},
              "limits": limits, "polling_role": "early stop only; never the completion measurement",
              "poll_seconds": poll_seconds, "polling_samples": samples, "polling_max_observed": polling_max,
              "early_stop_trigger": early_trigger, "final_cumulative": final_io,
              "final_output_bytes": final_output, "final_limit_trigger": final_trigger,
              "final_records": final_records,
              "wait4_crosscheck_note": "ru_inblock counts block input operations, not bytes; only zero/nonzero consistency is gated",
              "final_measurement_complete": group_clear and bool(final_records) and not final_measurement_error,
              "final_measurement_error": final_measurement_error, "group_clear": group_clear,
              "pid_max": pid_max, "pid_max_read_error": pid_max_read_error,
              "subreaper_enabled": True, "residual_grace_seconds": residual_grace_seconds,
              "residual_grace_observed_seconds": round(residual_grace_observed, 6),
              "termination_actions": actions, "monitor_error": monitor_error, "errors": errors,
              "sampling_limitations": [
                  "polling sums are non-atomic and can transiently double-count or miss a wait transfer",
                  "polling is used only to stop early; final verdict uses waitid/proc-io/wait4 records",
                  "a descendant never observed before becoming an adopted zombie has no pre-opened io descriptor and fails closed",
                  "killpg targets a numeric process-group ID; the exited leader stays unreaped until after the last group signal, so that ID cannot be reused while signals can still be sent; if the leader never becomes waitable, it is still alive and still holds the ID"
              ],
              "killpg_pid_reuse_risk_disclosed": True,
              "partial_output_deleted": False, "retry_performed": False}
    try:
        write_receipt(record, report)
    finally:
        for entry in handles.values():
            try:
                entry["handle"].close()
            except OSError:
                pass
    return exit_code


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", required=True)
    parser.add_argument("--output-root", required=True)
    parser.add_argument("--work-root", required=True)
    parser.add_argument("--shard-bytes", type=int, required=True)
    parser.add_argument("--map-bytes", type=int, required=True)
    parser.add_argument("--output-bytes-limit", type=int, required=True)
    parser.add_argument("--poll-seconds", type=float, default=0.1)
    parser.add_argument("--term-grace-seconds", type=float, default=5.0)
    parser.add_argument("--residual-grace-seconds", type=float, default=2.0)
    parser.add_argument("--kill-grace-seconds", type=float, default=2.0)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    try:
        return supervise(command, args.record, args.output_root, args.work_root,
                         args.shard_bytes, args.map_bytes, args.output_bytes_limit, args.poll_seconds,
                         args.term_grace_seconds, args.residual_grace_seconds, args.kill_grace_seconds)
    except (Refused, OSError, ValueError) as exc:
        print("REFUSED before receipt path became usable: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())



