#!/bin/bash
# CL436 supplement 11: one pass on dev32. It stops at the first step that fails and repairs nothing. Every output is a
# new file. CPU only, lowest best-effort I/O priority. Script digests are verified before and after every step.
set -u -C
R=/home/thsxw/cl436_womd_reader
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export S11_R=$R S11_D=$R/dev_32 S11_T=$R/t11 S11_TS=$R/tests_s11 S11_H29=$R/harness_29 S11_T32=$R/t32
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$S11_D:$S11_D/cl298:$S11_D/frozen:$V12
mkdir "$S11_T" || exit 3
mkdir "$S11_T/out" "$S11_T/t1" || exit 3
cd "$S11_D" || exit 3
echo "host $(hostname) started $(date -Ins)"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader

halt() { echo "STOP $*"; echo "$*" > "$S11_T/STOP"; exit 1; }
scripts() { (cd "$S11_TS" && sha256sum -c --quiet TESTS.sha256); }
step() {
  local name=$1; shift
  scripts || halt "$name: script digests before"
  echo "$(date -Ins) start $name"
  "$@" > "$S11_T/out/$name.txt" 2> "$S11_T/out/$name.err"
  local rc=$?
  echo "$(date -Ins) end $name rc $rc"
  scripts || halt "$name: script digests after"
  [ "$rc" = 0 ] || halt "$name: rc $rc"
}
tool() { PYTHONIOENCODING=utf-8 nice -n 19 ionice -c2 -n7 "$PY" -B "$S11_TS/$1" "${@:2}"; }
rehearse() {
  /usr/bin/time -v -o "$S11_T/t1/rehearsal.time" nice -n 19 ionice -c2 -n7 "$PY" -B -m standin.rehearse_real \
    "$S11_T/t1/rehearsal_real" "$S11_D" 30 < /dev/null
}

step packages_before tool t_check11.py packages
step pretest tool t_check11.py pretest
step t1_run rehearse
step t1_check tool t_check11.py t1
step layout tool m_layout.py
step release_overhead tool m_release.py
step smoke_cohort tool m_cohort.py smoke 120
step smoke_run tool m_run.py smoke
step smoke_check tool t_check11.py t2 smoke
step t3 tool t_check11.py t3
step capacity tool t_check11.py capacity
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
step formal_cohort tool m_cohort.py formal
step capacity_before_run tool t_check11.py capacity
step formal_run tool m_run.py formal
step formal_check tool t_check11.py t2 formal
step budget tool t_check11.py budget
step packages_after tool t_check11.py packages
echo "all steps ended rc 0 $(date -Ins)"
: > "$S11_T/DONE"
