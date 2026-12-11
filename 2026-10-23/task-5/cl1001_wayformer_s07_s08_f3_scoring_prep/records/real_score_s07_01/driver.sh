#!/bin/bash
set -u
RUN=/home/thsxw/cl812_s07_rehearsal_01/real_score_07_01
LOG=$RUN/SCORE.log
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
fin() { echo "DRIVER_DONE $1 $(date '+%F %T')" >> $LOG; exit 0; }
cd /home/thsxw/cl812_s07_rehearsal_01/cl1001_exec
export PYTHONPATH=/home/thsxw/cl812_s07_rehearsal_01/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
echo "START disposition_before $(date '+%F %T')" >> $LOG
"$PY" -Bu check_disposition_241.py DISP_EXPECT_s07_r3.json 9f1db84df1384d54ae69c32f4e3a2e439ce827701f397207a8d8fcd9b6a71bdb before > $RUN/disposition_before.out 2>&1
grep -q "^RESULT disposition before PASS$" $RUN/disposition_before.out || fin "STOP disposition_before"
args=(--tmpfs /)
for d in /*; do
  case "$d" in
    /proc) args+=(--bind /proc /proc);;
    /dev) args+=(--dev-bind /dev /dev);;
    *) if [ -L "$d" ]; then args+=(--symlink "$(readlink "$d")" "$d"); else args+=(--bind "$d" "$d"); fi;;
  esac
done
args+=(--ro-bind /home/thsxw/cl812_s07_rehearsal_01/pair_01/disposition/decision.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_01/decision.json --ro-bind /home/thsxw/cl812_s07_rehearsal_01/pair_01/disposition/investigation.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_01/investigation.json --ro-bind /home/thsxw/cl812_s07_rehearsal_01/pair_01/disposition/owner.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_01/owner.json)
cmd=(bwrap "${args[@]}" "$PY" -B /home/thsxw/cl812_s07_rehearsal_01/score_mask_01/scoring_entries.py score $RUN/request.json 2d62c0dac9c2e8a7f446c9d89a676e2ee9ccbf07f37be81d8caa1a870651071f)
printf '%q ' "${cmd[@]}" > $RUN/BWRAP_CMD.txt; echo >> $RUN/BWRAP_CMD.txt
echo "BWRAP_VERSION $(bwrap --version)" >> $LOG
cd /home/thsxw/cl812_s07_rehearsal_01/score_mask_01
echo "START score_bwrap $(date '+%F %T')" >> $LOG
"${cmd[@]}" > $RUN/score.out 2>&1; rc=$?
echo $rc > $RUN/score.rc
echo "END score_bwrap rc=$rc $(date '+%F %T')" >> $LOG
cd /home/thsxw/cl812_s07_rehearsal_01/cl1001_exec
"$PY" -Bu check_disposition_241.py DISP_EXPECT_s07_r3.json 9f1db84df1384d54ae69c32f4e3a2e439ce827701f397207a8d8fcd9b6a71bdb after > $RUN/disposition_after.out 2>&1
grep -q "^RESULT disposition after PASS$" $RUN/disposition_after.out || fin "STOP disposition_after"
test ! -e /tmp3 && echo "TMP3_ABSENT" >> $LOG || echo "TMP3_PRESENT" >> $LOG
fin "rc=$rc"
