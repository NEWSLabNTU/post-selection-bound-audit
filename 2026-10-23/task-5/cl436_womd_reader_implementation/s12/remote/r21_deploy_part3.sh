# CL436 supplement 12, CL604: deploy dev33 part 3's master and launcher to a new directory tests_s12b on 241. Writes only
# tests_s12b (new; refuses if it exists). Starts nothing. R_OVERRIDE exists only for the local stand-in rehearsal.
# Time values (CL604 section 4): none.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -u -C
R=${R_OVERRIDE:-/home/thsxw/cl436_womd_reader}
TB=$R/tests_s12b
df -B1 --output=avail,target "$R"
test -e "$TB" && { echo "STOP: exists $TB"; exit 3; }
mkdir "$TB" || exit 3
cat > "$TB/master33_part3.sh" <<'CL436_PART3_FILE_0_7Q2'
#!/bin/bash
# CL436 supplement 12, CL604: dev33 part 3 only, after master33.sh stopped at dev32_done (its 15-hour wait ran out).
# Same steps, tools and arguments as master33.sh lines 100-110; no waiting anywhere. It runs only if dev32 has written
# t11/DONE, has no t11/STOP and its master11.sh is gone; otherwise it exits 3 at once and writes nothing. It stops at the
# first step that fails and repairs nothing. Every output is a new file. Script digests (tests_s12 and tests_s12b) are
# verified before and after every step. Started only by launch33_part3.sh, under nice -n 19 ionice -c2 -n7.
#   usage: master33_part3.sh R PY     R = the task directory on 241, PY = the python of the unitraj_cu128 environment
# Differences from master33.sh: R and PY come from the arguments (lines 10-11 there); the mkdir of lines 20-21 and the
# dev32_done wait (lines 47-60, 99) are gone; O is t33s/out_part3, created here; halt writes t33s/STOP_PART3; the end
# writes t33s/DONE_PART3; scripts() also checks tests_s12b/TESTS_PART3.sha256; the dev32 checks below.
# Time values (CL604 section 4): none. No loop, no sleep, no timeout.
set -u -C
R=$1
PY=$2
TS=$R/tests_s12
TB=$R/tests_s12b
export S10_R=$R S10_D=$R/dev_33 S10_D29=$R/dev_29 S10_T=$R/t33 S10_HO=$R/harness_33 S10_H29=$R/harness_29 S10_TS=$TS
export S10_V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
export S11_R=$R S11_D=$R/dev_33 S11_T=$R/t33s S11_TS=$TS S11_H29=$R/harness_29 S11_T32=$R/t32
export S12_D32=$R/dev_32 S12_T32=$R/t32 S12_H32=$R/harness_32 S12_T11=$R/t11
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$S10_D:$S10_D/cl298:$S10_D/frozen:$S10_V12
test -e "$S12_T11/DONE" || { echo "NOT STARTED: t11/DONE absent"; exit 3; }
test -e "$S12_T11/STOP" && { echo "NOT STARTED: t11/STOP present"; exit 3; }
if ps -u "$(id -un)" -o args | grep -F "tests_s11/master11.sh" | grep -v grep > /dev/null; then
  echo "NOT STARTED: master11.sh still running"; exit 3
fi
O=$S11_T/out_part3
mkdir "$O" || exit 3
cd "$S10_D" || exit 3
echo "host $(hostname) started $(date -Ins)"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader

halt() { echo "STOP $*"; echo "$*" > "$S11_T/STOP_PART3"; exit 1; }
scripts() { (cd "$TS" && sha256sum -c --quiet TESTS.sha256) && (cd "$TB" && sha256sum -c --quiet TESTS_PART3.sha256); }
step() {
  local out=$1 name=$2; shift 2
  scripts || halt "$name: script digests before"
  echo "$(date -Ins) start $name"
  "$@" > "$out/$name.txt" 2> "$out/$name.err"
  local rc=$?
  echo "$(date -Ins) end $name rc $rc"
  scripts || halt "$name: script digests after"
  [ "$rc" = 0 ] || halt "$name: rc $rc"
}
tool() { PYTHONIOENCODING=utf-8 nice -n 19 ionice -c2 -n7 "$PY" -B "$TS/$1" "${@:2}"; }
dev32_scripts() { (cd "$R/tests_s11" && sha256sum -c TESTS.sha256); }

echo "== part 3, after the dev32 run (restart of master33.sh part 3 without its wait)"
step "$O" dev32_scripts dev32_scripts
step "$O" dev32_sizes tool m_sizes.py "$S12_T11/runs/formal/run" "$S11_T/SIZES_dev32_formal.json"
step "$O" capacity tool t33_check11.py capacity
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
step "$O" config_formal tool m_config33.py formal
step "$O" formal_run tool m_run.py formal
step "$O" formal_check tool t33_check11.py t2 formal
step "$O" formal_sizes tool m_sizes.py "$S11_T/runs/formal/run" "$S11_T/SIZES_dev33_formal.json"
step "$O" budget tool t33_check11.py budget
step "$O" packages_final tool t33_check.py packages
step "$O" packages_after tool t33_check11.py packages
echo "all steps ended rc 0 $(date -Ins)"
: > "$S11_T/DONE_PART3"
CL436_PART3_FILE_0_7Q2
cat > "$TB/launch33_part3.sh" <<'CL436_PART3_FILE_1_7Q2'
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
CL436_PART3_FILE_1_7Q2
cat > "$TB/TESTS_PART3.sha256" <<'CL436_PART3_FILE_2_7Q2'
97b1bd33ed2be6ba04131a40bfacf259657dec41119833c5b14957f7ff93dba5  master33_part3.sh
17b46a2a0c39353e6afd40fe201dac7ce25b322b2aee8854fadd179b0c15d380  launch33_part3.sh
CL436_PART3_FILE_2_7Q2
(cd "$TB" && sha256sum -c TESTS_PART3.sha256) || { echo "STOP: digests in tests_s12b"; exit 4; }
echo "TESTS_PART3.sha256 $(sha256sum "$TB/TESTS_PART3.sha256" | cut -c1-64)"
echo "deployed $(date -Ins)"
