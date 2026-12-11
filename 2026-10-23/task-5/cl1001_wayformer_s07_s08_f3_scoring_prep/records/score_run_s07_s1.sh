#!/bin/bash
set -u
ROOT=/home/thsxw/cl812_s07_rehearsal_01
E=$ROOT/cl1001_exec
cd $E
export PYTHONPATH=$ROOT/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code
export CUDA_VISIBLE_DEVICES=
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
LOG=$E/SCORE_s07_s1.log
stop() { echo "SCORE_STOP $1 $(date '+%F %T')" >> $LOG; exit 1; }
host() { name=$1; shift; echo "START $name $(date '+%F %T')" >> $LOG
  nice -n 15 ionice -c2 -n7 "$PY" -Bu "$@" > $E/s07_s1_$name.out 2>&1; rc=$?
  echo "END $name rc=$rc $(date '+%F %T')" >> $LOG; [ $rc -eq 0 ] || stop "$name rc=$rc"; }
result() { grep -q "^RESULT $2 PASS$" $E/s07_s1_$1.out || stop "$1 result not PASS"; }
host disposition_before check_disposition_241.py DISP_EXPECT_s07_r3.json 9f1db84df1384d54ae69c32f4e3a2e439ce827701f397207a8d8fcd9b6a71bdb before
result disposition_before "disposition before"
args=(--tmpfs /)
for d in /*; do
  case "$d" in
    /proc) args+=(--bind /proc /proc);;
    /dev) args+=(--dev-bind /dev /dev);;
    *) if [ -L "$d" ]; then args+=(--symlink "$(readlink "$d")" "$d"); else args+=(--bind "$d" "$d"); fi;;
  esac
done
args+=(--ro-bind $ROOT/pair_01/disposition/decision.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_01/decision.json --ro-bind $ROOT/pair_01/disposition/investigation.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_01/investigation.json --ro-bind $ROOT/pair_01/disposition/owner.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_01/owner.json)
cmd=(bwrap "${args[@]}" nice -n 15 ionice -c2 -n7 "$PY" -Bu p4_score_r2.py P4_CONFIG_s07_r1.json 7b373568f4b9c9d151d2a9691cc32b4ac2e0e73ae37f161bbdc85d947ecc5772 /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_01/decision.json 1334c120e5356edc8d43d93abaf733245e08fde4dc168aca96c190004f130644)
printf '%q ' "${cmd[@]}" > $E/BWRAP_CMD_s07_s1.txt; echo >> $E/BWRAP_CMD_s07_s1.txt
echo "BWRAP_VERSION $(bwrap --version)" >> $LOG
echo "START score_bwrap $(date '+%F %T')" >> $LOG
"${cmd[@]}" > $E/s07_s1_score.out 2>&1; rc=$?
echo "END score_bwrap rc=$rc $(date '+%F %T')" >> $LOG
[ $rc -eq 0 ] || stop "score_bwrap rc=$rc"
host disposition_after check_disposition_241.py DISP_EXPECT_s07_r3.json 9f1db84df1384d54ae69c32f4e3a2e439ce827701f397207a8d8fcd9b6a71bdb after
result disposition_after "disposition after"
host check_rehearsal check_seed_241.py EXPECT_s07_r1.json a86de572a02fd1bebd21a3ddc16a3ccabcc91839207e70c1af73d0102a461e66 rehearsal
result check_rehearsal rehearsal
echo "SCORE_DONE $(date '+%F %T')" >> $LOG
