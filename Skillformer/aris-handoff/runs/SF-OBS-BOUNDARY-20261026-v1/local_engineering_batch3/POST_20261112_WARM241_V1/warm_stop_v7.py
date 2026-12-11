# 241 site version, derived by derive_warm241_v1.py (2026-11-12); see that file for every change.
# -*- coding: utf-8 -*-
"""Stop one of our page-cache warmers: SIGKILL only, pidfd-bound, identity re-checked, exits confirmed (v7).

v7 (Codex review round 6, item 1): every stage must end with a confirmed exit before anything else is signalled.
- `wait_confirmed(pids, seconds)` returns the bound PIDs whose pidfd has not reported exit by the deadline.
- A KILL that returns an error halts at once (STOP_HALTED_SIGNAL_ERROR); a stage whose KILLed members are not all
  confirmed exited by its deadline halts at once (STOP_HALTED_EXIT_UNCONFIRMED). After a halt nothing more is
  signalled: no later stage, no later round, no leader.
- The leader fallback runs only when every other bound member has a confirmed exit, and its own KILL must also be
  confirmed. If the rounds end with a bound member not confirmed exited, the run halts the same way.
- Fault-injection hooks for the regression tests (selftest only; the real stop uses the defaults): `test_fake_alive`
  (PIDs whose exit is never reported, standing for a parent that stays alive past the deadline) and
  `test_kill_error` (PIDs whose KILL returns an error without being sent).

v6:

v6 (Codex review round 5, items 1-3), on top of v5 (server-side Python, EXITED vs UNREADABLE, complete scans,
pidfd binding with the raw-syscall fallback, single-use probe via the executor's USED_BY.json, transport labels):
- No TERM at all. The warmer is started under GNU `timeout` without --foreground, and timeout forwards a TERM to its
  whole process group, which could reach members that were never verified. v6 sends only SIGKILL, which no process
  can catch or forward, and never signals the timeout leader while its child shell can still be killed: once the
  warm.sh shell is gone, timeout exits by itself; only if it is still there after 5 s is it KILLed (pidfd, after
  its own re-check). A read-only cache warmer has no state that needs a graceful stop.
- Parents first. The warm.sh shells are KILLed first, so they cannot spawn anything more; then xargs, so it cannot
  start another cat; then the rest (find, date, sleep, cat); the timeout leader exits by itself once its shell is
  gone. (Killing children first would let a still-living shell spawn the next command, e.g. `sleep 120`, as an
  orphan.)
- Re-check immediately before every KILL: through the bound pidfd's process, /proc starttime, process group,
  session, uid and cmdline must equal the values at binding, and so must the PPID, except that a bound member whose
  original parent is a bound member we have seen exit (we killed it) may have been re-parented; any other
  difference stops all further signals
  (STILL_PRESENT_UNVERIFIED). All members are also re-checked once after binding, before the first signal; a
  difference there means no signal at all (STOP_ABORTED_UNVERIFIABLE).
- Members appearing after binding are KILLed only if their command and parent rule hold, their parent is a bound
  member that is still alive and still the same instance, and the pidfd re-check (including PPID) passes. Anything
  else (an orphan, a foreign command) is never signalled; the scan settles for up to about 5 s so short-lived
  leftovers can exit; whatever remains is reported STILL_PRESENT_UNVERIFIED.
- Allowed members follow the real D0/V0 warm loop exactly, with parent rules:
    leader  `timeout 259200 /bin/sh <dir>/warm.sh` (pinned PID, starttime, uid; process group = session = PID)
    sh      `/bin/sh <dir>/warm.sh`              parent: leader or sh (command substitution / pipeline forks)
    date    `date +%s`                           parent: sh
    sleep   `sleep <digits>`                     parent: sh
    find    `find <role root> <warm-loop tokens>` parent: sh
    xargs   `xargs -0 cat`                       parent: sh
    cat     `cat <files under role root>`        parent: xargs
  Every member's whole parent chain up to the leader must satisfy these rules.
Test hooks (selftest only; real stops use the defaults): skew, test_unreadable, extra_allowed (parents leader/sh),
test_touch + test_pause (create a file and wait, after binding and before the first signal).
usage: python -I -B warm_stop_v7.py {check|stop} {w0658|w0728} <probe_label>
       python -I -B warm_stop_v7.py selftest <test_label> <probe_label>   (dummy process groups of ours)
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
SITE_DIR = HERE.parent / "POST_20261110_FORMAL_CHAIN_V1" / "RERUN_V1_241"  # 241 site transport and probe
sys.path.insert(0, str(SITE_DIR))
import first_d0_server_request_runner_v3 as transport  # noqa: E402
if transport.HOST != "thsxw@10.4.42.241" or Path(transport.__file__).resolve().parent != SITE_DIR.resolve():
    raise SystemExit("241 transport differs")

PROBE_DIR = HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1"
from readonly_server_probe_v2 import REMOTE as PROBE_REMOTE  # noqa: E402  (241 probe, SITE_DIR)
if Path(sys.modules["readonly_server_probe_v2"].__file__).resolve().parent != SITE_DIR.resolve():
    raise SystemExit("241 probe differs")

BASE = "/home/thsxw/skillformer_obs_boundary_v1"
SELFTESTS = BASE + "/selftests"
SERVER_PY = BASE + "/env/sf_server_cu128/bin/python"
UID = 1000090
D0_ROOT, V0_ROOT = BASE + "/a4_roles_d0_20261106_v1/D0/inputs", BASE + "/a4_roles_v0_20261106_v1/V0"


def load_warmers(path):
    """241: the started warmers, from the start records (WARMERS241.json); every row checked."""
    if not path.is_file():
        return {}
    rows = json.loads(path.read_bytes())
    out = {}
    for label, row in rows.items():
        ok = (re.fullmatch(r"[a-z0-9]{1,24}", label) and isinstance(row, list) and len(row) == 4
              and all(type(x) is int and x > 0 for x in row[:2])
              and tuple(row[2:]) in {(SELFTESTS + "/d0warm_" + label, D0_ROOT), (SELFTESTS + "/v0warm_" + label, V0_ROOT)})
        if not ok:
            raise SystemExit("WARMERS241 row differs: " + label)
        out[label] = tuple(row)
    return out


WARMERS = load_warmers(HERE / "WARMERS241.json")
PROBES = PROBE_DIR / "SERVER_PROBES"
RECORDS = HERE / "SERVER_SANITY"
LEGACY_CLAIMS = RECORDS / "probe_claims"
MAX_PROBE_AGE = 15 * 60
SSH_TIMEOUT = 150


class StopError(RuntimeError):
    pass


REMOTE_FUNCS = r'''
import ctypes, errno, json, os, platform, select, signal, sys, time

EXITED, UNREADABLE = "EXITED", "UNREADABLE"
FIND_TOKENS = {"(", ")", "-name", "agents.npy", "-o", "matrix.npy", "-print0", "-type", "f"}
PARENTS = {"sh": {"leader", "sh"}, "date": {"sh"}, "sleep": {"sh"}, "find": {"sh"}, "xargs": {"sh"},
           "cat": {"xargs"}, "extra": {"leader", "sh"}}
KILL_ORDER = {"sh": 0, "xargs": 1}


class ScanError(Exception):
    pass


def _syscall(number, *args):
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
    print("DETAIL=" + json.dumps(detail, sort_keys=True, default=str))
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


def kind_of(cmd, directory, root, extra=()):
    if cmd == ["timeout", "259200", "/bin/sh", directory + "/warm.sh"]:
        return "leader"
    if cmd == ["/bin/sh", directory + "/warm.sh"]:
        return "sh"
    if cmd == ["date", "+%s"]:
        return "date"
    if len(cmd) == 2 and cmd[0] == "sleep" and cmd[1].isdigit():
        return "sleep"
    if cmd == ["xargs", "-0", "cat"]:
        return "xargs"
    if root and len(cmd) >= 2 and cmd[0] == "cat" and all(a.startswith(root + "/") and "/../" not in a
                                                          for a in cmd[1:]):
        return "cat"
    if root and len(cmd) >= 2 and cmd[0] == "find" and cmd[1] == root and all(t in FIND_TOKENS for t in cmd[2:]):
        return "find"
    if cmd and cmd[0] in extra:
        return "extra"
    return None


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


def group_table(rows, leader):
    """Members of the leader's process group with uid, cmdline and kind; (None, pid) if one is unreadable."""
    info = {}
    for pid, st in rows.items():
        if st["pgrp"] != leader:
            continue
        try:
            uid, cmd = read_uid(pid), read_cmd(pid)
        except (FileNotFoundError, ProcessLookupError):
            continue
        except OSError:
            return None, pid
        info[pid] = {"st": st, "uid": uid, "cmd": cmd, "kind": kind_of(cmd, P["dir"], P["root"], P["extra_allowed"])}
    return info, None


