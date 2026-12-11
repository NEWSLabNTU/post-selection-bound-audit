# -*- coding: utf-8 -*-
"""Stop one of our page-cache warmers by verified identity, with evidence first (v3; supersedes warm_stop_v2).

v3 (Codex review round 2, item 6):
- Evidence before any signal. The probe must be fresh and authentic: PROBE.json outcome COMPLETED, exit 0, read-only,
  finished within MAX_PROBE_AGE of now, stdout SHA equal to PROBE.json and to a CLEAR INSPECTION.json, and (for
  check/stop) its stdout must show the warmer's PID running warm.sh. The record folder (one per mode, target and
  probe label) is created exclusively, with ATTEMPT.json, BEFORE the SSH; a second attempt therefore needs a new
  probe, and a timeout or crash still leaves a record (result UNCERTAIN).
- Scans cannot fail silently: every process scan captures `ps` output and its exit status and must contain the
  scanning shell's own PID; otherwise SCAN_FAILED and no (further) signal.
- KILL only to re-verified members: after the 10 s TERM grace, every remaining member must still have process group
  = session = the leader PID and our uid; the KILL goes to those explicit PIDs. Any difference: no KILL.
- Success = transport exit 0 AND RESULT=STOPPED (a verified scan with no member left) AND an independent second SSH
  re-scan (by group ID and by the warm.sh path) that is empty and itself verified.
Identity (unchanged from v2): warm.pid equals the pinned PID; /proc starttime ticks equal the pinned value; process
group = session = PID; our uid; cmdline exactly `timeout 259200 /bin/sh <dir>/warm.sh`. Signals use procps
`/bin/kill` (dash's builtin rejects a negative group ID). No retry, no file cleanup.
usage: python -I -B warm_stop_v3.py {check|stop} {w0658|w0728} <probe_label>
       python -I -B warm_stop_v3.py selftest <test_label> <probe_label>   (dummy process groups of ours)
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

BASE = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/selftests"
UID = 1000090
WARMERS = {"w0658": (4096789, 30712058, BASE + "/d0warm_w0658"),
           "w0728": (4114459, 30900220, BASE + "/v0warm_w0728")}
PROBES = HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES"
RECORDS = HERE / "SERVER_SANITY"
MAX_PROBE_AGE = 15 * 60
SSH_TIMEOUT = 90


class StopError(RuntimeError):
    pass


SCRIPT = r'''set -u
mode=@MODE@; d=@DIR@; exp_pid=@PID@; exp_start=@START@; exp_uid=@UID@; PS=@PS@
exp_cmd="timeout|259200|/bin/sh|$d/warm.sh|"
scan() { SCAN=$($PS -e -o pid=,pgid=,sid=,uid=,args= 2>/dev/null) || return 1
         echo "$SCAN" | awk -v me=$$ '$1==me{f=1} END{exit !f}'; }
members() { echo "$SCAN" | awk -v g="$1" '$2==g'; }
cd "$d" || { echo RESULT=NO_DIR; exit 3; }
p=$(cat warm.pid 2>/dev/null) || { echo RESULT=NO_PIDFILE; exit 3; }
[ "$p" = "$exp_pid" ] || { echo "RESULT=PIDFILE_DIFFERS $p"; exit 3; }
scan || { echo RESULT=SCAN_FAILED; exit 8; }
if [ ! -r "/proc/$p/stat" ]; then echo "GROUP:"; members "$p" | cut -c1-160; echo RESULT=ALREADY_GONE; exit 4; fi
stat=$(cat "/proc/$p/stat"); rest=${stat##*) }
pgrp=$(echo "$rest" | cut -d' ' -f3); sess=$(echo "$rest" | cut -d' ' -f4); start=$(echo "$rest" | cut -d' ' -f20)
uid=$(awk '/^Uid:/{print $2}' "/proc/$p/status")
cmd=$(tr '\000' '|' < "/proc/$p/cmdline")
echo "OBSERVED pid=$p pgrp=$pgrp sess=$sess start=$start uid=$uid cmd=$cmd"
if [ "$pgrp" != "$p" ] || [ "$sess" != "$p" ] || [ "$start" != "$exp_start" ] || [ "$uid" != "$exp_uid" ] || [ "$cmd" != "$exp_cmd" ]; then
  echo RESULT=IDENTITY_DIFFERS; exit 5
fi
echo "GROUP_BEFORE:"; members "$p" | cut -c1-160
if [ "$mode" = check ]; then echo RESULT=IDENTITY_VERIFIED; exit 0; fi
/bin/kill -s TERM -- "-$p" || { echo RESULT=SIGNAL_FAILED; exit 6; }
i=0
while :; do
  scan || { echo RESULT=SCAN_FAILED_AFTER_TERM; exit 8; }
  [ -z "$(members "$p")" ] && break
  [ $i -ge 10 ] && break
  sleep 1; i=$((i+1))
done
if [ -n "$(members "$p")" ]; then
  echo "AFTER_TERM_REMAINING:"; members "$p" | cut -c1-160
  bad=$(members "$p" | awk -v g="$p" -v u="$exp_uid" '$3!=g || $4!=u')
  [ -n "$bad" ] && { echo "$bad"; echo RESULT=MEMBER_IDENTITY_DIFFERS; exit 9; }
  /bin/kill -s KILL $(members "$p" | awk '{print $1}') 2>/dev/null
  sleep 3
  scan || { echo RESULT=SCAN_FAILED_AFTER_KILL; exit 8; }
fi
if [ -n "$(members "$p")" ]; then echo "REMAINING:"; members "$p" | cut -c1-160; echo RESULT=STILL_PRESENT; exit 7; fi
echo "RESULT=STOPPED after_term_seconds=$i"
'''

RESCAN = r'''set -u
SCAN=$(ps -e -o pid=,pgid=,args= 2>/dev/null) || { echo RESCAN=FAILED; exit 8; }
echo "$SCAN" | awk -v me=$$ '$1==me{f=1} END{exit !f}' || { echo RESCAN=FAILED; exit 8; }
left=$(echo "$SCAN" | awk -v g=@PID@ '$2==g'; echo "$SCAN" | grep -F "@DIR@/warm.sh")
if [ -z "$left" ]; then echo RESCAN=EMPTY; else echo "$left" | cut -c1-160; echo RESCAN=NOT_EMPTY; exit 7; fi
'''

DUMMY_START = r'''set -eu
d=@DIR@
mkdir "$d"; cd "$d"
if [ @RESIST@ = 1 ]; then echo "trap '' TERM" > warm.sh; fi
echo 'while :; do sleep 2 & wait; done' >> warm.sh
setsid nohup nice -n 10 timeout 259200 /bin/sh "$d/warm.sh" > warm.out 2> warm.err < /dev/null & echo $! > warm.pid
sleep 2
p=$(cat warm.pid); rest=$(cat /proc/$p/stat); rest=${rest##*) }
echo "DUMMY pid=$p start=$(echo "$rest" | cut -d' ' -f20)"
'''


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def now():
    return datetime.now(timezone.utc)


def verify_probe(folder, *, must_show_pid=None, at=None, max_age=MAX_PROBE_AGE):
    """Fresh, authentic, CLEAR probe; raises StopError otherwise. Returns the receipt summary."""
    at = at or now()
    try:
        receipt = json.loads((folder / "PROBE.json").read_bytes())
        inspection = json.loads((folder / "INSPECTION.json").read_bytes())
        stdout = (folder / "stdout.txt").read_bytes()
    except (OSError, ValueError) as exc:
        raise StopError("probe receipt incomplete: %s" % exc)
    digest = sha(stdout)
    if not (receipt.get("outcome") == "COMPLETED" and receipt.get("exit_code") == 0 and receipt.get("read_only") is True
            and receipt.get("stdout_sha256") == digest == inspection.get("stdout_sha256")
            and inspection.get("verdict") == "CLEAR" and receipt.get("label") == folder.name):
        raise StopError("probe receipt not COMPLETED/read-only/CLEAR or for other bytes")
    finished = datetime.fromisoformat(receipt["finished_at_utc"])
    age = (at - finished).total_seconds()
    if not 0 <= age <= max_age:
        raise StopError("probe is not fresh: %.0f s old (limit %d s)" % (age, max_age))
    if must_show_pid is not None and not re.search(r"(?m)^\s*%d\s.*warm\.sh" % must_show_pid,
                                                   stdout.decode("utf-8", "replace")):
        raise StopError("probe does not show the warmer's PID running warm.sh")
    return {"label": folder.name, "finished_at_utc": receipt["finished_at_utc"], "age_seconds": age,
            "stdout_sha256": digest}


def claim(folder, attempt):
    """Exclusive record folder with ATTEMPT.json, created before any SSH."""
    try:
        folder.mkdir(parents=False, exist_ok=False)
    except FileExistsError:
        raise StopError("record already exists for this mode, target and probe; a new attempt needs a new probe")
    (folder / "ATTEMPT.json").write_text(json.dumps(attempt, indent=1, ensure_ascii=False), encoding="utf-8")


def render(template, **values):
    for key, value in values.items():
        text = str(value)
        if not re.fullmatch(r"[A-Za-z0-9_/.\-]+", text):
            raise StopError("unsafe value for " + key)
        template = template.replace("@%s@" % key, text)
    if "@" in template:
        raise StopError("unfilled placeholder")
    return template


def ssh(script, record, step):
    payload = script.encode("ascii")
    entry = {"step": step, "script_sha256": sha(payload), "started_at_utc": now().isoformat()}
    record["steps"].append(entry)
    try:
        done = subprocess.run(transport.ssh_argv("/bin/sh -s"), input=payload, capture_output=True, timeout=SSH_TIMEOUT)
        code, out, err = done.returncode, done.stdout.decode("utf-8", "replace"), done.stderr.decode("utf-8", "replace")
    except subprocess.TimeoutExpired as exc:
        code, out, err = None, (exc.stdout or b"").decode("utf-8", "replace"), "timeout"
    entry.update(exit_code=code, stdout=out[-6000:], stderr=err[-2000:], finished_at_utc=now().isoformat())
    tags = re.findall(r"^(RESULT|RESCAN)=(\S+)", out, re.M)
    entry["result"] = tags[-1][1] if tags else None
    return code, out, entry["result"]


def stop_or_check(mode, directory, pid, start, record, ps="ps"):
    code, _, result = ssh(render(SCRIPT, MODE=mode, DIR=directory, PID=pid, START=start, UID=UID, PS=ps), record, mode)
    if mode == "check":
        return code == 0 and result == "IDENTITY_VERIFIED", result
    if not (code == 0 and result == "STOPPED"):
        return False, result
    rcode, _, rescan = ssh(render(RESCAN, PID=pid, DIR=directory), record, "independent_rescan")
    return rcode == 0 and rescan == "EMPTY", "STOPPED_AND_RESCAN_EMPTY" if rescan == "EMPTY" else "RESCAN_" + str(rescan)


def write(folder, record):
    (folder / "METHOD_RECORD.json").write_text(json.dumps(record, indent=1, ensure_ascii=False), encoding="utf-8")


def main(argv):
    if len(argv) != 3 or argv[0] not in ("check", "stop", "selftest"):
        raise SystemExit(__doc__)
    mode, name, probe_label = argv
    if not re.fullmatch(r"[A-Za-z0-9_]{1,48}", probe_label):
        raise SystemExit("probe label differs")
    if mode in ("check", "stop"):
        if name not in WARMERS:
            raise SystemExit(__doc__)
        pid, start, directory = WARMERS[name]
        probe = verify_probe(PROBES / probe_label, must_show_pid=pid)
    else:
        if not re.fullmatch(r"[a-z0-9]{1,16}", name):
            raise SystemExit("test label differs")
        probe = verify_probe(PROBES / probe_label)
    folder = RECORDS / ("warmstop3_%s_%s_%s" % (mode, name, probe_label))
    record = {"tool": "warm_stop_v3", "mode": mode, "target": name, "probe": probe, "retry": False, "steps": [],
              "result": "UNCERTAIN"}
    claim(folder, {k: record[k] for k in ("tool", "mode", "target", "probe")} | {"claimed_at_utc": now().isoformat()})
    try:
        if mode in ("check", "stop"):
            ok, result = stop_or_check(mode, directory, pid, start, record)
        else:
            ok, result = selftest(name, record)
        record["result"], record["ok"] = result, ok
    finally:
        write(folder, record)
    print(json.dumps({"result": record["result"], "ok": record.get("ok"), "record": str(folder)}, ensure_ascii=False))
    for step in record["steps"]:
        print("---", step["step"], step.get("exit_code"), step.get("result"))
    return 0 if record.get("ok") else 2


def start_dummy(record, directory, resist):
    code, out, _ = ssh(render(DUMMY_START, DIR=directory, RESIST=1 if resist else 0), record, "start_dummy")
    found = re.search(r"DUMMY pid=(\d+) start=(\d+)", out)
    if code != 0 or not found:
        raise StopError("dummy did not start: " + out[-300:])
    return int(found.group(1)), int(found.group(2))


def selftest(label, record):
    outcomes = record.setdefault("outcomes", {})

    def expect(step, got, want):
        outcomes[step] = {"expected": want, "result": got, "ok": got == want}

    a = BASE + "/warmstop3test_%s_a" % label
    pid, start = start_dummy(record, a, resist=False)
    for step, kwargs, want in (("wrong_start", dict(PID=pid, START=start + 1), "IDENTITY_DIFFERS"),
                               ("wrong_pid", dict(PID=pid + 1, START=start), "PIDFILE_DIFFERS"),
                               ("scan_failure", dict(PID=pid, START=start, PS="/nonexistent/ps"), "SCAN_FAILED")):
        values = dict(MODE="stop", DIR=a, UID=UID, PS="ps")
        values.update(kwargs)
        _, _, got = ssh(render(SCRIPT, **values), record, step)
        expect(step, got, want)
    ok, result = stop_or_check("check", a, pid, start, record)
    expect("check_after_refusals_still_alive", result, "IDENTITY_VERIFIED")
    ok, result = stop_or_check("stop", a, pid, start, record)
    expect("stop_term", result, "STOPPED_AND_RESCAN_EMPTY")
    _, _, got = ssh(render(SCRIPT, MODE="stop", DIR=a, PID=pid, START=start, UID=UID, PS="ps"), record, "again")
    expect("again", got, "ALREADY_GONE")
    b = BASE + "/warmstop3test_%s_b" % label
    pid, start = start_dummy(record, b, resist=True)
    ok, result = stop_or_check("stop", b, pid, start, record)
    expect("stop_term_resistant_via_kill", result, "STOPPED_AND_RESCAN_EMPTY")
    killed = any("AFTER_TERM_REMAINING" in s.get("stdout", "") for s in record["steps"] if s["step"] == "stop")
    expect("kill_path_used", killed, True)
    passed = all(item["ok"] for item in outcomes.values())
    return passed, "SELFTEST_PASS" if passed else "SELFTEST_FAIL"


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except StopError as exc:
        print("REFUSED:", exc)
        raise SystemExit(3)
