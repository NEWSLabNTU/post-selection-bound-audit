"""Bounded supervisor-only census and cleanup. No change to watchdog/readback scans."""
from __future__ import annotations

import os
import re
import signal
import time
from collections import deque
from pathlib import Path

import a4_detached_process_v3 as proc

UNKNOWN_DETAIL_CAP = 128
TRACE_BYTES = 36 << 10


def scan(scope, deadline, *, root=Path("/proc"), uid=None, session=None, task_session=None):
    """Preserve the v3 census semantics and separately retain safe unknown identities."""
    uid = os.getuid() if uid is None else uid
    rows, excluded, details = [], [], []
    unreadable = unknown = 0

    def record_unknown(pid=None, identity=None):
        nonlocal unknown
        unknown += 1
        if len(details) < UNKNOWN_DETAIL_CAP:
            details.append(dict(pid=pid, comm=None, ppid=None, starttime=None) if identity is None else
                           {key: identity[key] for key in proc.EXCLUDED_FIELDS})

    try:
        kernel = proc.bounded_file(root / "stat", proc.PROC_CAP, deadline)
        boot = int(re.search(rb"(?m)^btime (\d+)$", kernel).group(1))
        ticks = os.sysconf("SC_CLK_TCK")
        for path in root.iterdir():
            if not path.name.isdecimal():
                proc.before(deadline)
                continue
            pid, row = int(path.name), None
            try:
                proc.before(deadline)
                if uid not in proc.owner(path, deadline)[:2]:
                    continue
                row = proc.proc_stat(path, deadline)
                if session is not None and row["session"] != session:
                    continue
                try:
                    env = proc.bounded_file(path / "environ", proc.PROC_CAP, deadline)
                except TimeoutError:
                    raise
                except (OSError, ValueError):
                    env = None
                check = proc.proc_stat(path, deadline)
                if not proc.same_instance(row, check):
                    record_unknown(pid, row)
                elif env is None:
                    if proc.MARKER in scope:
                        unrelated = task_session is not None and check["session"] != task_session
                    else:
                        unrelated = not check["comm"].startswith("python")
                    if unrelated:
                        excluded.append({key: check[key] for key in proc.EXCLUDED_FIELDS})
                    else:
                        unreadable += 1
                elif proc.matches(env, scope):
                    started = boot + row["starttime"] / ticks
                    row.update(started_at_epoch=started, etime=max(0.0, time.time() - started))
                    rows.append(row)
                elif row["state"] == "Z" and row["session"] in (session, task_session):
                    record_unknown(pid, row)
            except TimeoutError:
                record_unknown(pid, row)
                break
            except (OSError, IndexError, ValueError):
                record_unknown(pid, row)
    except (TimeoutError, OSError, AttributeError, ValueError):
        record_unknown()
    census = {"matches": sorted(rows, key=lambda row: row["pid"]), "unreadable": unreadable,
              "unknown": unknown, "excluded": sorted(excluded, key=lambda row: row["pid"])}
    return census, sorted(details, key=lambda row: row["pid"] or 0)


def sweep(scope, ordinary_deadline, term_deadline, excepted, *, session=None, task_session=None,
          reap=lambda: None):
    """Continue after an unknown up to TERM, leaving the existing receipt-write reserve."""
    last_scan_at = term_deadline - proc.WRITE_SECONDS
    trace, trace_bytes = deque(), 0
    extended = False
    round_number = 0
    while True:
        now = time.monotonic()
        deadline = last_scan_at if extended else min(ordinary_deadline, last_scan_at)
        if now >= deadline or (not extended and round_number >= proc.SWEEP_ROUNDS):
            return False, [row for row, _ in trace]
        slot = min(now + proc.SWEEP_SECONDS, deadline)
        reap()
        census, details = scan(scope, slot, session=session, task_session=task_session)
        extended = extended or census["unknown"] > 0
        round_number += 1
        row = {"at_monotonic": now, "census": census, "signals": [], "round": round_number,
               "unknown_details": details, "unknown_details_omitted": census["unknown"] - len(details)}
        cleared = proc.clear(census, excepted)
        if not cleared:
            for candidate in proc.active(census, excepted):
                if time.monotonic() >= slot:
                    break
                status = proc.send(candidate, scope, signal.SIGKILL, slot)
                row["signals"].append({"pid": candidate["pid"], "starttime": candidate["starttime"],
                                       "status": status})
        size = len(proc.canonical(row))
        while trace and trace_bytes + size > TRACE_BYTES:
            _, dropped = trace.popleft()
            trace_bytes -= dropped
        trace.append((row, size))
        trace_bytes += size
        if cleared:
            return True, [row for row, _ in trace]
        time.sleep(max(0.0, slot - time.monotonic()))
