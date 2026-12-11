# -*- coding: utf-8 -*-
"""Stop one of our page-cache warmers: pidfd-bound signals, verified identity, evidence first (v5; supersedes v4).

v5 (Codex review round 4, items 4 and 5):
- Server side is a short Python program (our environment's Python, `-I -B -`, program on stdin) instead of shell.
  /proc reads distinguish EXITED (no entry / ESRCH) from UNREADABLE (any other error). An unreadable leader or any
  unreadable /proc entry during a scan (it could be a group member) means no signal: UNVERIFIABLE_LEADER /
  SCAN_INCOMPLETE. Clearance also requires a complete scan.
- Every signal goes through a pidfd (the method of a4_detached_process_v3, including its raw-syscall fallback
  434/424 because the server environment's Python lacks os.pidfd_open): open the pidfd, then re-read the
  instance (starttime, process group, session, uid, cmdline) and only then signal through that pidfd, which can
  reach no other process. All members are bound and re-checked before the first TERM; if any binding or re-check
  fails, no signal at all is sent (STOP_ABORTED_UNVERIFIABLE).
- Members must also have a warmer command line: the leader `timeout 259200 /bin/sh <dir>/warm.sh`, the shell
  `/bin/sh <dir>/warm.sh`, `xargs -0 cat`, `cat <files under the warmer's role root>`, `find <role root> ...` with
  only the warm loop's tokens, or `sleep <n>`. Anything else in the group: MEMBER_IDENTITY_DIFFERS, no signal.
- Processes spawned after the TERM (a new child of warm.sh) are signalled only if their parent is a bound member
  that is still the same instance, and they pass the same member checks and pidfd re-check; otherwise they are
  never signalled. Before the verdict the scan settles for up to about 5 s so that such unbound leftovers (for
  example a `sleep` orphaned when its shell died) can exit by themselves; anything still there is
  STILL_PRESENT_UNVERIFIED.
- One probe, one action, shared with the executor: the claim is the exclusive creation of `<probe>/USED_BY.json`,
  the same marker execute_delegated_action_v13 checks and creates; a probe already used by the executor, by v4
  (`SERVER_SANITY/probe_claims/<probe>`) or by v5 is refused, and a probe used by v5 is refused by the executor.
- Labels follow the transport (as v4): STOPPED_AND_RESCAN_EMPTY only when the stop program exited 0 with
  RESULT=STOPPED and the independent re-scan program exited 0 with RESCAN=EMPTY.
Unchanged: pinned PID, starttime, uid, exact leader cmdline; the probe must be the reviewed, fresh (<= 15 min),
CLEAR probe record that shows the warmer's PID with its exact warm.sh path; the record folder is created before the
first SSH; no retry, no file cleanup.
Test hooks (selftest only; real stops use the defaults): `skew` (added to the expected starttime at the pidfd
re-check), `test_unreadable` (PIDs reported UNREADABLE), `extra_allowed` (command names allowed for a dummy).
usage: python -I -B warm_stop_v5.py {check|stop} {w0658|w0728} <probe_label>
       python -I -B warm_stop_v5.py selftest <test_label> <probe_label>   (dummy process groups of ours)
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
sys.path.insert(0, str(ROOT / "aris-handoff/tools"))
import first_d0_server_request_runner_v3 as transport  # noqa: E402

PROBE_DIR = HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1"
sys.path.insert(0, str(PROBE_DIR))
from readonly_server_probe_v2 import REMOTE as PROBE_REMOTE  # noqa: E402

BASE = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
SELFTESTS = BASE + "/selftests"
SERVER_PY = BASE + "/env/sf_server_cu128/bin/python"
UID = 1000090
WARMERS = {"w0658": (4096789, 30712058, SELFTESTS + "/d0warm_w0658", BASE + "/a4_roles_d0_20261106_v1/D0/inputs"),
           "w0728": (4114459, 30900220, SELFTESTS + "/v0warm_w0728", BASE + "/a4_roles_v0_20261106_v1/V0")}
PROBES = PROBE_DIR / "SERVER_PROBES"
RECORDS = HERE / "SERVER_SANITY"
LEGACY_CLAIMS = RECORDS / "probe_claims"
MAX_PROBE_AGE = 15 * 60
SSH_TIMEOUT = 120


class StopError(RuntimeError):
    pass


REMOTE_FUNCS = r'''
import ctypes, errno, json, os, platform, select, signal, sys, time

EXITED, UNREADABLE = "EXITED", "UNREADABLE"
FIND_TOKENS = {"(", ")", "-name", "agents.npy", "-o", "matrix.npy", "-print0", "-type", "f"}


class ScanError(Exception):
    pass


def _syscall(number, *args):
    """The fallback of a4_detached_process_v3: raw pidfd syscalls when Python lacks the wrappers."""
    if not (sys.platform == "linux" and platform.machine() == "x86_64"):
        raise OSError(errno.ENOSYS, "pidfd syscall fallback requires Linux x86_64")
    call = ctypes.CDLL(None, use_errno=True).syscall
    call.restype = ctypes.c_long
    result = call(ctypes.c_long(number), *args)
    if result == -1:
        code = ctypes.get_errno()
        raise (ProcessLookupError if code == errno.ESRCH else OSError)(code, os.strerror(code))
    return result


def pidfd_open(pid):
    if callable(getattr(os, "pidfd_open", None)):
        return os.pidfd_open(pid)
    return _syscall(434, ctypes.c_int(pid), ctypes.c_uint(0))


def pidfd_send_signal(fd, sig):
    if callable(getattr(signal, "pidfd_send_signal", None)):
        signal.pidfd_send_signal(fd, sig)
    else:
        _syscall(424, ctypes.c_int(fd), ctypes.c_int(sig), ctypes.c_void_p(), ctypes.c_uint(0))


def finish(tag, **detail):
    print("DETAIL=" + json.dumps(detail, sort_keys=True))
    print("RESULT=" + tag)
    sys.stdout.flush()
    os._exit(0)


def parse_stat(raw, pid):
    text = raw.decode("ascii", "replace")
    rest = text[text.rindex(")") + 2:].split()
    return {"pid": pid, "state": rest[0], "ppid": int(rest[1]), "pgrp": int(rest[2]), "session": int(rest[3]),
            "start": int(rest[19])}


def read_stat(pid):
    if pid in P["test_unreadable"]:
        return UNREADABLE
    try:
        with open("/proc/%d/stat" % pid, "rb") as stream:
            raw = stream.read()
    except (FileNotFoundError, ProcessLookupError):
        return EXITED
    except OSError:
        return UNREADABLE
    try:
        return parse_stat(raw, pid)
    except (ValueError, IndexError):
        return UNREADABLE


def read_uid(pid):
    with open("/proc/%d/status" % pid) as stream:
        for line in stream:
            if line.startswith("Uid:"):
                parts = line.split()
                return int(parts[1]), int(parts[2])
    raise OSError("no Uid line")


def read_cmd(pid):
    with open("/proc/%d/cmdline" % pid, "rb") as stream:
        raw = stream.read()
    return [part.decode("utf-8", "replace") for part in raw.split(b"\0")[:-1]]


def allowed_cmd(cmd, directory, root, extra=()):
    if cmd == ["timeout", "259200", "/bin/sh", directory + "/warm.sh"] or cmd == ["/bin/sh", directory + "/warm.sh"]:
        return True
    if cmd == ["xargs", "-0", "cat"]:
        return True
    if len(cmd) == 2 and cmd[0] == "sleep" and cmd[1].isdigit():
        return True
    if root and len(cmd) >= 2 and cmd[0] == "cat" and all(arg.startswith(root + "/") and "/../" not in arg
                                                          for arg in cmd[1:]):
        return True
    if root and len(cmd) >= 2 and cmd[0] == "find" and cmd[1] == root and all(t in FIND_TOKENS for t in cmd[2:]):
        return True
    return bool(cmd) and cmd[0] in extra


def scan():
    rows, unreadable = {}, []
    try:
        names = os.listdir("/proc")
    except OSError as exc:
        raise ScanError(str(exc))
    for name in names:
        if not name.isdigit():
            continue
        st = read_stat(int(name))
        if st == EXITED:
            continue
        if st == UNREADABLE:
            unreadable.append(int(name))
            continue
        rows[st["pid"]] = st
    if os.getpid() not in rows:
        raise ScanError("the scan does not contain the scanner itself")
    return rows, unreadable


def member_check(st, leader, leader_start):
    try:
        uid = read_uid(st["pid"])
        cmd = read_cmd(st["pid"])
    except (FileNotFoundError, ProcessLookupError):
        return EXITED, None
    except OSError:
        return "UNREADABLE_MEMBER", None
    ok = (st["pgrp"] == leader and st["session"] == leader and uid == (P["uid"], P["uid"])
          and st["start"] >= leader_start and allowed_cmd(cmd, P["dir"], P["root"], P["extra_allowed"]))
    return ("OK" if ok else "DIFFERS"), cmd


def bind(st, cmd, leader, skew):
    """pidfd first, then re-check the very instance; returns (fd, status)."""
    try:
        fd = pidfd_open(st["pid"])
    except ProcessLookupError:
        return None, EXITED
    except OSError:
        return None, "UNVERIFIABLE"
    try:
        again = read_stat(st["pid"])
        if again == EXITED:
            os.close(fd)
            return None, EXITED
        if again == UNREADABLE or again["start"] != st["start"] + skew or again["pgrp"] != leader \
                or again["session"] != leader or read_uid(st["pid"]) != (P["uid"], P["uid"]) \
                or read_cmd(st["pid"]) != cmd:
            os.close(fd)
            return None, "UNVERIFIABLE"
    except (FileNotFoundError, ProcessLookupError):
        os.close(fd)
        return None, EXITED
    except OSError:
        os.close(fd)
        return None, "UNVERIFIABLE"
    return fd, "BOUND"


def exited(fd):
    poller = select.poll()
    poller.register(fd, select.POLLIN)
    return bool(poller.poll(0))


def send(fd, sig):
    try:
        pidfd_send_signal(fd, sig)
        return "SENT"
    except ProcessLookupError:
        return "EXITED"
    except OSError as exc:
        return "ERROR:%s" % exc.errno


def wait_all(fds, seconds):
    end = time.monotonic() + seconds
    while time.monotonic() < end and not all(exited(fd) for fd in fds):
        time.sleep(0.2)


def main():
    leader, directory = P["pid"], P["dir"]
    try:
        with open(directory + "/warm.pid") as stream:
            recorded = stream.read().strip()
    except OSError:
        finish("NO_PIDFILE")
    if recorded != str(leader):
        finish("PIDFILE_DIFFERS", recorded=recorded)
    try:
        rows, unreadable = scan()
    except ScanError as exc:
        finish("SCAN_FAILED", error=str(exc))
    if leader in unreadable:
        finish("UNVERIFIABLE_LEADER")
    if unreadable:
        finish("SCAN_INCOMPLETE", unreadable=sorted(unreadable)[:20])
    group = sorted(pid for pid, st in rows.items() if st["pgrp"] == leader)
    if leader not in rows:
        finish("ALREADY_GONE" if not group else "LEADER_GONE_MEMBERS_REMAIN", members=group)
    st = rows[leader]
    try:
        uid, cmd = read_uid(leader), read_cmd(leader)
    except OSError:
        finish("UNVERIFIABLE_LEADER")
    if not (st["pgrp"] == leader and st["session"] == leader and st["start"] == P["start"]
            and uid == (P["uid"], P["uid"]) and cmd == ["timeout", "259200", "/bin/sh", directory + "/warm.sh"]):
        finish("IDENTITY_DIFFERS", observed={"pgrp": st["pgrp"], "session": st["session"], "start": st["start"],
                                             "uid": list(uid), "cmd": cmd})
    snapshot = {}
    for pid in group:
        status, mcmd = member_check(rows[pid], leader, P["start"])
        if status == EXITED:
            continue
        if status != "OK":
            finish("MEMBER_IDENTITY_DIFFERS", pid=pid, status=status, cmd=mcmd)
        snapshot[pid] = (rows[pid], mcmd)
    listing = {str(pid): {"start": s["start"], "cmd": c} for pid, (s, c) in snapshot.items()}
    if P["mode"] == "check":
        finish("IDENTITY_VERIFIED", snapshot=listing)
    bound = {}
    for pid, (mst, mcmd) in snapshot.items():
        fd, status = bind(mst, mcmd, leader, P["skew"])
        if status == "UNVERIFIABLE":
            for other in bound.values():
                os.close(other[0])
            if fd is not None:
                os.close(fd)
            finish("STOP_ABORTED_UNVERIFIABLE", pid=pid, snapshot=listing, signals_sent=0)
        if fd is not None:
            bound[pid] = (fd, mst, mcmd)
    term = {str(pid): send(fd, signal.SIGTERM) for pid, (fd, _, _) in bound.items()}
    wait_all([fd for fd, _, _ in bound.values()], 10)
    killed, unverified = {}, []
    for _ in range(3):
        try:
            rows, unreadable = scan()
        except ScanError as exc:
            finish("SCAN_FAILED_AFTER_TERM", error=str(exc), term=term)
        if unreadable:
            finish("SCAN_INCOMPLETE_AFTER_TERM", unreadable=sorted(unreadable)[:20], term=term)
        current = sorted(pid for pid, s in rows.items() if s["pgrp"] == leader)
        for pid in current:
            if pid in bound:
                continue
            s = rows[pid]
            parent = bound.get(s["ppid"])
            status, mcmd = member_check(s, leader, P["start"])
            if status == EXITED:
                continue
            if status != "OK" or parent is None or exited(parent[0]):
                unverified.append(pid)
                continue
            fd, bstatus = bind(s, mcmd, leader, 0)
            if bstatus == "BOUND":
                bound[pid] = (fd, s, mcmd)
            elif bstatus != EXITED:
                unverified.append(pid)
        alive = [(pid, fd) for pid, (fd, _, _) in bound.items() if not exited(fd)]
        if not alive:
            break
        for pid, fd in alive:
            killed[str(pid)] = send(fd, signal.SIGKILL)
        wait_all([fd for _, fd in alive], 3)
    for _ in range(26):  # settle: unbound leftovers (e.g. an orphaned sleep) may exit by themselves; no signal
        try:
            rows, unreadable = scan()
        except ScanError as exc:
            finish("SCAN_FAILED_FINAL", error=str(exc), term=term, killed=killed)
        if unreadable:
            finish("SCAN_INCOMPLETE_FINAL", unreadable=sorted(unreadable)[:20], term=term, killed=killed)
        remaining = sorted(pid for pid, s in rows.items() if s["pgrp"] == leader)
        if not remaining:
            break
        time.sleep(0.2)
    bound_alive = [pid for pid, (fd, _, _) in bound.items() if not exited(fd)]
    detail = dict(snapshot=listing, term=term, killed=killed, remaining=remaining, bound_alive=bound_alive,
                  unverified=sorted(set(unverified)))
    if remaining or bound_alive:
        finish("STILL_PRESENT_UNVERIFIED" if unverified else "STILL_PRESENT", **detail)
    finish("STOPPED", **detail)

'''
REMOTE_BODY = REMOTE_FUNCS + "\nmain()\n"

RESCAN_BODY = r'''
import os
rows, unreadable, hits = 0, [], []
for name in os.listdir("/proc"):
    if not name.isdigit():
        continue
    pid = int(name)
    try:
        with open("/proc/%d/stat" % pid, "rb") as stream:
            text = stream.read().decode("ascii", "replace")
        with open("/proc/%d/cmdline" % pid, "rb") as stream:
            cmd = stream.read().replace(b"\0", b" ").decode("utf-8", "replace")
    except (FileNotFoundError, ProcessLookupError):
        continue
    except OSError:
        unreadable.append(pid)
        continue
    rows += 1
    pgrp = int(text[text.rindex(")") + 2:].split()[2])
    if pgrp == P["pid"] or (P["dir"] + "/warm.sh") in cmd:
        hits.append("%d %s" % (pid, cmd[:160]))
if unreadable or rows == 0:
    print("RESCAN=INCOMPLETE")
elif hits:
    print("\n".join(hits))
    print("RESCAN=NOT_EMPTY")
else:
    print("RESCAN=EMPTY")
'''

DUMMY_START = r'''set -eu
d=@DIR@
mkdir "$d"; cd "$d"
case @KIND@ in
  resist) echo "trap '' TERM" > warm.sh; echo 'while :; do sleep 2 & wait; done' >> warm.sh ;;
  odd) echo 'while :; do tail -f /dev/null & wait; done' > warm.sh ;;
  *) echo 'while :; do sleep 2 & wait; done' > warm.sh ;;
esac
setsid nohup nice -n 10 timeout 259200 /bin/sh "$d/warm.sh" > warm.out 2> warm.err < /dev/null & echo $! > warm.pid
sleep 2
p=$(cat warm.pid); rest=$(cat /proc/$p/stat); rest=${rest##*) }
echo "DUMMY pid=$p start=$(echo "$rest" | cut -d' ' -f20)"
'''


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def now():
    return datetime.now(timezone.utc)


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n").encode("ascii")


def verify_probe(folder, *, warmer=None, at=None, max_age=MAX_PROBE_AGE):
    """The reviewed probe record, fresh and CLEAR; for a warmer (pid, directory), its line must be visible."""
    at = at or now()
    try:
        receipt = json.loads((folder / "PROBE.json").read_bytes())
        inspection = json.loads((folder / "INSPECTION.json").read_bytes())
        stdout = (folder / "stdout.txt").read_bytes()
    except (OSError, ValueError) as exc:
        raise StopError("probe receipt incomplete: %s" % exc)
    digest = sha(stdout)
    argv = receipt.get("argv")
    if not (receipt.get("label") == folder.name == inspection.get("probe_label")
            and receipt.get("outcome") == "COMPLETED" and receipt.get("exit_code") == 0
            and receipt.get("read_only") is True and isinstance(argv, list) and argv and argv[-1] == PROBE_REMOTE
            and receipt.get("stdout_sha256") == digest == inspection.get("stdout_sha256")
            and inspection.get("verdict") == "CLEAR"):
        raise StopError("probe is not the reviewed read-only probe record with a CLEAR inspection of these bytes")
    age = (at - datetime.fromisoformat(receipt["finished_at_utc"])).total_seconds()
    if not 0 <= age <= max_age:
        raise StopError("probe is not fresh: %.0f s old (limit %d s)" % (age, max_age))
    if warmer is not None:
        pid, directory = warmer
        if not re.search(r"(?m)^\s*%d\s.*%s/warm\.sh\s*$" % (pid, re.escape(directory)),
                         stdout.decode("utf-8", "replace")):
            raise StopError("probe does not show the warmer's PID running its exact warm.sh path")
    return {"label": folder.name, "finished_at_utc": receipt["finished_at_utc"], "age_seconds": age,
            "stdout_sha256": digest}


def claim_probe(folder, entry, out, legacy=LEGACY_CLAIMS):
    """The executor's single-use marker: exclusive creation of <probe>/USED_BY.json (also refuses a v4 claim)."""
    if (folder / "USED_BY.json").exists() or (legacy / folder.name).exists():
        raise StopError("probe %s was already used for an action; take a new probe" % folder.name)
    try:
        with open(folder / "USED_BY.json", "xb") as stream:
            stream.write(canonical({"entry": entry, "at_utc": now().isoformat(), "out": str(out)}))
    except FileExistsError:
        raise StopError("probe %s was already used for an action; take a new probe" % folder.name)


