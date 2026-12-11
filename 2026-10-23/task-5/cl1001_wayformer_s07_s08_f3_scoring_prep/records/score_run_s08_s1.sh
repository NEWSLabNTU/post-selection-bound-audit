#!/bin/bash
set -u
ROOT=/home/thsxw/cl812_s08_rehearsal_01
E=$ROOT/cl1001_exec
cd $E
export PYTHONPATH=$ROOT/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code
export CUDA_VISIBLE_DEVICES=
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
LOG=$E/SCORE_s08_s1.log
stop() { echo "SCORE_STOP $1 $(date '+%F %T')" >> $LOG; exit 1; }
host() { name=$1; shift; echo "START $name $(date '+%F %T')" >> $LOG
  nice -n 15 ionice -c2 -n7 "$PY" -Bu "$@" > $E/s08_s1_$name.out 2>&1; rc=$?
  echo "END $name rc=$rc $(date '+%F %T')" >> $LOG; [ $rc -eq 0 ] || stop "$name rc=$rc"; }
result() { grep -q "^RESULT $2 PASS$" $E/s08_s1_$1.out || stop "$1 result not PASS"; }
host disposition_before check_disposition_241.py DISP_EXPECT_s08_r3.json 900b896fcf0d95276ceeb46410b41c963d24cc224b7d280fdfe5c62e083c4571 before
result disposition_before "disposition before"
args=(--tmpfs /)
for d in /*; do
  case "$d" in
    /proc) args+=(--bind /proc /proc);;
    /dev) args+=(--dev-bind /dev /dev);;
    *) if [ -L "$d" ]; then args+=(--symlink "$(readlink "$d")" "$d"); else args+=(--bind "$d" "$d"); fi;;
  esac
done
args+=(--ro-bind $ROOT/pair_01/disposition/decision.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_02/decision.json --ro-bind $ROOT/pair_01/disposition/investigation.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_02/investigation.json --ro-bind $ROOT/pair_01/disposition/owner.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_02/owner.json)
cmd=(bwrap "${args[@]}" nice -n 15 ionice -c2 -n7 "$PY" -Bu p4_score_r2.py P4_CONFIG_s08_r2.json b62173e34d7ea6e94e50e4e66989c3948263fd574caf2b5efdc3f341d665ecf9 /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_02/decision.json 955b07884435176a3f577ba1626fa5a5a58b4560ea0ca265d36ace0bc1298546)
printf '%q ' "${cmd[@]}" > $E/BWRAP_CMD_s08_s1.txt; echo >> $E/BWRAP_CMD_s08_s1.txt
echo "BWRAP_VERSION $(bwrap --version)" >> $LOG
echo "START score_bwrap $(date '+%F %T')" >> $LOG
"${cmd[@]}" > $E/s08_s1_score.out 2>&1; rc=$?
echo "END score_bwrap rc=$rc $(date '+%F %T')" >> $LOG
[ $rc -eq 0 ] || stop "score_bwrap rc=$rc"
host disposition_after check_disposition_241.py DISP_EXPECT_s08_r3.json 900b896fcf0d95276ceeb46410b41c963d24cc224b7d280fdfe5c62e083c4571 after
result disposition_after "disposition after"
host check_rehearsal check_seed_241.py EXPECT_s08_r1.json 2fd011fc26a43a2efb1b2d556829f5a2a7e333783d1beb4b2edffc849f1b7d35 rehearsal
result check_rehearsal rehearsal
echo "SCORE_DONE $(date '+%F %T')" >> $LOG
