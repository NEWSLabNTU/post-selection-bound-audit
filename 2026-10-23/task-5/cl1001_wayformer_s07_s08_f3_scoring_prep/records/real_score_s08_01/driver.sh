#!/bin/bash
set -u
RUN=/home/thsxw/cl812_s08_rehearsal_01/real_score_08_01
LOG=$RUN/SCORE.log
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
fin() { echo "DRIVER_DONE $1 $(date '+%F %T')" >> $LOG; exit 0; }
cd /home/thsxw/cl812_s08_rehearsal_01/cl1001_exec
export PYTHONPATH=/home/thsxw/cl812_s08_rehearsal_01/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
echo "START disposition_before $(date '+%F %T')" >> $LOG
"$PY" -Bu check_disposition_241.py DISP_EXPECT_s08_r3.json 900b896fcf0d95276ceeb46410b41c963d24cc224b7d280fdfe5c62e083c4571 before > $RUN/disposition_before.out 2>&1
grep -q "^RESULT disposition before PASS$" $RUN/disposition_before.out || fin "STOP disposition_before"
args=(--tmpfs /)
for d in /*; do
  case "$d" in
    /proc) args+=(--bind /proc /proc);;
    /dev) args+=(--dev-bind /dev /dev);;
    *) if [ -L "$d" ]; then args+=(--symlink "$(readlink "$d")" "$d"); else args+=(--bind "$d" "$d"); fi;;
  esac
done
args+=(--ro-bind /home/thsxw/cl812_s08_rehearsal_01/pair_01/disposition/decision.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_02/decision.json --ro-bind /home/thsxw/cl812_s08_rehearsal_01/pair_01/disposition/investigation.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_02/investigation.json --ro-bind /home/thsxw/cl812_s08_rehearsal_01/pair_01/disposition/owner.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_02/owner.json)
cmd=(bwrap "${args[@]}" "$PY" -B /home/thsxw/cl812_s08_rehearsal_01/score_mask_01/scoring_entries.py score $RUN/request.json 2a684a99260038bd09143f59144812fec883800494fdb34c6408a1f78f842d55)
printf '%q ' "${cmd[@]}" > $RUN/BWRAP_CMD.txt; echo >> $RUN/BWRAP_CMD.txt
echo "BWRAP_VERSION $(bwrap --version)" >> $LOG
cd /home/thsxw/cl812_s08_rehearsal_01/score_mask_01
echo "START score_bwrap $(date '+%F %T')" >> $LOG
"${cmd[@]}" > $RUN/score.out 2>&1; rc=$?
echo $rc > $RUN/score.rc
echo "END score_bwrap rc=$rc $(date '+%F %T')" >> $LOG
cd /home/thsxw/cl812_s08_rehearsal_01/cl1001_exec
"$PY" -Bu check_disposition_241.py DISP_EXPECT_s08_r3.json 900b896fcf0d95276ceeb46410b41c963d24cc224b7d280fdfe5c62e083c4571 after > $RUN/disposition_after.out 2>&1
grep -q "^RESULT disposition after PASS$" $RUN/disposition_after.out || fin "STOP disposition_after"
test ! -e /tmp3 && echo "TMP3_ABSENT" >> $LOG || echo "TMP3_PRESENT" >> $LOG
fin "rc=$rc"
