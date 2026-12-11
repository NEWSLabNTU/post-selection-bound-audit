#!/bin/bash
# CL968 round 21 on 241 (read-only): wait up to 480 s for the supplement 07 job to write run/job_end.txt (checking every
# 15 s), then print the outputs of the build, P1/P2, the comparison (with the P3 control), X1/X2 and post.out.
# Prints the build receipt minus nothing (it holds counts, digests and module paths), the tail of build.err (time -v),
# the first lines of the writer's native.log and sizes under /home/thsxw/cl968_h5rehearsal. No writes.
# Output passes fm after an on-server self-test.
set -u
export LC_ALL=C
T=/home/thsxw/cl968_h5rehearsal; J=$T/run
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'; echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
  echo "== free -g"; free -g 2>&1; echo "== load"; cat /proc/loadavg; } | fm
for i in $(seq 1 32); do [ -e "$J/job_end.txt" ] && break; sleep 15; done
{ echo "== waited until $(date '+%F %T %z'); job_end present: $([ -e "$J/job_end.txt" ] && echo yes || echo no)"
  echo "-- job process"; ps -o pid,etime,ni,args -p "$(cat "$J/job.pid")" 2>&1 | cut -c1-160
  for f in job_start.txt pull_start.txt pull_end.txt build_start.txt build_end.txt cmp_start.txt cmp_end.txt job_end.txt job_stopped_at.txt; do
    [ -e "$J/$f" ] && echo "$f: $(tr '\n' ' ' < "$J/$f")"; done
  echo "-- build.out (driver receipt)"; cat "$J/build.out"
  echo "-- build.err (time -v, selected)"; grep -E "Elapsed|Maximum resident|Exit status|User time|System time|Percent of CPU" "$J/build.err"
  echo "-- build.err lines not from time -v: $(grep -vcE '^\s|Command being timed' "$J/build.err")"
  echo "-- h5 dir"; ls -l --time-style=+%T "$T/h5"
  echo "-- writer_identity.json"; cat "$T/h5/writer_identity.json"; echo
  echo "-- native.log first 15 lines"; head -15 "$T/h5/native.log"
  echo "-- p2.out"; cat "$J/p2.out"
  echo "-- p1.out"; grep -v DeprecationWarning "$J/p1.out" | grep -v '^  m = pickle'
  echo "-- cmp.out"; cat "$J/cmp.out"; cat "$J/cmp.rc" 2>&1
  echo "-- x1.out"; cat "$J/x1.out" 2>&1
  echo "-- post.out"; cat "$J/post.out" 2>&1
  echo "-- job.nohup"; cat "$J/job.nohup"
} 2>&1 | fm
echo "== end $(date '+%F %T %z')"