def claim_record(folder, attempt):
    try:
        folder.mkdir(parents=False, exist_ok=False)
    except FileExistsError:
        raise StopError("record already exists: " + str(folder))
    (folder / "ATTEMPT.json").write_text(json.dumps(attempt, indent=1, ensure_ascii=False), encoding="utf-8")


def program(body, params):
    for key, value in params.items():
        ok = (type(value) is int or (type(value) is str and re.fullmatch(r"[A-Za-z0-9_/.\-]*", value))
              or (type(value) is list and all(type(v) in (int, str) for v in value)) or value is None)
        if not ok:
            raise StopError("unsafe parameter " + key)
    return "P = %r\n" % (params,) + body


def params_for(mode, pid, start, directory, root, *, skew=0, test_unreadable=(), extra_allowed=()):
    return {"mode": mode, "pid": pid, "start": start, "dir": directory, "root": root, "uid": UID, "skew": skew,
            "test_unreadable": list(test_unreadable), "extra_allowed": list(extra_allowed)}


def ssh(source, record, step, *, python=True):
    payload = source.encode("ascii")
    entry = {"step": step, "program_sha256": sha(payload), "started_at_utc": now().isoformat()}
    record["steps"].append(entry)
    remote = (SERVER_PY + " -I -B -") if python else "/bin/sh -s"
    try:
        done = subprocess.run(transport.ssh_argv(remote), input=payload, capture_output=True, timeout=SSH_TIMEOUT)
        code, out, err = done.returncode, done.stdout.decode("utf-8", "replace"), done.stderr.decode("utf-8", "replace")
    except subprocess.TimeoutExpired as exc:
        code, out, err = None, (exc.stdout or b"").decode("utf-8", "replace"), "timeout"
    entry.update(exit_code=code, stdout=out[-8000:], stderr=err[-2000:], finished_at_utc=now().isoformat())
    tags = re.findall(r"^(?:RESULT|RESCAN)=(\S+)", out, re.M)
    entry["result"] = tags[-1] if tags else None
    details = re.findall(r"^DETAIL=(.*)$", out, re.M)
    entry["detail"] = json.loads(details[-1]) if details else None
    return code, out, entry["result"]


