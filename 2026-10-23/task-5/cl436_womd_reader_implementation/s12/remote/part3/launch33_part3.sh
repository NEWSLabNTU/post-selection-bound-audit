#!/bin/bash
# CL436 supplement 12, CL604: start master33_part3.sh once, after checking everything it needs. Any check that fails
# prints NOT STARTED and exits 3; there is no retry and no wait (CL604 section 3). Starts nothing else.
#   usage: launch33_part3.sh R PY
# Time values (CL604 section 4): 'sleep 12' after the start only lets the first log lines appear for the record, as in
# r06_launch.sh; it is not a limit and nothing depends on it.
set -u -C
R=$1
PY=$2
refuse() { echo "NOT STARTED: $*"; exit 3; }
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins
echo "== dev32 finished"
test -e "$R/t11/DONE" || refuse "t11/DONE absent"
test -e "$R/t11/STOP" && refuse "t11/STOP present"
ps -u "$(id -un)" -o args | grep -F "tests_s11/master11.sh" | grep -v grep && refuse "master11.sh still running"
echo "t11/DONE present, t11/STOP absent, master11.sh not running"
echo "== dev33 state left by the stopped master33.sh"
test -e "$R/t33s/PART2_DONE" || refuse "t33s/PART2_DONE absent"
test "$(cat "$R/t33s/STOP" 2>/dev/null)" = "dev32_done: rc 1" || refuse "t33s/STOP is not the one of the 15-hour stop"
ps -u "$(id -un)" -o args | grep -E "tests_s12/master33.sh|tests_s12b/master33_part3.sh" | grep -v grep && refuse "a dev33 master is running"
for p in t33_part3.log t33s/out_part3 t33s/STOP_PART3 t33s/DONE_PART3 t33s/DONE t33s/cohorts/formal t33s/runs/formal \
         t33s/BUDGET.json t33s/SIZES_dev32_formal.json t33s/SIZES_dev33_formal.json; do
  test -e "$R/$p" && refuse "exists $p"
done
echo "PART2_DONE present, STOP is the 15-hour stop, no dev33 master running, no part-3 output present"
echo "== script digests"
(cd "$R/tests_s12" && sha256sum -c --quiet TESTS.sha256) || refuse "tests_s12 digests"
(cd "$R/tests_s12b" && sha256sum -c --quiet TESTS_PART3.sha256) || refuse "tests_s12b digests"
echo "TESTS.sha256 $(sha256sum "$R/tests_s12/TESTS.sha256" | cut -c1-64)"
echo "TESTS_PART3.sha256 $(sha256sum "$R/tests_s12b/TESTS_PART3.sha256" | cut -c1-64)"
echo "== space and memory (recorded; the capacity step judges them against its own constants)"
df -B1 --output=avail,target "$R" /mnt/evo 2>&1
grep MemAvailable /proc/meminfo
echo "== start"
nohup setsid nice -n 19 ionice -c2 -n7 bash "$R/tests_s12b/master33_part3.sh" "$R" "$PY" > "$R/t33_part3.log" 2>&1 < /dev/null &
sleep 12
echo "== log after 12 s"
cat "$R/t33_part3.log"
echo "== processes"
ps -u "$(id -un)" -o pid,stat,etimes,ni,args | grep -E "tests_s12b|tests_s11" | grep -v grep | cut -c1-220
echo "== end"