def verified(info, pid, leader, hops=0):
    """Session, group, uid, starttime, command and the whole parent chain up to the leader."""
    entry = info.get(pid)
    if entry is None or hops > 12:
        return False
    st = entry["st"]
    if not (st["pgrp"] == leader and st["session"] == leader and entry["uid"] == (P["uid"], P["uid"])
            and st["start"] >= P["start"]):
        return False
    if pid == leader:
        return entry["kind"] == "leader"
    kind = entry["kind"]
    if kind is None or kind == "leader":
        return False
    parent = info.get(st["ppid"])
    return parent is not None and parent["kind"] in PARENTS[kind] and verified(info, st["ppid"], leader, hops + 1)


def recheck(pid, entry, skew=0, bound=None):
    """Same instance as at binding? 'SAME', 'EXITED' or 'CHANGED' (also when unreadable). The PPID must be unchanged,
    except that a bound member whose original parent is a bound member that we have seen exit may be re-parented."""
    st = read_stat(pid)
    if st == EXITED:
        return "EXITED"
    if st == UNREADABLE:
        return "CHANGED"
    want = entry["st"]
    try:
        same = (st["start"] == want["start"] + skew and st["pgrp"] == want["pgrp"]
                and st["session"] == want["session"]
                and (st["ppid"] == want["ppid"]
                     or (bound is not None and want["ppid"] in bound and gone(want["ppid"], bound[want["ppid"]]["fd"])))
                and read_uid(pid) == entry["uid"] and read_cmd(pid) == entry["cmd"])
    except (FileNotFoundError, ProcessLookupError):
        return "EXITED"
    except OSError:
        return "CHANGED"
    return "SAME" if same else "CHANGED"