def stop_or_check(mode, warmer, record, run=None, **hooks):
    """(ok, label); ok only when every SSH exit status and tag agree."""
    run = run or ssh
    pid, start, directory, root = warmer
    code, _, result = run(program(REMOTE_BODY, params_for(mode, pid, start, directory, root, **hooks)), record, mode)
    if mode == "check":
        ok = code == 0 and result == "IDENTITY_VERIFIED"
        return ok, "IDENTITY_VERIFIED" if ok else "CHECK_FAILED(exit=%s,tag=%s)" % (code, result)
    if not (code == 0 and result == "STOPPED"):
        return False, "STOP_FAILED(exit=%s,tag=%s)" % (code, result)
    rcode, _, rescan = run(program(RESCAN_BODY, {"pid": pid, "dir": directory}), record, "independent_rescan")
    if rcode == 0 and rescan == "EMPTY":
        return True, "STOPPED_AND_RESCAN_EMPTY"
    return False, "RESCAN_FAILED(exit=%s,tag=%s)" % (rcode, rescan)


def write(folder, record):
    (folder / "METHOD_RECORD.json").write_text(json.dumps(record, indent=1, ensure_ascii=False), encoding="utf-8")


def start_dummy(record, directory, kind):
    code, out, _ = ssh(DUMMY_START.replace("@DIR@", directory).replace("@KIND@", kind), record, "start_dummy_" + kind,
                       python=False)
    found = re.search(r"DUMMY pid=(\d+) start=(\d+)", out)
    if code != 0 or not found:
        raise StopError("dummy did not start: " + out[-300:])
    return int(found.group(1)), int(found.group(2))


