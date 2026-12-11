#!/usr/bin/env bash
# CL1008 side B, r2: ARM the real seed-08 waiter (s08_waiter_r2.py) on 142; supersedes arm_s08_waiter_142.sh (19b6629f...).  Run only after the owner's forwarded release.  Starts one
# detached waiter (setsid nohup; stdin from /dev/null, output to its own file) and reads back its first events.
set -eu
B=/tmp3/thsxw_wf/womd_v1/launch/cl1008_s08_waiter
date -Is
cd "$B"
sha256sum -c ARMED_FILES_r2.sha256
test ! -e "$B/run_r1"
test ! -e "$B/run_r1.nohup"
setsid nohup /usr/bin/python3 -I -S -B "$B/s08_waiter_r2.py" --run-dir "$B/run_r1" --manifest "$B/manifest_real.json" > "$B/run_r1.nohup" 2>&1 < /dev/null &
echo "WAITER_PID $!"
sleep 5
cat "$B/run_r1/events.jsonl"
ps -o pid,ppid,sid,stat,etimes,args -p "$(head -1 "$B/run_r1/events.jsonl" | sed 's/.*"pid": \([0-9]*\).*/\1/')"
cat "$B/run_r1.nohup"
date -Is