def bind(pid, entry, skew=0):
    try:
        fd = pidfd_open(pid)
    except ProcessLookupError:
        return None, "EXITED"
    except OSError:
        return None, "CHANGED"
    status = recheck(pid, entry, skew)
    if status != "SAME":
        os.close(fd)
        return None, status
    return fd, "BOUND"


def exited(fd):
    poller = select.poll()
    poller.register(fd, select.POLLIN)
    return bool(poller.poll(0))


def gone(pid, fd):
    """Confirmed exit of a bound process (its pidfd reports exit); the fault hook can deny it."""
    return pid not in P["test_fake_alive"] and exited(fd)


def kill(pid, fd):
    if pid in P["test_kill_error"]:
        return "ERROR:test_kill_error"
    try:
        pidfd_send_signal(fd, signal.SIGKILL)
        return "SENT"
    except ProcessLookupError:
        return "EXITED"
    except OSError as exc:
        return "ERROR:%s" % exc.errno


def wait_confirmed(pairs, seconds):
    """pairs: [(pid, fd)]. Returns the PIDs not confirmed exited when the deadline passes (empty = all confirmed)."""
    end = time.monotonic() + seconds
    while True:
        alive = [pid for pid, fd in pairs if not gone(pid, fd)]
        if not alive or time.monotonic() >= end:
            return alive
        time.sleep(0.1)


