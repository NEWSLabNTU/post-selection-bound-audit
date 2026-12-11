# -*- coding: utf-8 -*-
"""Stop one of our page-cache warmers by verified identity (v2; replaces the `stop` mode of d0/v0_cache_warm_v1).

Why v2 (Codex review 2026-11-09, item 7; reproduced read-only on the server): the v1 `stop` passed `grep -q
d0warm\\|agents.npy\\|timeout` through two shells, so grep received a basic regex with literal `|` and never matched;
the warmer would not have been stopped. v1 also killed only the timeout process, leaving warm.sh's children.

What v2 does, in one SSH (`/bin/sh -s`, script on stdin, so no nested quoting):
1. identity: warm.pid in the warmer's own directory must equal the pinned PID; /proc/<pid> must exist with the
   pinned starttime (clock ticks since boot, field 22 of /proc/<pid>/stat), process group = session = PID, our uid,
   and the exact cmdline `timeout 259200 /bin/sh <dir>/warm.sh`. Any difference: no signal, RESULT=IDENTITY_DIFFERS.
   If the leader is already gone: no signal, RESULT=ALREADY_GONE (with the group listing).
2. `check` mode stops here (read-only). `stop` mode sends SIGTERM to the whole process group (`kill -TERM -- -PID`):
   procps /bin/kill (dash's builtin kill rejects a negative group ID); timeout, warm.sh and its
   find/xargs/cat/sleep children all share that group (setsid at start). The group ID
   cannot be reused while any member exists, so signalling the non-empty group reaches only these processes.
3. waits up to 10 s for the group to empty; if members remain, SIGKILL to the same group once, then 3 s more.
   RESULT=STOPPED only when no process with that group ID remains; otherwise RESULT=STILL_PRESENT.
An independent read-only probe afterwards must confirm that no warmer process of ours remains.
A fresh probe with a CLEAR inspection is required before `stop`. No retry, no cleanup of files.
usage: python -I -B warm_stop_v2.py {check|stop} {w0658|w0728} <probe_label>
       python -I -B warm_stop_v2.py selftest <test_label> <probe_label>   (server test on a dummy group of ours)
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
# Pinned 2026-11-09 ~20:30 local from /proc (read-only): PID, starttime ticks, directory.
WARMERS = {"w0658": (4096789, 30712058, BASE + "/d0warm_w0658"),
           "w0728": (4114459, 30900220, BASE + "/v0warm_w0728")}
PROBES = HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES"

SCRIPT = r'''set -u
mode=@MODE@; d=@DIR@; exp_pid=@PID@; exp_start=@START@; exp_uid=@UID@
exp_cmd="timeout|259200|/bin/sh|$d/warm.sh|"
group() { ps -e -o pid=,pgid=,args= | awk -v g="$1" '$2==g' | cut -c1-160; }
cd "$d" || { echo RESULT=NO_DIR; exit 3; }
p=$(cat warm.pid 2>/dev/null) || { echo RESULT=NO_PIDFILE; exit 3; }
[ "$p" = "$exp_pid" ] || { echo "RESULT=PIDFILE_DIFFERS $p"; exit 3; }
if [ ! -r "/proc/$p/stat" ]; then echo "GROUP:"; group "$p"; echo RESULT=ALREADY_GONE; exit 4; fi
stat=$(cat "/proc/$p/stat"); rest=${stat##*) }
pgrp=$(echo "$rest" | cut -d' ' -f3); sess=$(echo "$rest" | cut -d' ' -f4); start=$(echo "$rest" | cut -d' ' -f20)
uid=$(awk '/^Uid:/{print $2}' "/proc/$p/status")
cmd=$(tr '\000' '|' < "/proc/$p/cmdline")
echo "OBSERVED pid=$p pgrp=$pgrp sess=$sess start=$start uid=$uid cmd=$cmd"
if [ "$pgrp" != "$p" ] || [ "$sess" != "$p" ] || [ "$start" != "$exp_start" ] || [ "$uid" != "$exp_uid" ] || [ "$cmd" != "$exp_cmd" ]; then
  echo RESULT=IDENTITY_DIFFERS; exit 5
fi
echo "GROUP_BEFORE:"; group "$p"
if [ "$mode" = check ]; then echo RESULT=IDENTITY_VERIFIED; exit 0; fi
/bin/kill -s TERM -- "-$p" || { echo RESULT=SIGNAL_FAILED; exit 6; }
i=0
while [ $i -lt 10 ] && [ -n "$(group "$p")" ]; do sleep 1; i=$((i+1)); done
if [ -n "$(group "$p")" ]; then
  echo "AFTER_TERM_REMAINING:"; group "$p"
  /bin/kill -s KILL -- "-$p" 2>/dev/null; sleep 3
fi
if [ -n "$(group "$p")" ]; then echo "REMAINING:"; group "$p"; echo RESULT=STILL_PRESENT; exit 7; fi
echo "RESULT=STOPPED after_term_seconds=$i"
'''

DUMMY_START = r'''set -eu
d=@DIR@
mkdir "$d"; cd "$d"
printf 'while :; do sleep 2 & wait; done\n' > warm.sh
setsid nohup nice -n 10 timeout 259200 /bin/sh "$d/warm.sh" > warm.out 2> warm.err < /dev/null & echo $! > warm.pid
sleep 2
p=$(cat warm.pid); rest=$(cat /proc/$p/stat); rest=${rest##*) }
echo "DUMMY pid=$p start=$(echo "$rest" | cut -d' ' -f20)"
'''


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def require_probe(label):
    folder = PROBES / label
    inspection = json.loads((folder / "INSPECTION.json").read_bytes())
    if inspection.get("verdict") != "CLEAR" or inspection.get("stdout_sha256") != sha((folder / "stdout.txt").read_bytes()):
        raise SystemExit("probe inspection missing, not CLEAR, or for other bytes")


def render(template, **values):
    for key, value in values.items():
        text = str(value)
        if not re.fullmatch(r"[A-Za-z0-9_/.\-]+", text):
            raise SystemExit("unsafe value for " + key)
        template = template.replace("@%s@" % key, text)
    if "@" in template.replace("@MODE@", ""):
        raise SystemExit("unfilled placeholder")
    return template


def ssh(script, record, step, timeout=90):
    payload = script.encode("ascii")
    done = subprocess.run(transport.ssh_argv("/bin/sh -s"), input=payload, capture_output=True, timeout=timeout)
    out = done.stdout.decode("utf-8", "replace")
    record["steps"].append({"step": step, "exit_code": done.returncode, "script_sha256": sha(payload),
                            "at_utc": datetime.now(timezone.utc).isoformat(), "stdout": out[-6000:],
                            "stderr": done.stderr.decode("utf-8", "replace")[-2000:]})
    result = re.findall(r"^RESULT=(\S+)", out, re.M)
    return done.returncode, out, (result[-1] if result else None)


def main(argv):
    if len(argv) != 3:
        raise SystemExit(__doc__)
    mode, name, probe = argv
    require_probe(probe)
    record = {"tool": "warm_stop_v2", "mode": mode, "target": name, "probe": probe, "retry": False, "steps": []}
    if mode in ("check", "stop"):
        if name not in WARMERS:
            raise SystemExit(__doc__)
        pid, start, directory = WARMERS[name]
        folder = HERE / "SERVER_SANITY" / ("warmstop_%s_%s" % (mode, name))
        script = render(SCRIPT, MODE=mode, DIR=directory, PID=pid, START=start, UID=UID)
        code, out, result = ssh(script, record, mode)
        ok = result == ("IDENTITY_VERIFIED" if mode == "check" else "STOPPED")
    elif mode == "selftest":
        if not re.fullmatch(r"[a-z0-9]{1,16}", name):
            raise SystemExit("test label differs")
        folder = HERE / "SERVER_SANITY" / ("warmstop_selftest_" + name)
        directory = BASE + "/warmstoptest_" + name
        code, out, _ = ssh(render(DUMMY_START, DIR=directory), record, "start_dummy")
        found = re.search(r"DUMMY pid=(\d+) start=(\d+)", out)
        if code != 0 or not found:
            raise SystemExit("dummy did not start: " + out[-500:])
        pid, start = int(found.group(1)), int(found.group(2))
        checks = {
            "wrong_start": (render(SCRIPT, MODE="stop", DIR=directory, PID=pid, START=start + 1, UID=UID), "IDENTITY_DIFFERS"),
            "wrong_pid": (render(SCRIPT, MODE="stop", DIR=directory, PID=pid + 1, START=start, UID=UID), "PIDFILE_DIFFERS"),
            "check": (render(SCRIPT, MODE="check", DIR=directory, PID=pid, START=start, UID=UID), "IDENTITY_VERIFIED"),
            "stop": (render(SCRIPT, MODE="stop", DIR=directory, PID=pid, START=start, UID=UID), "STOPPED"),
            "again": (render(SCRIPT, MODE="stop", DIR=directory, PID=pid, START=start, UID=UID), "ALREADY_GONE"),
        }
        outcomes = {}
        for step, (script, expected) in checks.items():
            _, _, result = ssh(script, record, step)
            outcomes[step] = {"expected": expected, "result": result, "ok": result == expected}
        record["outcomes"] = outcomes
        ok = all(item["ok"] for item in outcomes.values())
        result = "SELFTEST_PASS" if ok else "SELFTEST_FAIL"
    else:
        raise SystemExit(__doc__)
    record["result"] = result
    folder.mkdir(parents=True, exist_ok=False)
    (folder / "METHOD_RECORD.json").write_text(json.dumps(record, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"result": result, "ok": ok, "record": str(folder)}, ensure_ascii=False))
    for step in record["steps"]:
        print("---", step["step"], step["exit_code"]); print(step["stdout"][-1500:])
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
