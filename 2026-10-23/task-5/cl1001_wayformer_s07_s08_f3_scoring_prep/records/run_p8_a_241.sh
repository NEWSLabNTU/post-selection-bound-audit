#!/bin/bash
# CL1001 supplement 01: P7 port test on 241, P8 refused case, P8 seed-06 rehearsal; one process at a time, CPU only.
set -u
ROOT=/home/thsxw/cl1001_placebo_rehearsal_01
E=$ROOT/exec
cd $E
export PYTHONPATH=/home/thsxw/cl812_s07_rehearsal_01/candidate_01
export CUDA_VISIBLE_DEVICES=
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
LOG=$ROOT/RUN_P8_A.log
stop() { echo "RUN_STOP $1 $(date '+%F %T')" >> $LOG; exit 1; }
run() { name=$1; shift; echo "START $name $(date '+%F %T')" >> $LOG
  nice -n 15 ionice -c2 -n7 "$PY" -Bu "$@" > $ROOT/P8A_$name.out 2>&1; rc=$?
  echo "END $name rc=$rc $(date '+%F %T')" >> $LOG; return $rc; }
run port test_wf_placebo_port.py $E || stop "port rc"
grep -q '^RESULT port PASS$' $ROOT/P8A_port.out || stop "port result"
run refuse_real_h5 placebo_rehearsal.py P8_REFUSE_CONFIG_r1.json 6e4ac9d38a52860d21413b620ff7760cf2669efb876467d6fafaf677080c2ea1
[ $? -ne 0 ] || stop "refused case ran"
grep -q 'STOP REFUSED: the development H5 root is not a rehearsal target' $ROOT/P8A_refuse_real_h5.out || stop "refusal reason"
[ ! -e $ROOT/refuse_real_h5_01 ] || stop "refused case left an output"
echo "REFUSAL ok" >> $LOG
run s06 placebo_rehearsal.py P8_CONFIG_s06_r1.json 0b48c7123e9dd9e6a69e00970b2ae37582168ef7164ccd6ba5070324a2c272e7 || stop "s06 rc"
echo "RUN_DONE $(date '+%F %T')" >> $LOG
