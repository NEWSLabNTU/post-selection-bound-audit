# -*- coding: utf-8 -*-
"""Stop the running qraw1002 attempt early (amendment v5.5, 2026-11-12, user: "同意，提前停掉"): one SIGKILL to
the training child's group leader on 241, pidfd-bound and identity-checked; nothing else is signalled.

The target is the stage's `run-one` child of a4_dr_qraw1002 (admission 1). The stage (a4_remote_stage_v17r)
notices the leader's exit, ends the child's whole process group with its own reviewed end_groups, records the run
as CHILD_FAILED (exit code -9 is not a re-admission code: only 3 and 5 re-queue) and finishes; the supervisor and
watchdog close as usual. No signal goes to the watchdog, the supervisor, the stage or any other process.

Identity (all must hold; read again after the pidfd is bound, immediately before the signal):
- uid 1000090; /proc/<pid>/stat starttime equal to the value the `check` mode recorded (stop takes it from that
  check record); process group == pid; session == the watchdog's PID; parent == the stage's PID;
- cmdline exactly: SERVER_PY -I -B <bundle2>/a4_remote_stage_v17r.py run-one --spec <task>/task_spec.json
  --spec-sha256 <pinned> --index 0 --admission 1, then exactly the four deadline options with one value each;
- parent cmdline: contains <bundle2>/a4_remote_stage_v17r.py and the task's spec path, and not `run-one`;
- session leader cmdline: contains <bundle2>/a4_detached_supervisor_v15.py, `watchdog` and the task root.
Preconditions (check and stop): a fresh 241 read-only probe (at most 15 min old, inspection CLEAR) whose output
shows the target's run-one line with its parent; each probe is single-use (exclusive USED_BY.json).
Modes:
  check <probe>             identity only, no signal; records the starttime
  stop <probe> <check dir>  the single SIGKILL; waits up to 30 s for the leader's exit (pidfd readable); then reads
                            the task's batch/batch_state.json (read-only) every 5 s, up to 120 s, until the run's
                            status is no longer RUNNING
  selftest <probe>          on 241: a dummy tree of ours with the same shape (dummy watchdog as session leader ->
                            dummy stage -> dummy run-one in its own group with a worker) under a fresh selftests/
                            folder; refusals (wrong start, wrong argv, wrong parent, wrong leader, wrong uid, wrong
                            pgid) send nothing; one real stop kills only the dummy leader (the dummy stage, the
                            dummy watchdog and the dummy worker stay alive); the dummy tree is then removed
usage: python -I -B stop_rerun_child_v1.py {check|stop|selftest} <probe_label> [<check record dir>]
"""
from __future__ import annotations

import hashlib
import json
import re
import shlex
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE_DIR = HERE.parent / "POST_20261110_FORMAL_CHAIN_V1" / "RERUN_V1_241"
sys.path.insert(0, str(SITE_DIR))
import first_d0_server_request_runner_v3 as transport  # noqa: E402
from readonly_server_probe_v2 import REMOTE as PROBE_REMOTE  # noqa: E402
if transport.HOST != "thsxw@10.4.42.241" or Path(transport.__file__).resolve().parent != SITE_DIR.resolve():
    raise SystemExit("241 transport differs")

WORK = "/home/thsxw/skillformer_obs_boundary_v1"
SERVER_PY = WORK + "/env/sf_server_cu128/bin/python"
BUNDLE = WORK + "/a4_dr_bundle2"
TASK = WORK + "/a4_dr_qraw1002"
TARGET = {"pid": 3901933, "ppid": 3901219, "sid": 3901173, "uid": 1000090,
          "argv_prefix": [SERVER_PY, "-I", "-B", BUNDLE + "/a4_remote_stage_v17r.py", "run-one", "--spec",
                          TASK + "/task_spec.json", "--spec-sha256",
                          "8f326263ae1fa67f2d7c525c0341db608c78abcda9c7d1677eaf10670b1abb5d", "--index", "0",
                          "--admission", "1"],
          "argv_tail_keys": ["--admitted-monotonic", "--supervised-deadline-monotonic", "--auth-deadline-monotonic",
                             "--auth-expires-at"],
          "parent_must": [BUNDLE + "/a4_remote_stage_v17r.py", TASK + "/task_spec.json"],
          "leader_must": [BUNDLE + "/a4_detached_supervisor_v15.py", "watchdog", TASK]}
STATE = {"path": TASK + "/batch/batch_state.json", "run": "qraw1002"}
PROBES = HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1" / "SERVER_PROBES"
RECORDS = HERE / "SERVER_SANITY"
MAX_PROBE_AGE = 15 * 60
SSH_TIMEOUT = 300

