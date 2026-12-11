#!/usr/bin/env bash
# CL1008 side B: morning read-back of the seed-08 waiter (read-only).  Prints the waiter's events, its stop or
# abandon record, whether its process is still there (/proc), GPU1's compute processes, the tail of each step
# output, and then the 08 formal status script's output.
set -u
B=/tmp3/thsxw_wf/womd_v1/launch/cl1008_s08_waiter
R="$B/run_r1"
date -Is
ls -la "$R"
cut -c1-700 "$R/events.jsonl"
for f in STOP.json ABANDONED.json; do test -e "$R/$f" && { echo "== $f"; cat "$R/$f"; }; done
pid=$(head -1 "$R/events.jsonl" | sed 's/.*"pid": \([0-9]*\).*/\1/')
if test -r "/proc/$pid/stat"; then echo "WAITER_LIVE $pid $(cut -d' ' -f3 /proc/$pid/stat)"; tr '\0' ' ' < "/proc/$pid/cmdline"; echo; else echo "WAITER_ABSENT $pid"; fi
nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader,nounits
for f in "$R"/W1_p1_verified.out "$R"/W1_p1_last.out "$R"/W3_readcheck.out "$R"/W4_launch.out "$R"/W6_status.out; do
  test -e "$f" && { echo "== $f"; tail -n 12 "$f" | cut -c1-400; }
done
echo "== 08 formal status now"
bash "$B/scripts/read_s08_formal_status_142.sh"
date -Is
