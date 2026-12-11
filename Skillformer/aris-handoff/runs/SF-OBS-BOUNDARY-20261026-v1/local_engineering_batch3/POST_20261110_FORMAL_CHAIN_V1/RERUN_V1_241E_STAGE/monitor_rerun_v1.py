# -*- coding: utf-8 -*-
"""The approved read-only monitor of one rerun (design RERUN_CHAIN_DESIGN_V10_1.md §5.1-§5.2; code review round 1
item 5, round 2 item 5).

Before any SSH, all of the following must hold, or nothing is sent:
- the rerun's own bindings: its launch plan (pinned by SHA) and its user approval RERUN_APPROVAL.json pass
  common v24's single approval validator (the request body names the monitor scope word for word and the reply is
  the body-bound token); the approval is at most 7 days old (the approved monitor window);
- the policy holds the launch as the locked, active target: completed launch, occupancy active, the same plan pin,
  a marker of this entry, no open action on it or its readbacks;
- the per-task cadence: an exclusive lock file guards one claim per task; the claim is refused when any earlier
  claim of this task (completed or not) started less than 30 minutes ago.
The call: one SSH call with the reviewed transport (fixed host and options of first_d0_server_request_runner_v3)
running exactly `/usr/bin/timeout -k 5 60 /bin/cat <task root>/state.json <task root>/batch/batch_state.json`:
no writes, no signals, no other paths. Output is bounded while it is read (1 MiB per stream; the call is ended and
recorded as truncated beyond it); 90 s local timeout; no retry.
Records: MONITORS/<task entry>/<label>/{CLAIM.json, MONITOR.json, stdout.txt, stderr.txt}. common v24
`check_monitor` binds a record to a follow-up readback.
Code review round 3, item 4:
- production (`main`, the only CLI): the live policy, the one fixed cadence ledger MONITORS/<task entry>/ and the
  real transport; no option changes any of them;
- monitoring ends with the final authorized readback: once `<task>_r3` exists in the policy in any state other than
  LOCKED_NOT_STARTED, no further monitor call is authorized, whether or not occupancy was released;
- tests (`test_main`) may use a policy copy and another ledger only behind an injected transport: the real transport
  is refused there before anything else (code review round 4, item 2), so no policy copy or ledger can ever authorize
  a real connection. A test that needs a real call supplies its own transport and answers for its own target.
usage: python -I -B monitor_rerun_v1.py <bindings folder> <label>
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v24 as c  # noqa: E402

ROOT = HERE / "MONITORS"
REAL_POPEN = subprocess.Popen  # round 3 item 4: the real transport; anything else is an injected (test) transport
NOT_STARTED = {None, "LOCKED_NOT_STARTED"}
SSH_TIMEOUT = 90
MIN_GAP_SECONDS = 1800
APPROVAL_DAYS = 7


def utcnow():
    return datetime.now(timezone.utc)


def pin(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def authorize(bindings, policy_path, at):
    """Everything checked before SSH; returns (identity, marker, approval pin, policy sha)."""
    launch_pin = pin(Path(bindings) / "LAUNCH_FINAL.json")
    launch = c.load_plan(launch_pin)
    identity = c.task_entry_identity(launch["entry"])
    approval_path = Path(bindings) / "RERUN_APPROVAL.json"
    record = c.check_rerun_approval(json.loads(approval_path.read_bytes()), launch, launch_pin["sha256"], at=at)
    c.require(at <= c.instant(record["replied_at_utc"]) + timedelta(days=APPROVAL_DAYS),
              "the approval's monitor window has ended")
    if record.get("batch_spec") is not None:  # amendment v5.2 [R2-2]: this call's SSH ends inside batch validity
        c.batch_call_window(record, at, SSH_TIMEOUT + 30)
        # code review round 1 item 2: a member's monitoring continues only while amended_state awaits a readback of
        # this task (a REPORT_USER stop or any other outcome ends it)
        import amended_state_v1 as amended
        live = Path(policy_path).resolve() == Path(c.LIVE_POLICY).resolve()
        state = amended.decide(policy_path, None if live else Path(bindings) / "A4_ACTIONS")
        c.require(state.get("outcome") == "AWAIT_READBACK" and state.get("entry") == identity["entry"],
                  "the ledger does not await a readback of this task (%s): monitoring has ended"
                  % (state.get("reason") or state.get("outcome")))
    policy, policy_sha = c.read_policy(policy_path)
    row = policy.get(identity["entry"]) or {}
    marker = row.get("task_marker")
    c.require(row.get("completed_action") == "task-launch" and row.get("remote_occupancy") in c.ACTIVE
              and row.get("execution_forbidden") is True and row.get("active_action") is None
              and row.get("plan") == launch_pin and isinstance(marker, str)
              and marker.startswith(identity["entry"] + ":1:"), "the task is not the locked, active launch")
    c.require(not any((policy.get(name) or {}).get("execution_forbidden") is False for name in identity["readbacks"]),
              "a readback of this task is open")
    final = policy.get(identity["readbacks"][-1]) or {}  # round 3 item 4: monitoring ends with the final readback
    c.require(final.get("status") in NOT_STARTED and not final.get("completed_action"),
              "the final authorized readback has been attempted: monitoring has ended")
    return identity, marker, pin(approval_path), policy_sha, record


def claim(task_dir, label, at):
    """One claim per task per 30 minutes, made under an exclusive lock file."""
    task_dir.mkdir(parents=True, exist_ok=True)
    lock = task_dir / ".claim.lock"
    fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)  # a concurrent invocation fails here
    try:
        starts = [c.instant(json.loads(p.read_bytes())["started_at_utc"]) for p in task_dir.glob("*/CLAIM.json")]
        c.require(not starts or (at - max(starts)).total_seconds() >= MIN_GAP_SECONDS,
                  "monitor cadence: an earlier call of this task started less than 30 minutes ago")
        out = task_dir / label
        out.mkdir(exist_ok=False)
        (out / "CLAIM.json").write_bytes(c.canonical({"label": label, "started_at_utc": at.isoformat(),
                                                      "pid": os.getpid()}))
        return out
    finally:
        os.close(fd)
        lock.unlink()


def capture(argv, popen):
    """Run the call, reading each stream with a hard bound; beyond it the call is ended and marked truncated."""
    process = popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=False)
    data = {"stdout": [], "stderr": []}
    over = {"stdout": False, "stderr": False}

    def read(name, stream):
        total = 0
        while True:
            chunk = stream.read(65536)
            if not chunk:
                return
            if total + len(chunk) > c.MONITOR_CAP:
                data[name].append(chunk[:c.MONITOR_CAP - total])
                over[name] = True
                return
            data[name].append(chunk)
            total += len(chunk)
    threads = [threading.Thread(target=read, args=(n, getattr(process, n)), daemon=True) for n in ("stdout", "stderr")]
    for thread in threads:
        thread.start()
    deadline, outcome = time.monotonic() + SSH_TIMEOUT, "COMPLETED"
    while process.poll() is None:
        if any(over.values()) or time.monotonic() > deadline:
            outcome = "TRUNCATED" if any(over.values()) else "TIMEOUT"
            process.kill()
            break
        time.sleep(0.05)
    process.wait()
    for thread in threads:
        thread.join(5)
    if any(over.values()):  # a stream over the bound is never a complete record, whenever the call ended
        outcome = "TRUNCATED"
    return outcome, process.returncode, b"".join(data["stdout"]), b"".join(data["stderr"]), over


def main(bindings, label):
    """Production: the live policy, the fixed cadence ledger and the real transport (round 3 item 4)."""
    return run(bindings, label, Path(c.LIVE_POLICY), ROOT, REAL_POPEN)


def test_main(bindings, label, *, policy_path, root, popen):
    """Tests only: a policy copy and another ledger, never with the real transport (round 4 item 2)."""
    c.require(popen is not REAL_POPEN and popen is not subprocess.Popen,
              "policy and ledger overrides require an injected transport; the real transport is production only")
    c.require(Path(root).resolve() != ROOT.resolve() and ROOT.resolve() not in Path(root).resolve().parents,
              "a test monitor call must not use the production cadence ledger")
    return run(bindings, label, Path(policy_path), Path(root), popen)


def run(bindings, label, policy_path, root, popen):
    c.require(c.vpn_label_ok(label), "monitor label differs")
    at = utcnow()
    identity, marker, approval_pin, policy_sha, record = authorize(bindings, policy_path, at)
    out = claim(root / identity["entry"], label, at)
    argv = c.monitor_argv(identity)
    call_at = utcnow()  # code review round 2: the time immediately before the SSH call, after verification and claim
    if record.get("batch_spec") is not None:
        try:
            c.batch_call_window(record, call_at, SSH_TIMEOUT + 30)
        except ValueError as exc:  # recorded; the claim stays (cadence); no SSH call
            (out / "REFUSED_BEFORE_SSH.json").write_bytes(c.canonical({
                "label": label, "authorized_at_utc": at.isoformat(), "checked_at_utc": call_at.isoformat(),
                "batch_valid_until_utc": record["batch_valid_until_utc"], "reason": str(exc)}))
            raise
    try:
        outcome, code, stdout, stderr, over = capture(argv, popen)
        error = None
    except OSError as exc:
        outcome, code, stdout, stderr, over = "STARTUP_ERROR", None, b"", b"", {"stdout": False, "stderr": False}
        error = (str(exc) or type(exc).__name__)[:500]
    finished = utcnow()
    (out / "stdout.txt").write_bytes(stdout)
    (out / "stderr.txt").write_bytes(stderr)
    record = {"schema": c.MONITOR_SCHEMA, "label": label, "task_entry": identity["entry"], "task_marker": marker,
              "remote_command": c.monitor_command(identity), "argv": argv, "read_only": True, "connections": 1,
              "retry": False, "outcome": outcome, "exit_code": code, "error": error,
              "stdout_truncated": over["stdout"], "stderr_truncated": over["stderr"],
              "started_at_utc": at.isoformat(), "call_started_at_utc": call_at.isoformat(),
              "finished_at_utc": finished.isoformat(),
              "stdout_bytes": len(stdout), "stdout_sha256": hashlib.sha256(stdout).hexdigest(),
              "approval": approval_pin, "policy_sha256": policy_sha}
    (out / "MONITOR.json").write_bytes(c.canonical(record))
    print(json.dumps({k: record[k] for k in ("label", "outcome", "exit_code", "stdout_bytes", "stdout_truncated")}))
    return 0 if outcome == "COMPLETED" and code in (0, 1) else 2


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("bindings")
    cli.add_argument("label")
    a = cli.parse_args()
    raise SystemExit(main(a.bindings, a.label))