FUNCS = r'''
import ctypes, errno, json, os, platform, select, signal, sys, time
# pidfd with the raw-syscall fallback, copied verbatim from warm_stop_v7 lines 102-124 (reviewed; the 241
# env's Python has no os.pidfd_open)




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


def stat(pid):
    raw = open("/proc/%d/stat" % pid).read()
    rest = raw[raw.rindex(")") + 2:].split()
    return {"ppid": int(rest[1]), "pgid": int(rest[2]), "sid": int(rest[3]), "start": int(rest[19])}


def argv(pid):
    return [x.decode("utf-8", "replace") for x in open("/proc/%d/cmdline" % pid, "rb").read().split(b"\0")[:-1]]


def uid(pid):
    for line in open("/proc/%d/status" % pid):
        if line.startswith("Uid:"):
            return int(line.split()[1])


def identity(t):
    """(ok, detail) for the target t; every field must match."""
    try:
        s, a, u = stat(t["pid"]), argv(t["pid"]), uid(t["pid"])
        pa, la = " ".join(argv(t["ppid"])), " ".join(argv(t["sid"]))
    except (OSError, ValueError, IndexError) as exc:
        return False, {"error": str(exc)[:200]}
    n, keys = len(t["argv_prefix"]), t["argv_tail_keys"]
    tail = a[n:]
    checks = {
        "uid": u == t["uid"], "ppid": s["ppid"] == t["ppid"], "pgid": s["pgid"] == t["pid"],
        "sid": s["sid"] == t["sid"], "start": t.get("start") is None or s["start"] == t["start"],
        "argv_prefix": a[:n] == t["argv_prefix"],
        "argv_tail": len(tail) == 2 * len(keys) and tail[0::2] == keys,
        "parent": all(m in pa for m in t["parent_must"]) and "run-one" not in pa,
        "leader": all(m in la for m in t["leader_must"]),
    }
    return all(checks.values()), {"checks": checks, "start": s["start"]}


def stop_target(t):
    """One SIGKILL through a pidfd bound before the final identity check; returns the result tag."""
    if not isinstance(t.get("start"), int):
        return "STOP_ABORTED_NO_START"
    fd = pidfd_open(t["pid"])
    try:
        ok, detail = identity(t)
        if not ok:
            return "STOP_ABORTED_UNVERIFIABLE"
        pidfd_send_signal(fd, signal.SIGKILL)
        ready, _, _ = select.select([fd], [], [], 30)
        return "KILLED_EXITED" if ready else "KILLED_EXIT_UNCONFIRMED"
    finally:
        os.close(fd)


def wait_state(path, run, rounds=25):
    status = None
    for _ in range(rounds):
        try:
            status = json.load(open(path))["runs"][run]["status"]
        except (OSError, ValueError, KeyError) as exc:
            status = "UNREADABLE:" + str(exc)[:80]
        if status != "RUNNING" and not status.startswith("UNREADABLE"):
            break
        time.sleep(5)
    return status
'''

MAIN = r'''
P = json.loads(sys.stdin.readline())
t = P["target"]
ok, detail = identity(t)
print("DETAIL=" + json.dumps(detail))
if not ok:
    print("RESULT=IDENTITY_DIFFERS")
elif P["mode"] == "check":
    print("RESULT=IDENTITY_VERIFIED")
else:
    result = stop_target(t)
    print("RESULT=" + result)
    if result.startswith("KILLED"):
        print("STATE=" + json.dumps({"run_status": wait_state(P["state"]["path"], P["state"]["run"])}))
'''