def selftest(label, record):
    outcomes = record.setdefault("outcomes", {})

    def expect(step, got, want):
        outcomes[step] = {"expected": want, "result": got, "ok": got == want}

    def tag(step, warmer, mode="stop", **hooks):
        pid, start, directory, root = warmer
        _, _, got = ssh(program(REMOTE_BODY, params_for(mode, pid, start, directory, root, **hooks)), record, step)
        return got

    a = SELFTESTS + "/warmstop5test_%s_a" % label
    pid, start = start_dummy(record, a, "plain")
    wa = (pid, start, a, None)
    expect("wrong_start", tag("wrong_start", (pid, start + 1, a, None)), "IDENTITY_DIFFERS")
    expect("wrong_pid", tag("wrong_pid", (pid + 1, start, a, None)), "PIDFILE_DIFFERS")
    expect("leader_unreadable", tag("leader_unreadable", wa, test_unreadable=[pid]), "UNVERIFIABLE_LEADER")
    expect("scan_incomplete", tag("scan_incomplete", wa, test_unreadable=[1]), "SCAN_INCOMPLETE")
    expect("bind_recheck_mismatch_no_signal", tag("bind_recheck_mismatch", wa, skew=1), "STOP_ABORTED_UNVERIFIABLE")
    expect("alive_after_aborted_stop", stop_or_check("check", wa, record)[1], "IDENTITY_VERIFIED")
    expect("stop_term", stop_or_check("stop", wa, record)[1], "STOPPED_AND_RESCAN_EMPTY")
    expect("again", tag("again", wa), "ALREADY_GONE")
    b = SELFTESTS + "/warmstop5test_%s_b" % label
    pid, start = start_dummy(record, b, "resist")
    expect("stop_resistant_via_pidfd_kill", stop_or_check("stop", (pid, start, b, None), record)[1],
           "STOPPED_AND_RESCAN_EMPTY")
    last = [s for s in record["steps"] if s["step"] == "stop"][-1]
    expect("kill_path_used", bool((last.get("detail") or {}).get("killed")), True)
    c = SELFTESTS + "/warmstop5test_%s_c" % label
    pid, start = start_dummy(record, c, "odd")
    wc = (pid, start, c, None)
    expect("foreign_command_member_no_signal", tag("foreign_command_member", wc), "MEMBER_IDENTITY_DIFFERS")
    expect("odd_alive_after_refusal", stop_or_check("check", wc, record, extra_allowed=["tail"])[1],
           "IDENTITY_VERIFIED")
    expect("stop_odd_with_test_allowance", stop_or_check("stop", wc, record, extra_allowed=["tail"])[1],
           "STOPPED_AND_RESCAN_EMPTY")
    passed = all(item["ok"] for item in outcomes.values())
    return passed, "SELFTEST_PASS" if passed else "SELFTEST_FAIL"


