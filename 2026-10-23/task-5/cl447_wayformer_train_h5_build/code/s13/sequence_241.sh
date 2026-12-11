#!/bin/bash
# CL447 supplement 13 step 2: checks, one WRITE of train batch 0001 on 241, then the frozen comparison once.
# Any failing check stops the sequence with its raw output kept; nothing is retried.
# states: PRECHECK_FAILED_STOP WRITE_FAILED_STOP COMPARE_SHA_STOP IDENTICAL DIFFERENT COMPARE_ERROR_STOP
set -u
T=/mnt/evo/thsxw/cl447_s13
M=$T/mnt_disk1
O=$T/runs/eq0001
REL=thsxw/unitraj_av2_v1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
PLAN=/mnt/disk1/thsxw/cl447_wayformer_h5/runtime/train-s02-batch-0001/attempt-2/plan_write.json
PRODUCT=$M/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2
REF=$T/reference/train-s02-batch-0001-wayformer-full-a2
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
stop() { echo "$1" > $O/state; date -Iseconds > $O/stopped; exit 1; }

date -Iseconds > $O/precheck_start
{
  echo "== tools";       ( cd $T/tools && sha256sum -c FROZEN ) || echo "FAIL tools"
  echo "== code3+plan";  ( cd $M && sha256sum -c $T/inputs/code4.sha256 ) || echo "FAIL code"
  echo "== inputs";      ( cd $M && sha256sum -c --quiet $T/inputs/inputs_0001.sha256 ) || echo "FAIL inputs"
  echo "n=$(wc -l < $T/inputs/inputs_0001.sha256)"
  echo "== sources";     ( cd /home/thsxw/cl133/src && sha256sum -c --quiet $T/inputs/cl133_src.sha256 ) || echo "FAIL sources"
  echo "n=$(wc -l < $T/inputs/cl133_src.sha256)"
  echo "== reference";   ( cd $REF && sha256sum -c $T/inputs/reference.sha256 ) || echo "FAIL reference"
  echo "== compare";     ( cd $T/tools && grep compare_products_v1.py $T/inputs/compare_frozen.sha256 | sha256sum -c ) || echo "FAIL compare"
} > $O/precheck.txt 2>&1
if grep -q "FAIL" $O/precheck.txt; then stop PRECHECK_FAILED_STOP; fi
[ -z "$(ls -A $PRODUCT)" ] || stop PRECHECK_FAILED_STOP
date -Iseconds > $O/precheck_end

bash $T/tools/run_role_241.sh $T $PLAN $O/write
[ "$(cat $O/write/rc)" = "0" ] || stop WRITE_FAILED_STOP

( cd $T/tools && grep compare_products_v1.py $T/inputs/compare_frozen.sha256 | sha256sum -c ) > $O/compare_sha_before || stop COMPARE_SHA_STOP
date -Iseconds > $O/compare_start
( cd / && nice -n 19 ionice -c2 -n7 $PY -B -I $T/tools/compare_products_v1.py $REF $PRODUCT $O/reference_BATCH_RECEIPT.json $O/compare_v1.json ) > $O/compare.stdout 2> $O/compare.stderr
c=$?
echo $c > $O/compare.rc
date -Iseconds > $O/compare_end
sha256sum $T/tools/compare_products_v1.py > $O/compare_sha_after
case $c in 0) echo IDENTICAL > $O/state;; 1) echo DIFFERENT > $O/state;; *) echo COMPARE_ERROR_STOP > $O/state;; esac
date -Iseconds > $O/finished
