#!/usr/bin/env bash
# CL1008 side B, rehearsal D01: start a stand-in waiter in the arm command's form (setsid nohup, stdin /dev/null,
# output to its own file) and end this SSH call at once; a later read-only call reads its events.  Differences from
# arm_s08_waiter_142.sh: stand-in manifest, stand-in GPU file and side-A directory, shortened intervals (recorded in
# the waiter's start event), run directory under rehearsal/.
set -eu
B=/tmp3/thsxw_wf/womd_v1/launch/cl1008_s08_waiter
D="$B/rehearsal/D01"
date -Is
M=$(/usr/bin/python3 -I -S -B "$B/prep_d01.py" "$D")
setsid nohup /usr/bin/python3 -I -S -B "$B/s08_waiter.py" --run-dir "$D/run" --manifest "$M" --mtr-launch-dir "$D/mtr/launch_a1" --gpu-file "$D/gpu1.txt" --p1-poll 2 --gpu-poll 1 --mtr-window 6 --status-delay 5 > "$D/run.nohup" 2>&1 < /dev/null &
echo "D01_WAITER_PID $!"
sleep 2
cat "$D/run/events.jsonl"
ps -o pid,ppid,sid,stat,etimes,args -p "$(head -1 "$D/run/events.jsonl" | sed 's/.*"pid": \([0-9]*\).*/\1/')"
date -Is