SELFTEST = r'''
import subprocess
P = json.loads(sys.stdin.readline())
base = P["base"]
os.mkdir(base)
py = sys.executable
results = {}
child_code = "import subprocess,sys,time;subprocess.Popen([sys.executable,'-c','import time;time.sleep(900)']);time.sleep(900)"
stage_code = ("import os,subprocess,sys,time;"
              "c=subprocess.Popen([sys.executable,'-I','-B','-c',%r,'run'+'-one','--spec',sys.argv[1]+'/task_spec.json',"
              "'--index','0','--admission','1','--a','1','--b','2'],preexec_fn=lambda:os.setpgid(0,0));"
              "open(sys.argv[1]+'/child.pid','w').write(str(c.pid));time.sleep(900)") % child_code
watch_code = ("import subprocess,sys,time;subprocess.Popen([sys.executable,'-c',%r,sys.argv[1],'stagemark']);"
              "time.sleep(900)") % stage_code
# dummy tree: watchdog (session leader) -> stage -> run-one (own group) -> worker; no pipe to this SSH session
leader = subprocess.Popen([py, "-c", watch_code, base, "watchdog"], start_new_session=True,
                          stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
child = None


def ppid_of(p):
    try:
        return stat(int(p))["ppid"]
    except (OSError, ValueError, IndexError):
        return None


def zombie_or_gone(pid):
    try:
        return open("/proc/%d/stat" % pid).read().split(")")[1].split()[0] in ("Z", "X")
    except OSError:
        return True


try:
    for _ in range(300):
        if os.path.exists(base + "/child.pid") and open(base + "/child.pid").read().strip():
            break
        time.sleep(0.1)
    child = int(open(base + "/child.pid").read())
    stage = stat(child)["ppid"]
    workers = []
    for _ in range(300):
        workers = [int(p) for p in os.listdir("/proc") if p.isdigit() and ppid_of(p) == child]
        if workers:
            break
        time.sleep(0.1)
    worker = workers[0]
    good = {"pid": child, "ppid": stage, "sid": leader.pid, "uid": os.getuid(),
            "argv_prefix": [py, "-I", "-B", "-c", child_code, "run-one", "--spec", base + "/task_spec.json",
                            "--index", "0", "--admission", "1"], "argv_tail_keys": ["--a", "--b"],
            "parent_must": ["stagemark", base], "leader_must": ["watchdog", base]}
    ok, d = identity(good)
    results["check_good"] = ok
    good["start"] = d.get("start")
    start = good["start"] or 0
    bad = {"start": dict(good, start=start + 1), "argv": dict(good, argv_tail_keys=["--a"]),
           "parent": dict(good, ppid=leader.pid), "leader": dict(good, leader_must=["nope"]),
           "uid": dict(good, uid=good["uid"] + 1), "pgid": dict(good, pid=stage, ppid=leader.pid)}
    for name, t in bad.items():
        results["refuse_" + name] = stop_target(t)
    results["all_alive_after_refusals"] = not any(zombie_or_gone(p) for p in (leader.pid, stage, child, worker))
    results["stop_no_start"] = stop_target(dict(good, start=None))
    results["stop"] = stop_target(good)
    time.sleep(0.5)
    results["child_gone"] = zombie_or_gone(child)
    results["stage_alive"] = not zombie_or_gone(stage)
    results["leader_alive"] = not zombie_or_gone(leader.pid)
    results["worker_alive"] = not zombie_or_gone(worker)
except Exception as exc:
    results["error"] = repr(exc)[:300]
finally:
    # cleanup: only the dummy groups this selftest created (its own new session)
    for group in [g for g in (child, leader.pid) if g]:
        try:
            os.killpg(group, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass
    leader.wait()
    time.sleep(0.5)


def cmd_of(p):
    try:
        return open("/proc/%s/cmdline" % p, "rb").read()
    except OSError:
        return b""


results["leftovers"] = len([p for p in os.listdir("/proc") if p.isdigit() and base.encode() in cmd_of(p)])
expect = {"check_good": True, "refuse_start": "STOP_ABORTED_UNVERIFIABLE", "refuse_argv": "STOP_ABORTED_UNVERIFIABLE",
          "refuse_parent": "STOP_ABORTED_UNVERIFIABLE", "refuse_leader": "STOP_ABORTED_UNVERIFIABLE",
          "refuse_uid": "STOP_ABORTED_UNVERIFIABLE", "refuse_pgid": "STOP_ABORTED_UNVERIFIABLE",
          "all_alive_after_refusals": True, "stop_no_start": "STOP_ABORTED_NO_START", "stop": "KILLED_EXITED",
          "child_gone": True, "stage_alive": True, "leader_alive": True, "worker_alive": True, "leftovers": 0}
print("DETAIL=" + json.dumps(results))
print("RESULT=" + ("SELFTEST_PASS" if all(results.get(k) == v for k, v in expect.items()) else "SELFTEST_FAIL"))
'''


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def now():
    return datetime.now(timezone.utc)


def verify_probe(label, pid=None):
    folder = PROBES / label
    receipt = json.loads((folder / "PROBE.json").read_bytes())
    inspection = json.loads((folder / "INSPECTION.json").read_bytes())
    stdout = (folder / "stdout.txt").read_bytes()
    digest = sha(stdout)
    if not (receipt.get("label") == label == inspection.get("probe_label") and receipt.get("exit_code") == 0
            and receipt.get("read_only") is True and receipt.get("argv", [None])[-1] == PROBE_REMOTE
            and "thsxw@10.4.42.241" in receipt.get("argv", [])
            and receipt.get("stdout_sha256") == digest == inspection.get("stdout_sha256")
            and inspection.get("verdict") == "CLEAR"):
        raise SystemExit("probe is not a CLEAR 241 read-only probe record of these bytes")
    age = (now() - datetime.fromisoformat(receipt["finished_at_utc"])).total_seconds()
    if not 0 <= age <= MAX_PROBE_AGE:
        raise SystemExit("probe is not fresh: %.0f s" % age)
    if pid is not None and not re.search(r"(?m)^\s*%d\s+%d\s.*a4_remote_stage_v17r\.py run-one --spec %s/task_spec\.json"
                                         % (pid, TARGET["ppid"], re.escape(TASK)), stdout.decode("utf-8", "replace")):
        raise SystemExit("probe does not show the target's run-one line")
    with open(folder / "USED_BY.json", "xb") as stream:  # single use
        stream.write(json.dumps({"tool": "stop_rerun_child_v1", "at_utc": now().isoformat()}).encode())
    return {"label": label, "age_seconds": age, "stdout_sha256": digest}