def complete_scan(stage):
    try:
        rows, unreadable = scan()
    except ScanError as exc:
        finish("SCAN_FAILED_" + stage, error=str(exc))
    if unreadable:
        finish("SCAN_INCOMPLETE_" + stage, unreadable=sorted(unreadable)[:20])
    return rows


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
    if leader not in rows:
        group = sorted(pid for pid, st in rows.items() if st["pgrp"] == leader)
        finish("ALREADY_GONE" if not group else "LEADER_GONE_MEMBERS_REMAIN", members=group)
    info, bad = group_table(rows, leader)
    if info is None:
        finish("SCAN_INCOMPLETE", unreadable_member=bad)
    lead = info.get(leader)
    if lead is None or not (lead["st"]["pgrp"] == leader and lead["st"]["session"] == leader
                            and lead["st"]["start"] == P["start"] and lead["uid"] == (P["uid"], P["uid"])
                            and lead["kind"] == "leader"):
        finish("IDENTITY_DIFFERS", observed=lead)
    for pid in sorted(info):
        if not verified(info, pid, leader):
            e = info[pid]
            finish("MEMBER_IDENTITY_DIFFERS", pid=pid, cmd=e["cmd"], kind=e["kind"], ppid=e["st"]["ppid"],
                   session=e["st"]["session"])
    listing = {str(pid): {"kind": e["kind"], "cmd": e["cmd"][:4], "ppid": e["st"]["ppid"]} for pid, e in info.items()}
    if P["mode"] == "check":
        finish("IDENTITY_VERIFIED", snapshot=listing)
    bound = {}
    for pid in sorted(info):
        fd, status = bind(pid, info[pid], P["skew"])
        if status == "CHANGED":
            for other in bound.values():
                os.close(other["fd"])
            finish("STOP_ABORTED_UNVERIFIABLE", pid=pid, at="binding", snapshot=listing, signals_sent=0)
        if fd is not None:
            bound[pid] = dict(info[pid], fd=fd)
    if P["test_touch"]:
        open(P["test_touch"], "a").close()
    if P["test_pause"]:
        time.sleep(P["test_pause"])
    for pid, entry in bound.items():
        if recheck(pid, entry, bound=bound) == "CHANGED":
            finish("STOP_ABORTED_UNVERIFIABLE", pid=pid, at="recheck_before_first_signal", snapshot=listing,
                   signals_sent=0)
    killed, unverified, added = {}, set(), {}

    def halt(tag, **extra):
        finish(tag, killed=killed, snapshot=listing, added=added, **extra)

    def stage_kill(members, stage, round_number):
        """KILL each member after its re-check; any error or unconfirmed exit halts all further signalling."""
        sent = []
        for pid in members:
            status = recheck(pid, bound[pid], bound=bound)
            if status == "EXITED":
                continue
            if status != "SAME":
                halt("STILL_PRESENT_UNVERIFIED", reason="identity changed before KILL", pid=pid, stage=stage,
                     round=round_number)
            result = kill(pid, bound[pid]["fd"])
            killed[str(pid)] = result
            if result not in ("SENT", "EXITED"):
                halt("STOP_HALTED_SIGNAL_ERROR", pid=pid, stage=stage, round=round_number)
            sent.append(pid)
        still = wait_confirmed([(pid, bound[pid]["fd"]) for pid in sent], 3)
        if still:
            halt("STOP_HALTED_EXIT_UNCONFIRMED", alive=still, stage=stage, round=round_number)

    for round_number in range(5):
        # parents first, stage by stage: shells (no more spawning), then xargs (no more cat), then the rest; a stage
        # starts only after every member KILLed in the stage before has a confirmed exit
        alive = [pid for pid, e in bound.items() if pid != leader and not gone(pid, e["fd"])]
        for stage in (0, 1, 2):
            stage_kill(sorted(pid for pid in alive if KILL_ORDER.get(bound[pid]["kind"], 2) == stage), stage,
                       round_number)
        rows = complete_scan("AFTER_KILL")
        info2, bad = group_table(rows, leader)
        if info2 is None:
            halt("SCAN_INCOMPLETE_AFTER_KILL", unreadable_member=bad)
        new_bound = False
        for pid in sorted(info2):
            if pid in bound or pid == leader:
                continue
            entry = info2[pid]
            parent = bound.get(entry["st"]["ppid"])
            kind = entry["kind"]
            ok = (kind is not None and kind != "leader" and entry["st"]["session"] == leader
                  and entry["uid"] == (P["uid"], P["uid"]) and entry["st"]["start"] >= P["start"]
                  and parent is not None and parent["kind"] in PARENTS[kind]
                  and not gone(entry["st"]["ppid"], parent["fd"])
                  and recheck(entry["st"]["ppid"], parent, bound=bound) == "SAME")
            if not ok:
                unverified.add(pid)
                continue
            fd, status = bind(pid, entry)
            if status == "BOUND":
                bound[pid] = dict(entry, fd=fd)
                added[str(pid)] = entry["cmd"][:4]
                new_bound = True
            elif status != "EXITED":
                unverified.add(pid)
        if not new_bound and all(gone(pid, e["fd"]) for pid, e in bound.items() if pid != leader):
            break
    pending = [pid for pid, e in bound.items() if pid != leader and not gone(pid, e["fd"])]
    if pending:
        halt("STOP_HALTED_EXIT_UNCONFIRMED", alive=pending, stage="after_rounds")
    if leader in bound:  # only reached when every other bound member has a confirmed exit
        if wait_confirmed([(leader, bound[leader]["fd"])], 5):
            status = recheck(leader, bound[leader], bound=bound)
            if status == "SAME":
                result = kill(leader, bound[leader]["fd"])
                killed[str(leader)] = result
                if result not in ("SENT", "EXITED"):
                    halt("STOP_HALTED_SIGNAL_ERROR", pid=leader, stage="leader")
                if wait_confirmed([(leader, bound[leader]["fd"])], 3):
                    halt("STOP_HALTED_EXIT_UNCONFIRMED", alive=[leader], stage="leader")
            elif status != "EXITED":
                halt("STILL_PRESENT_UNVERIFIED", reason="leader changed before KILL")
    for _ in range(26):  # settle: unbound leftovers may exit by themselves; they are never signalled
        rows = complete_scan("FINAL")
        remaining = sorted(pid for pid, st in rows.items() if st["pgrp"] == leader)
        if not remaining:
            break
        time.sleep(0.2)
    bound_alive = [pid for pid, e in bound.items() if not gone(pid, e["fd"])]
    detail = dict(snapshot=listing, killed=killed, added=added, remaining=remaining, bound_alive=bound_alive,
                  unverified=sorted(unverified))
    if remaining or bound_alive:
        finish("STILL_PRESENT_UNVERIFIED" if (unverified or (remaining and not bound_alive)) else "STILL_PRESENT",
               **detail)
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
@DATA@
cat > warm.sh <<'WARM_EOF'
@WARM@
WARM_EOF
setsid nohup nice -n 10 timeout 259200 /bin/sh "$d/warm.sh" > warm.out 2> warm.err < /dev/null & echo $! > warm.pid
sleep 2
p=$(cat warm.pid); rest=$(cat /proc/$p/stat); rest=${rest##*) }
echo "DUMMY pid=$p start=$(echo "$rest" | cut -d' ' -f20)"
'''

DUMMY_KINDS = {
    "plain": ("", "while :; do sleep 1 & wait $!; done"),
    "loop": ("mkdir data; i=0; while [ $i -lt 20 ]; do head -c 2000000 /dev/zero > data/f$i; i=$((i+1)); done",
             "while :; do s=$(date +%s); find DIR/data -type f -print0 | xargs -0 cat > /dev/null; "
             "e=$(date +%s); echo \"$s $e\" >> DIR/passes.log; sleep 1; done"),
    # the D0 loop's own find tokens; data/x/agents.npy is a FIFO, so cat blocks inside the find | xargs cat phase
    "fifo": ("mkdir -p data/x data/y; mkfifo data/x/agents.npy; head -c 1000 /dev/zero > data/y/matrix.npy",
             "while :; do s=$(date +%s); find DIR/data \( -name agents.npy -o -name matrix.npy \) -print0 | "
             "xargs -0 cat > /dev/null; e=$(date +%s); echo \"$s $e\" >> DIR/passes.log; sleep 120; done"),
    "morph": ("", "while :; do if [ -f DIR/morph ]; then exec tail -f /dev/null; fi; sleep 1 & wait $!; done"),
    "late": ("", "while :; do if [ -f DIR/spawn ]; then rm -f DIR/spawn; "
                 "sh -c 'trap \"echo TERM > DIR/got_term; exit 0\" TERM; sleep 20 & wait $!' & fi; "
                 "sleep 1 & wait $!; done"),
    "odd": ("", "while :; do tail -f /dev/null & wait $!; done"),
}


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


def params_for(mode, pid, start, directory, root, *, skew=0, test_unreadable=(), extra_allowed=(),
               test_touch=None, test_pause=0, test_fake_alive=(), test_kill_error=()):
    return {"mode": mode, "pid": pid, "start": start, "dir": directory, "root": root, "uid": UID, "skew": skew,
            "test_unreadable": list(test_unreadable), "extra_allowed": list(extra_allowed),
            "test_touch": test_touch, "test_pause": test_pause, "test_fake_alive": list(test_fake_alive),
            "test_kill_error": list(test_kill_error)}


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
    tags = re.findall(r"^(?:RESULT|RESCAN|PROBE)=(\S+)", out, re.M)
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
    data, warm = DUMMY_KINDS[kind]
    source = (DUMMY_START.replace("@DIR@", directory).replace("@DATA@", data)
              .replace("@WARM@", warm.replace("DIR", directory)))
    code, out, _ = ssh(source, record, "start_dummy_" + kind, python=False)
    found = re.search(r"DUMMY pid=(\d+) start=(\d+)", out)
    if code != 0 or not found:
        raise StopError("dummy did not start: " + out[-300:])
    return int(found.group(1)), int(found.group(2))


def shell(record, step, text):
    return ssh(text, record, step, python=False)


def selftest(label, record):
    outcomes = record.setdefault("outcomes", {})

    def expect(step, got, want):
        outcomes[step] = {"expected": want, "result": got, "ok": got == want}

    def tag(step, warmer, mode="stop", **hooks):
        pid, start, directory, root = warmer
        _, _, got = ssh(program(REMOTE_BODY, params_for(mode, pid, start, directory, root, **hooks)), record, step)
        return got

    def last(step):
        return [s for s in record["steps"] if s["step"] == step][-1].get("detail") or {}

    base = SELFTESTS + "/warmstop7test_%s_" % label
    # A: refusals, abort before any signal, normal stop
    a = base + "a"
    pid, start = start_dummy(record, a, "plain")
    wa = (pid, start, a, None)
    expect("wrong_start", tag("wrong_start", (pid, start + 1, a, None)), "IDENTITY_DIFFERS")
    expect("wrong_pid", tag("wrong_pid", (pid + 1, start, a, None)), "PIDFILE_DIFFERS")
    expect("leader_unreadable", tag("leader_unreadable", wa, test_unreadable=[pid]), "UNVERIFIABLE_LEADER")
    expect("scan_incomplete", tag("scan_incomplete", wa, test_unreadable=[1]), "SCAN_INCOMPLETE")
    expect("bind_recheck_mismatch_no_signal", tag("bind_recheck_mismatch", wa, skew=1), "STOP_ABORTED_UNVERIFIABLE")
    expect("alive_after_abort", stop_or_check("check", wa, record)[1], "IDENTITY_VERIFIED")
    expect("stop_plain", stop_or_check("stop", wa, record)[1], "STOPPED_AND_RESCAN_EMPTY")
    expect("again", tag("again", wa), "ALREADY_GONE")
    # L: the real warm-loop shape (date, find | xargs cat, sleep), stopped at different moments
    kinds_seen = set()
    for n, delay in enumerate(("0.3", "1.1", "2.4")):
        d = base + "loop%d" % n
        pid, start = start_dummy(record, d, "loop")
        shell(record, "delay_loop%d" % n, "sleep %s" % delay)
        expect("check_loop%d" % n, stop_or_check("check", (pid, start, d, d + "/data"), record)[1],
               "IDENTITY_VERIFIED")
        kinds_seen |= {v["kind"] for v in last("check")["snapshot"].values()}
        expect("stop_loop%d" % n, stop_or_check("stop", (pid, start, d, d + "/data"), record)[1],
               "STOPPED_AND_RESCAN_EMPTY")
        kinds_seen |= {v["kind"] for v in last("stop")["snapshot"].values()}
    # F: stopped inside the find | xargs cat phase (cat blocked on a FIFO), as the real D0 loop spends its pass
    f = base + "fifo"
    pid, start = start_dummy(record, f, "fifo")
    expect("check_fifo", stop_or_check("check", (pid, start, f, f + "/data"), record)[1], "IDENTITY_VERIFIED")
    fifo_kinds = {v["kind"] for v in last("check")["snapshot"].values()}
    expect("fifo_snapshot_has_xargs_and_cat", {"xargs", "cat"} <= fifo_kinds, True)
    kinds_seen |= fifo_kinds
    expect("stop_fifo", stop_or_check("stop", (pid, start, f, f + "/data"), record)[1], "STOPPED_AND_RESCAN_EMPTY")
    record["loop_kinds_seen"] = sorted(kinds_seen)
    # M: the shell execs into a foreign command after binding: no signal at all
    m = base + "m"
    pid, start = start_dummy(record, m, "morph")
    wm = (pid, start, m, None)
    expect("identity_change_after_binding_no_signal",
           tag("morph", wm, test_touch=m + "/morph", test_pause=3), "STOP_ABORTED_UNVERIFIABLE")
    expect("morphed_alive", stop_or_check("check", wm, record, extra_allowed=["tail"])[1], "IDENTITY_VERIFIED")
    expect("stop_morphed", stop_or_check("stop", wm, record, extra_allowed=["tail"])[1], "STOPPED_AND_RESCAN_EMPTY")
    # K: a member appears after binding with a foreign command; it must receive no signal at all
    k = base + "k"
    pid, start = start_dummy(record, k, "late")
    wk = (pid, start, k, None)
    expect("late_member_left_unsignalled", tag("late", wk, test_touch=k + "/spawn", test_pause=3),
           "STILL_PRESENT_UNVERIFIED")
    expect("late_member_still_running", bool(last("late").get("remaining")), True)
    _, out, _ = shell(record, "got_term_check", "test -e %s/got_term && echo PROBE=GOT_TERM || echo PROBE=NO_TERM" % k)
    expect("late_member_received_no_term", "PROBE=NO_TERM" in out, True)
    shell(record, "wait_late_exit", "sleep 22")
    expect("late_group_empty_after_own_exit", tag("late_again", wk), "ALREADY_GONE")
    # O: a foreign command in the group from the start: no signal; then stopped with a test allowance
    o = base + "o"
    pid, start = start_dummy(record, o, "odd")
    wo = (pid, start, o, None)
    expect("foreign_member_no_signal", tag("odd", wo), "MEMBER_IDENTITY_DIFFERS")
    expect("odd_alive", stop_or_check("check", wo, record, extra_allowed=["tail"])[1], "IDENTITY_VERIFIED")
    expect("stop_odd", stop_or_check("stop", wo, record, extra_allowed=["tail"])[1], "STOPPED_AND_RESCAN_EMPTY")
    # H: the shell stays "alive" past the stage deadline (fault hook): halt, nothing after stage 0, no leader KILL
    h = base + "halt"
    pid, start = start_dummy(record, h, "plain")
    wh = (pid, start, h, None)
    stop_or_check("check", wh, record)
    sh_pid = int(next(k for k, v in last("check")["snapshot"].items() if v["kind"] == "sh"))
    expect("parent_alive_past_deadline_halts", tag("halt_unconfirmed", wh, test_fake_alive=[sh_pid]),
           "STOP_HALTED_EXIT_UNCONFIRMED")
    detail = last("halt_unconfirmed")
    expect("halt_signalled_only_the_shell", sorted(detail.get("killed", {})), [str(sh_pid)])
    expect("halt_reported_stage_0", detail.get("stage"), 0)
    shell(record, "wait_halt_leftovers", "sleep 4")
    expect("halt_group_gone_by_itself", tag("halt_again", wh), "ALREADY_GONE")
    # E: the shell's KILL returns an error (fault hook): halt at once, nothing else signalled, the group intact
    e = base + "err"
    pid, start = start_dummy(record, e, "plain")
    we = (pid, start, e, None)
    stop_or_check("check", we, record)
    sh_pid = int(next(k for k, v in last("check")["snapshot"].items() if v["kind"] == "sh"))
    expect("signal_error_halts", tag("kill_error", we, test_kill_error=[sh_pid]), "STOP_HALTED_SIGNAL_ERROR")
    expect("signal_error_signalled_nothing", last("kill_error").get("killed"), {str(sh_pid): "ERROR:test_kill_error"})
    expect("signal_error_group_intact", stop_or_check("check", we, record)[1], "IDENTITY_VERIFIED")
    expect("stop_after_signal_error", stop_or_check("stop", we, record)[1], "STOPPED_AND_RESCAN_EMPTY")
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
    folder = RECORDS / ("warmstop7_%s_%s_%s" % (mode, name, probe_label))
    if folder.exists():
        raise StopError("record already exists: " + str(folder))
    claim_probe(folder_probe, "warm_stop_v7:%s:%s" % (mode, name), folder)
    record = {"tool": "warm_stop_v7", "mode": mode, "target": name, "probe": probe, "retry": False, "steps": [],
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
