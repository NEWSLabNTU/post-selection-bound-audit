#!/bin/bash
# CL436 supplement 10: the test sequence on stand-in data, one pass. It stops at the first step that fails and repairs
# nothing. Every output is a new file. Script digests are verified before and after every step.
set -u -C
R=/home/thsxw/cl436_womd_reader
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export S10_R=$R S10_D=$R/dev_32 S10_D29=$R/dev_29 S10_T=$R/t32 S10_HO=$R/harness_32 S10_H29=$R/harness_29 S10_TS=$R/tests_32
export S10_V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$S10_D:$S10_D/cl298:$S10_D/frozen:$S10_V12
mkdir "$S10_T" || exit 3
mkdir "$S10_T/out" || exit 3
cd "$S10_D" || exit 3
echo "host $(hostname) started $(date -Ins)"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader

halt() { echo "STOP $*"; echo "$*" > "$S10_T/STOP"; exit 1; }
scripts() { (cd "$S10_TS" && sha256sum -c --quiet TESTS.sha256); }
step() {
  local name=$1; shift
  scripts || halt "$name: script digests before"
  echo "$(date -Ins) start $name"
  "$@" > "$S10_T/out/$name.txt" 2>&1
  local rc=$?
  echo "$(date -Ins) end $name rc $rc"
  scripts || halt "$name: script digests after"
  [ "$rc" = 0 ] || halt "$name: rc $rc"
}
run() { nice -n 19 ionice -c2 -n7 "$PY" -B "$@"; }
judge() { PYTHONIOENCODING=utf-8 run "$S10_TS/t_check.py" "$@"; }
boundary() { PYTHONIOENCODING=utf-8 run "$S10_TS/t_boundary.py"; }
harness() {
  /usr/bin/time -v -o "$S10_T/harness.time" nice -n 19 ionice -c2 -n7 "$PY" -B -m standin.harness \
    --root "$S10_HO" --code "$S10_D" --standin-only < /dev/null
}

step 01_packages_before judge packages
step 02_core judge core
step 03_pretest judge pretest
step 04_boundary boundary
step 05_make_t4a run "$S10_TS/t_make.py" t4a
step 06_t4a judge t4a
step 07_make_t4b run "$S10_TS/t_make.py" t4b
step 08_t4b judge t4b
step 09_make_t3 run "$S10_TS/t_make.py" t3
step 10_t3 judge t3
step 11_t1 judge t1
step 12_make_inject run "$S10_TS/t_make.py" inject
step 13_inject judge inject
step 14_harness_run harness
step 15_harness judge harness
step 16_packages_after judge packages
echo "all steps ended rc 0 $(date -Ins)"
: > "$S10_T/DONE"
