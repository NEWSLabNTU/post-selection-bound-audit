#!/bin/bash
set -u
ROOT=/home/thsxw/cl812_s08_rehearsal_01
E=$ROOT/cl1001_exec
cd $E
export PYTHONPATH=$ROOT/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code
export CUDA_VISIBLE_DEVICES=
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
LOG=$E/CHAIN_s08_c1.log
step() { name=$1; shift; echo "START $name $(date '+%F %T')" >> $LOG
  nice -n 15 ionice -c2 -n7 "$PY" -Bu "$@" > $E/s08_c1_$name.out 2>&1; rc=$?
  echo "END $name rc=$rc $(date '+%F %T')" >> $LOG
  [ $rc -eq 0 ] || { echo "CHAIN_STOP $name rc=$rc" >> $LOG; exit 1; }; }
result() { grep -q "^RESULT $2 PASS$" $E/s08_c1_$1.out || { echo "CHAIN_STOP $1 result not PASS" >> $LOG; exit 1; }; }
step check_inputs check_seed_241.py EXPECT_s08_r1.json 2fd011fc26a43a2efb1b2d556829f5a2a7e333783d1beb4b2edffc849f1b7d35 inputs
result check_inputs inputs
step prod_a1 p4_fixture.py prod_a1 P4_CONFIG_s08_r2.json b62173e34d7ea6e94e50e4e66989c3948263fd574caf2b5efdc3f341d665ecf9
step check_a1 check_seed_241.py EXPECT_s08_r1.json 2fd011fc26a43a2efb1b2d556829f5a2a7e333783d1beb4b2edffc849f1b7d35 a1
result check_a1 a1
step fixture p4_fixture.py fixture P4_CONFIG_s08_r2.json b62173e34d7ea6e94e50e4e66989c3948263fd574caf2b5efdc3f341d665ecf9
step refusals p4_fixture.py refusals P4_CONFIG_s08_r2.json b62173e34d7ea6e94e50e4e66989c3948263fd574caf2b5efdc3f341d665ecf9
echo "CHAIN_DONE $(date '+%F %T')" >> $LOG
