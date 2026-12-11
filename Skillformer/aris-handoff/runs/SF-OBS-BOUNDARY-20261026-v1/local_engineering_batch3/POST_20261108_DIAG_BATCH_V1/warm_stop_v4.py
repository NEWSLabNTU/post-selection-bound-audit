# -*- coding: utf-8 -*-
"""Stop one of our page-cache warmers by verified identity, evidence first (v4; supersedes warm_stop_v3).

v4 (Codex review round 3, items 5 and 6):
- One probe, one action. Before the first SSH the probe is claimed exclusively in SERVER_SANITY/probe_claims/<probe>
  (CLAIM.json names mode and target); any second use of the same probe, for any target or mode, is refused.
- The probe is checked as the reviewed probe record: PROBE.json label = folder = INSPECTION.probe_label; outcome
  COMPLETED, exit 0, read-only; finished within 15 min; argv ends with the reviewed probe command
  (readonly_server_probe_v2.REMOTE); stdout SHA equal in PROBE.json, INSPECTION.json and the bytes; verdict CLEAR;
  for check/stop, a stdout line with the warmer's PID and its exact `<dir>/warm.sh` path.
- Signals bound to identity. Before TERM every group member must have session = the leader PID, our uid and a /proc
  starttime not earlier than the leader's; their PIDs and starttimes form the snapshot. After the 10 s grace a
  remaining member is KILLed only if it is in the snapshot and its /proc starttime still equals the snapshot value
  (re-read immediately before its own signal). A process spawned after the snapshot (e.g. a new `sleep` of warm.sh)
  is KILLed only if its parent is a snapshot member whose starttime still matches, and it has session = the leader
  PID, our uid and a starttime not earlier than the leader's. Anything else is never signalled:
  RESULT=STILL_PRESENT_UNVERIFIED (stop and report). The same uid is shared with the other
  mainline, so uid alone is never taken as identity.
- No silent empties. The process scan must contain the scanning shell itself; the member filter's exit status is
  checked (FILTER_FAILED); "stopped" also requires every snapshot member to be gone (no /proc entry, or a different
  starttime).
- Labels follow the transport. ok and the label STOPPED_AND_RESCAN_EMPTY only when the stop SSH exited 0 with
  RESULT=STOPPED and the independent re-scan SSH exited 0 with RESCAN=EMPTY; otherwise a failure label naming the
  step, its exit code and its tag. A timeout leaves the record with result UNCERTAIN.
Unchanged: pinned PID, starttime, process group = session = PID, uid, exact cmdline `timeout 259200 /bin/sh
<dir>/warm.sh`; TERM to the whole group with procps /bin/kill; the record folder is created before the SSH.
Test hooks (selftest only; real runs use the defaults): PS (scanner path), MAWK (member-filter awk), SKEW (added to
snapshot starttimes when re-checked after TERM, to exercise the unverified path).
usage: python -I -B warm_stop_v4.py {check|stop} {w0658|w0728} <probe_label>
       python -I -B warm_stop_v4.py selftest <test_label> <probe_label>   (dummy process groups of ours)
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

BASE = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/selftests"
UID = 1000090
WARMERS = {"w0658": (4096789, 30712058, BASE + "/d0warm_w0658"),
           "w0728": (4114459, 30900220, BASE + "/v0warm_w0728")}
PROBES = PROBE_DIR / "SERVER_PROBES"
RECORDS = HERE / "SERVER_SANITY"
CLAIMS = RECORDS / "probe_claims"
MAX_PROBE_AGE = 15 * 60
SSH_TIMEOUT = 90


class StopError(RuntimeError):
    pass


SCRIPT = r'''set -u
mode=@MODE@; d=@DIR@; exp_pid=@PID@; exp_start=@START@; exp_uid=@UID@; PS=@PS@; MAWK=@MAWK@; SKEW=@SKEW@
exp_cmd="timeout|259200|/bin/sh|$d/warm.sh|"
scan() { SCAN=$($PS -e -o pid=,pgid=,sid=,uid=,args= 2>/dev/null) || return 1
         echo "$SCAN" | awk -v me=$$ '$1==me{f=1} END{exit !f}'; }
members() { MEM=$(echo "$SCAN" | $MAWK -v g="$1" '$2==g') || return 1; }
startof() { s=$(cat "/proc/$1/stat" 2>/dev/null) || { echo none; return; }; r=${s##*) }; echo "$r" | cut -d' ' -f20; }
cd "$d" || { echo RESULT=NO_DIR; exit 3; }
p=$(cat warm.pid 2>/dev/null) || { echo RESULT=NO_PIDFILE; exit 3; }
[ "$p" = "$exp_pid" ] || { echo "RESULT=PIDFILE_DIFFERS $p"; exit 3; }
scan || { echo RESULT=SCAN_FAILED; exit 8; }
members "$p" || { echo RESULT=FILTER_FAILED; exit 8; }
if [ ! -r "/proc/$p/stat" ]; then echo "GROUP:"; echo "$MEM" | cut -c1-160; echo RESULT=ALREADY_GONE; exit 4; fi
stat=$(cat "/proc/$p/stat"); rest=${stat##*) }
pgrp=$(echo "$rest" | cut -d' ' -f3); sess=$(echo "$rest" | cut -d' ' -f4); start=$(echo "$rest" | cut -d' ' -f20)
uid=$(awk '/^Uid:/{print $2}' "/proc/$p/status")
cmd=$(tr '\000' '|' < "/proc/$p/cmdline")
echo "OBSERVED pid=$p pgrp=$pgrp sess=$sess start=$start uid=$uid cmd=$cmd"
if [ "$pgrp" != "$p" ] || [ "$sess" != "$p" ] || [ "$start" != "$exp_start" ] || [ "$uid" != "$exp_uid" ] || [ "$cmd" != "$exp_cmd" ]; then
  echo RESULT=IDENTITY_DIFFERS; exit 5
fi
SNAP=""
for m in $(echo "$MEM" | awk '{print $1}'); do
  line=$(echo "$MEM" | awk -v x="$m" '$1==x')
  ms=$(startof "$m")
  if [ "$ms" = none ]; then continue; fi
  set -- $line
  if [ "$3" != "$p" ] || [ "$4" != "$exp_uid" ] || [ "$ms" -lt "$exp_start" ]; then
    echo "$line"; echo RESULT=MEMBER_IDENTITY_DIFFERS; exit 9
  fi
  SNAP="$SNAP $m:$ms"
done
echo "SNAPSHOT:$SNAP"
echo "GROUP_BEFORE:"; echo "$MEM" | cut -c1-160
if [ "$mode" = check ]; then echo RESULT=IDENTITY_VERIFIED; exit 0; fi
/bin/kill -s TERM -- "-$p" || { echo RESULT=SIGNAL_FAILED; exit 6; }
i=0
while :; do
  scan || { echo RESULT=SCAN_FAILED_AFTER_TERM; exit 8; }
  members "$p" || { echo RESULT=FILTER_FAILED_AFTER_TERM; exit 8; }
  [ -z "$MEM" ] && break
  [ $i -ge 10 ] && break
  sleep 1; i=$((i+1))
done
if [ -n "$MEM" ]; then
  echo "AFTER_TERM_REMAINING:"; echo "$MEM" | cut -c1-160
  VER=""
  for m in $(echo "$MEM" | awk '{print $1}'); do
    want=$(echo "$SNAP" | tr ' ' '\n' | awk -F: -v x="$m" '$1==x{print $2}')
    now=$(startof "$m")
    [ "$now" = none ] && continue
    if [ -n "$want" ]; then
      [ "$now" = "$((want + SKEW))" ] || { echo "STARTTIME_CHANGED $m"; echo RESULT=STILL_PRESENT_UNVERIFIED; exit 7; }
    else
      # spawned after the snapshot: only a child of a still-verified snapshot member, same session, our uid
      st=$(cat "/proc/$m/stat" 2>/dev/null) || continue
      r=${st##*) }; pp=$(echo "$r" | cut -d' ' -f2); ss=$(echo "$r" | cut -d' ' -f4)
      pw=$(echo "$SNAP" | tr ' ' '\n' | awk -F: -v x="$pp" '$1==x{print $2}')
      mu=$(awk '/^Uid:/{print $2}' "/proc/$m/status" 2>/dev/null)
      if [ -z "$pw" ] || [ "$(startof "$pp")" != "$((pw + SKEW))" ] || [ "$ss" != "$p" ] || [ "$mu" != "$exp_uid" ] || [ "$now" -lt "$exp_start" ]; then
        echo "NOT_VERIFIABLE $m"; echo RESULT=STILL_PRESENT_UNVERIFIED; exit 7
      fi
    fi
    VER="$VER $m:$now"
  done
  echo "VERIFIED_FOR_KILL:$VER"
  for e in $VER; do
    m=${e%%:*}; ms=${e##*:}
    [ "$(startof "$m")" = "$ms" ] && /bin/kill -s KILL "$m" 2>/dev/null
  done
  sleep 3
  scan || { echo RESULT=SCAN_FAILED_AFTER_KILL; exit 8; }
  members "$p" || { echo RESULT=FILTER_FAILED_AFTER_KILL; exit 8; }
fi
if [ -n "$MEM" ]; then echo "REMAINING:"; echo "$MEM" | cut -c1-160; echo RESULT=STILL_PRESENT; exit 7; fi
for e in $SNAP; do
  m=${e%%:*}; ms=${e##*:}
  [ "$(startof "$m")" = "$ms" ] && { echo "SNAPSHOT_MEMBER_ALIVE $m"; echo RESULT=STILL_PRESENT; exit 7; }
done
echo "RESULT=STOPPED after_term_seconds=$i"
'''

RESCAN = r'''set -u
SCAN=$(ps -e -o pid=,pgid=,args= 2>/dev/null) || { echo RESCAN=FAILED; exit 8; }
echo "$SCAN" | awk -v me=$$ '$1==me{f=1} END{exit !f}' || { echo RESCAN=FAILED; exit 8; }
a=$(echo "$SCAN" | awk -v g=@PID@ '$2==g') || { echo RESCAN=FAILED; exit 8; }
b=$(echo "$SCAN" | awk -v path="@DIR@/warm.sh" 'index($0, path)') || { echo RESCAN=FAILED; exit 8; }
if [ -z "$a$b" ]; then echo RESCAN=EMPTY; else echo "$a"; echo "$b"; echo RESCAN=NOT_EMPTY; exit 7; fi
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
        pattern = r"(?m)^\s*%d\s.*%s/warm\.sh\s*$" % (pid, re.escape(directory))
        if not re.search(pattern, stdout.decode("utf-8", "replace")):
            raise StopError("probe does not show the warmer's PID running its exact warm.sh path")
    return {"label": folder.name, "finished_at_utc": receipt["finished_at_utc"], "age_seconds": age,
            "stdout_sha256": digest}


def claim_probe(label, use, claims=CLAIMS):
    """One probe, one action: exclusive claim before the first SSH."""
    claims.mkdir(parents=True, exist_ok=True)
    try:
        (claims / label).mkdir(exist_ok=False)
    except FileExistsError:
        raise StopError("probe %s was already used for an action; take a new probe" % label)
    (claims / label / "CLAIM.json").write_text(json.dumps(dict(use, claimed_at_utc=now().isoformat()), indent=1),
                                               encoding="utf-8")


def claim_record(folder, attempt):
    try:
        folder.mkdir(parents=False, exist_ok=False)
    except FileExistsError:
        raise StopError("record already exists: " + str(folder))
    (folder / "ATTEMPT.json").write_text(json.dumps(attempt, indent=1, ensure_ascii=False), encoding="utf-8")


def render(template, **values):
    for key, value in values.items():
        text = str(value)
        if not re.fullmatch(r"-?[A-Za-z0-9_/.\-]+", text):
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
    tags = re.findall(r"^(?:RESULT|RESCAN)=(\S+)", out, re.M)
    entry["result"] = tags[-1] if tags else None
    return code, out, entry["result"]


def script_for(mode, directory, pid, start, *, ps="ps", mawk="awk", skew=0):
    return render(SCRIPT, MODE=mode, DIR=directory, PID=pid, START=start, UID=UID, PS=ps, MAWK=mawk, SKEW=skew)


def stop_or_check(mode, directory, pid, start, record, run=None, **hooks):
    """(ok, label); ok only when every SSH exit status and tag agree."""
    run = run or ssh
    code, _, result = run(script_for(mode, directory, pid, start, **hooks), record, mode)
    if mode == "check":
        ok = code == 0 and result == "IDENTITY_VERIFIED"
        return ok, "IDENTITY_VERIFIED" if ok else "CHECK_FAILED(exit=%s,tag=%s)" % (code, result)
    if not (code == 0 and result == "STOPPED"):
        return False, "STOP_FAILED(exit=%s,tag=%s)" % (code, result)
    rcode, _, rescan = run(render(RESCAN, PID=pid, DIR=directory), record, "independent_rescan")
    if rcode == 0 and rescan == "EMPTY":
        return True, "STOPPED_AND_RESCAN_EMPTY"
    return False, "RESCAN_FAILED(exit=%s,tag=%s)" % (rcode, rescan)


def write(folder, record):
    (folder / "METHOD_RECORD.json").write_text(json.dumps(record, indent=1, ensure_ascii=False), encoding="utf-8")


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

    a = BASE + "/warmstop4test_%s_a" % label
    pid, start = start_dummy(record, a, resist=False)
    for step, script, want in (
            ("wrong_start", script_for("stop", a, pid, start + 1), "IDENTITY_DIFFERS"),
            ("wrong_pid", script_for("stop", a, pid + 1, start), "PIDFILE_DIFFERS"),
            ("scan_failure", script_for("stop", a, pid, start, ps="/nonexistent/ps"), "SCAN_FAILED"),
            ("filter_failure", script_for("stop", a, pid, start, mawk="/nonexistent/awk"), "FILTER_FAILED")):
        _, _, got = ssh(script, record, step)
        expect(step, got, want)
    expect("check_after_refusals_still_alive", stop_or_check("check", a, pid, start, record)[1], "IDENTITY_VERIFIED")
    expect("stop_term", stop_or_check("stop", a, pid, start, record)[1], "STOPPED_AND_RESCAN_EMPTY")
    _, _, got = ssh(script_for("stop", a, pid, start), record, "again")
    expect("again", got, "ALREADY_GONE")
    b = BASE + "/warmstop4test_%s_b" % label
    pid, start = start_dummy(record, b, resist=True)
    _, _, got = ssh(script_for("stop", b, pid, start, skew=1), record, "unverified_member_not_killed")
    expect("unverified_member_not_killed", got, "STILL_PRESENT_UNVERIFIED")
    expect("resistant_still_alive_after_unverified", stop_or_check("check", b, pid, start, record)[1],
           "IDENTITY_VERIFIED")
    expect("stop_resistant_via_verified_kill", stop_or_check("stop", b, pid, start, record)[1],
           "STOPPED_AND_RESCAN_EMPTY")
    kill_used = [s for s in record["steps"] if s["step"] == "stop" and "AFTER_TERM_REMAINING" in s.get("stdout", "")]
    expect("kill_path_used", bool(kill_used), True)
    passed = all(item["ok"] for item in outcomes.values())
    return passed, "SELFTEST_PASS" if passed else "SELFTEST_FAIL"


def main(argv):
    if len(argv) != 3 or argv[0] not in ("check", "stop", "selftest"):
        raise SystemExit(__doc__)
    mode, name, probe_label = argv
    if not re.fullmatch(r"[A-Za-z0-9_]{1,48}", probe_label):
        raise StopError("probe label differs")
    if mode in ("check", "stop"):
        if name not in WARMERS:
            raise SystemExit(__doc__)
        pid, start, directory = WARMERS[name]
        probe = verify_probe(PROBES / probe_label, warmer=(pid, directory))
    else:
        if not re.fullmatch(r"[a-z0-9]{1,16}", name):
            raise StopError("test label differs")
        probe = verify_probe(PROBES / probe_label)
    folder = RECORDS / ("warmstop4_%s_%s_%s" % (mode, name, probe_label))
    if folder.exists():
        raise StopError("record already exists: " + str(folder))
    claim_probe(probe_label, {"tool": "warm_stop_v4", "mode": mode, "target": name})
    record = {"tool": "warm_stop_v4", "mode": mode, "target": name, "probe": probe, "retry": False, "steps": [],
              "result": "UNCERTAIN"}
    claim_record(folder, {k: record[k] for k in ("tool", "mode", "target", "probe")} | {"claimed_at_utc": now().isoformat()})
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


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except StopError as exc:
        print("REFUSED:", exc)
        raise SystemExit(3)