def main(argv):
    if len(argv) != 3 or argv[0] not in ("check", "stop", "selftest"):
        raise SystemExit(__doc__)
    mode, name, probe_label = argv
    if not re.fullmatch(r"[A-Za-z0-9_]{1,48}", probe_label):
        raise StopError("probe label differs")
    folder_probe = PROBES / probe_label
    if mode in ("check", "stop"):
        if name not in WARMERS:
            raise SystemExit(__doc__)
        warmer = WARMERS[name]
        probe = verify_probe(folder_probe, warmer=(warmer[0], warmer[2]))
    else:
        if not re.fullmatch(r"[a-z0-9]{1,16}", name):
            raise StopError("test label differs")
        probe = verify_probe(folder_probe)
    folder = RECORDS / ("warmstop5_%s_%s_%s" % (mode, name, probe_label))
    if folder.exists():
        raise StopError("record already exists: " + str(folder))
    claim_probe(folder_probe, "warm_stop_v5:%s:%s" % (mode, name), folder)
    record = {"tool": "warm_stop_v5", "mode": mode, "target": name, "probe": probe, "retry": False, "steps": [],
              "result": "UNCERTAIN"}
    claim_record(folder, {k: record[k] for k in ("tool", "mode", "target", "probe")} | {"claimed_at_utc": now().isoformat()})
    try:
        if mode in ("check", "stop"):
            ok, result = stop_or_check(mode, warmer, record)
        else:
            ok, result = selftest(name, record)
        record["result"], record["ok"] = result, ok
    finally:
        write(folder, record)
    print(json.dumps({"result": record["result"], "ok": record.get("ok"), "record": str(folder)}, ensure_ascii=False))
    for step in record["steps"]:
        print("---", step["step"], step.get("exit_code"), step.get("result"))
    return 0 if record.get("ok") else 2


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except StopError as exc:
        print("REFUSED:", exc)
        raise SystemExit(3)