def run_remote(program, payload, record, step):
    remote = "/usr/bin/timeout -k 5 %d %s -I -B -c %s" % (SSH_TIMEOUT - 30, SERVER_PY, shlex.quote(program))
    entry = {"step": step, "program_sha256": sha(program.encode()), "payload": payload,
             "started_at_utc": now().isoformat()}
    try:
        done = subprocess.run(transport.ssh_argv(remote), input=(json.dumps(payload) + "\n").encode(),
                              capture_output=True, timeout=SSH_TIMEOUT)
        code, out, err = done.returncode, done.stdout.decode("utf-8", "replace"), done.stderr.decode("utf-8", "replace")
    except subprocess.TimeoutExpired as exc:
        code, out, err = None, (exc.stdout or b"").decode("utf-8", "replace"), "timeout"
    entry.update(exit_code=code, stdout=out[-8000:], stderr=err[-2000:], finished_at_utc=now().isoformat())
    tags = re.findall(r"^RESULT=(\S+)", out, re.M)
    entry["result"] = tags[-1] if tags else None
    record["steps"].append(entry)
    return code, out, entry["result"]


def main(argv):
    if len(argv) < 2 or argv[0] not in ("check", "stop", "selftest"):
        raise SystemExit(__doc__)
    mode, label = argv[0], argv[1]
    RECORDS.mkdir(exist_ok=True)
    folder = RECORDS / ("%s_%s" % (mode, label))
    folder.mkdir(exist_ok=False)
    record = {"tool": "stop_rerun_child_v1", "tool_sha256": sha(Path(__file__).read_bytes()), "mode": mode,
              "target": TARGET, "steps": []}
    ok = False
    try:
        if mode == "check":
            record["probe"] = verify_probe(label, TARGET["pid"])
            code, out, result = run_remote(FUNCS + MAIN, {"mode": "check", "target": TARGET, "state": STATE},
                                           record, "check")
            details = re.findall(r"^DETAIL=(.*)$", out, re.M)
            record["detail"] = json.loads(details[-1]) if details else None
            record["result"] = result
            record["start"] = (record["detail"] or {}).get("start")
            ok = code == 0 and result == "IDENTITY_VERIFIED"
        elif mode == "stop":
            if len(argv) != 3:
                raise SystemExit("stop needs the check record folder")
            raw = (Path(argv[2]) / "RECORD.json").read_bytes()
            check = json.loads(raw)
            if not (check.get("mode") == "check" and check.get("result") == "IDENTITY_VERIFIED"
                    and type(check.get("start")) is int and check.get("target") == TARGET):
                raise SystemExit("the check record is not a verified check of this target")
            record["check_record"] = {"path": str(Path(argv[2]).resolve()), "sha256": sha(raw)}
            record["probe"] = verify_probe(label, TARGET["pid"])
            code, out, result = run_remote(FUNCS + MAIN, {"mode": "stop", "target": dict(TARGET, start=check["start"]),
                                                          "state": STATE}, record, "stop")
            record["result"] = result
            states = re.findall(r"^STATE=(.*)$", out, re.M)
            record["state_after"] = json.loads(states[-1]) if states else None
            ok = code == 0 and result == "KILLED_EXITED"
        else:
            record["probe"] = verify_probe(label)
            base = WORK + "/selftests/stopchild_" + label
            code, out, result = run_remote(FUNCS + SELFTEST, {"base": base}, record, "selftest")
            details = re.findall(r"^DETAIL=(.*)$", out, re.M)
            record["detail"] = json.loads(details[-1]) if details else None
            record["result"] = result
            ok = code == 0 and result == "SELFTEST_PASS"
    finally:
        (folder / "RECORD.json").write_bytes(json.dumps(record, indent=1, ensure_ascii=False).encode("utf-8"))
    print(json.dumps({"result": record.get("result"), "ok": ok, "record": str(folder), "start": record.get("start"),
                      "detail": record.get("detail"), "state_after": record.get("state_after")}, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
