#!/bin/bash
# CL436 supplement 12: one pass on dev33. It stops at the first step that fails and repairs nothing. Every output is a new
# file. CPU only, lowest best-effort I/O priority. Script digests are verified before and after every step.
#   part 1  the stand-in tests of supplement 10                                    t33, harness_33
#   part 2  T1, the small T2 pre-run, T3 with the added item                        t33s
#   part 3  only after the dev32 run of supplement 11 has written DONE: its byte counts (read only), then the one
#           formal-scale confirmation of S1 state and peak on dev33                 t33s
# dev_29, dev_32, t32, harness_29, harness_32, t11 and tests_s11 are only read.
set -u -C
R=/home/thsxw/cl436_womd_reader
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
TS=$R/tests_s12
export S10_R=$R S10_D=$R/dev_33 S10_D29=$R/dev_29 S10_T=$R/t33 S10_HO=$R/harness_33 S10_H29=$R/harness_29 S10_TS=$TS
export S10_V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
export S11_R=$R S11_D=$R/dev_33 S11_T=$R/t33s S11_TS=$TS S11_H29=$R/harness_29 S11_T32=$R/t32
export S12_D32=$R/dev_32 S12_T32=$R/t32 S12_H32=$R/harness_32 S12_T11=$R/t11
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$S10_D:$S10_D/cl298:$S10_D/frozen:$S10_V12
mkdir "$S10_T" "$S11_T" || exit 3
mkdir "$S10_T/out" "$S11_T/out" "$S11_T/t1" || exit 3
cd "$S10_D" || exit 3
echo "host $(hostname) started $(date -Ins)"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader

halt() { echo "STOP $*"; echo "$*" > "$S11_T/STOP"; exit 1; }
scripts() { (cd "$TS" && sha256sum -c --quiet TESTS.sha256); }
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
harness() {
  /usr/bin/time -v -o "$S10_T/harness.time" nice -n 19 ionice -c2 -n7 "$PY" -B -m standin.harness \
    --root "$S10_HO" --code "$S10_D" --standin-only < /dev/null
}
rehearse() {
  /usr/bin/time -v -o "$S11_T/t1/rehearsal.time" nice -n 19 ionice -c2 -n7 "$PY" -B -m standin.rehearse_real \
    "$S11_T/t1/rehearsal_real" "$S11_D" 30 < /dev/null
}
dev32_done() {
  local i
  for i in $(seq 1 5400); do
    test -e "$S12_T11/DONE" && { echo "DONE present $(date -Ins)"; return 0; }
    test -e "$S12_T11/STOP" && { echo "STOP present $(date -Ins)"; return 1; }
    if ! ps -u "$(id -un)" -o args | grep -F "tests_s11/master11.sh" | grep -v grep > /dev/null; then
      sleep 5
      test -e "$S12_T11/DONE" && { echo "DONE present $(date -Ins)"; return 0; }
      echo "neither DONE nor a running master"; return 1
    fi
    sleep 10
  done
  echo "waited 15 hours"; return 1
}
dev32_scripts() { (cd "$R/tests_s11" && sha256sum -c TESTS.sha256); }

O=$S10_T/out
echo "== part 1, supplement 10's stand-in tests"
step "$O" 01_packages_before tool t33_check.py packages
step "$O" 02_core tool t33_check.py core
step "$O" 03_pretest tool t33_check.py pretest
step "$O" 04_boundary tool t33_boundary.py
step "$O" 05_make_t4a tool t33_make.py t4a
step "$O" 06_t4a tool t33_check.py t4a
step "$O" 07_make_t4b tool t33_make.py t4b
step "$O" 08_t4b tool t33_check.py t4b
step "$O" 09_make_t3 tool t33_make.py t3
step "$O" 10_t3 tool t33_check.py t3
step "$O" 11_t1 tool t33_check.py t1
step "$O" 12_make_inject tool t33_make.py inject
step "$O" 13_inject tool t33_check.py inject
step "$O" 14_harness_run harness
step "$O" 15_harness tool t33_check.py harness
step "$O" 16_packages_after tool t33_check.py packages
: > "$S10_T/DONE"

O=$S11_T/out
echo "== part 2, T1, small T2 pre-run, T3"
step "$O" packages_before tool t33_check11.py packages
step "$O" pretest tool t33_check11.py pretest
step "$O" t1_run rehearse
step "$O" t1_check tool t33_check11.py t1
step "$O" config_smoke tool m_config33.py smoke
step "$O" release_overhead tool m_release.py
step "$O" smoke_run tool m_run.py smoke
step "$O" smoke_check tool t33_check11.py t2 smoke
step "$O" smoke_sizes tool m_sizes.py "$S11_T/runs/smoke/run" "$S11_T/SIZES_dev33_smoke.json"
step "$O" t3 tool t33_t3.py
step "$O" packages_middle tool t33_check11.py packages
: > "$S11_T/PART2_DONE"

echo "== part 3, after the dev32 run"
step "$O" dev32_done dev32_done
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
: > "$S11_T/DONE"
