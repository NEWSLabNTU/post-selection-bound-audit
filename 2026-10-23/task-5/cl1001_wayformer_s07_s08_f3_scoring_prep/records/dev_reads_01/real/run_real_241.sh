#!/bin/bash
# CL1001 exploratory development reads: placebo 06/07/08 then FDE 06/07/08; CPU; any failure stops.
set -u
export PYTHONPATH=/home/thsxw/cl812_s07_rehearsal_01/candidate_01
export CUDA_VISIBLE_DEVICES=
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
LOG=/home/thsxw/cl1001_placebo_real_01/RUN_REAL.log
stop() { echo "RUN_STOP $1 $(date '+%F %T')" >> $LOG; echo 1 > /home/thsxw/cl1001_placebo_real_01/REAL.rc; exit 1; }
echo "START placebo_s06 $(date '+%F %T')" >> $LOG; cd /home/thsxw/cl1001_placebo_real_01/exec
nice -n 15 ionice -c2 -n7 "$PY" -Bu placebo_real.py CFG_PLACEBO_s06.json 45fad54c3236081a0f09c68210487b0878c82f8496c06a103649e33fd150c9c0 > /home/thsxw/cl1001_placebo_real_01/placebo_s06.out 2>&1; rc=$?
echo "END placebo_s06 rc=$rc $(date '+%F %T')" >> $LOG
[ $rc -eq 0 ] && grep -q "^PLACEBO_REAL_DONE " /home/thsxw/cl1001_placebo_real_01/placebo_s06.out || stop "placebo_s06"
echo "START placebo_s07 $(date '+%F %T')" >> $LOG; cd /home/thsxw/cl1001_placebo_real_01/exec
nice -n 15 ionice -c2 -n7 "$PY" -Bu placebo_real.py CFG_PLACEBO_s07.json cca6b0f3f0ad5fa605f0ab78199a3e7bddec53756411683d42d3df10519baeac > /home/thsxw/cl1001_placebo_real_01/placebo_s07.out 2>&1; rc=$?
echo "END placebo_s07 rc=$rc $(date '+%F %T')" >> $LOG
[ $rc -eq 0 ] && grep -q "^PLACEBO_REAL_DONE " /home/thsxw/cl1001_placebo_real_01/placebo_s07.out || stop "placebo_s07"
echo "START placebo_s08 $(date '+%F %T')" >> $LOG; cd /home/thsxw/cl1001_placebo_real_01/exec
nice -n 15 ionice -c2 -n7 "$PY" -Bu placebo_real.py CFG_PLACEBO_s08.json a4cdb7e792fee7a804bafd21e6bbd68777be9ac7a46b600e249f709e4c3a9a44 > /home/thsxw/cl1001_placebo_real_01/placebo_s08.out 2>&1; rc=$?
echo "END placebo_s08 rc=$rc $(date '+%F %T')" >> $LOG
[ $rc -eq 0 ] && grep -q "^PLACEBO_REAL_DONE " /home/thsxw/cl1001_placebo_real_01/placebo_s08.out || stop "placebo_s08"
cp /home/thsxw/cl1001_placebo_real_01/ACCESS_LOG.md /home/thsxw/cl1001_fde_explore_01/ACCESS_LOG.md || stop "log copy"
echo "START fde_s06 $(date '+%F %T')" >> $LOG; cd /home/thsxw/cl1001_fde_explore_01/exec
nice -n 15 ionice -c2 -n7 "$PY" -Bu fde_explore.py CFG_FDE_s06.json fe3009c46dd23f49b62ea15576a7dbff34dd4f4aa44181fd4f9d7bf04b4d8430 > /home/thsxw/cl1001_fde_explore_01/fde_s06.out 2>&1; rc=$?
echo "END fde_s06 rc=$rc $(date '+%F %T')" >> $LOG
[ $rc -eq 0 ] && grep -q "^FDE_DONE " /home/thsxw/cl1001_fde_explore_01/fde_s06.out || stop "fde_s06"
echo "START fde_s07 $(date '+%F %T')" >> $LOG; cd /home/thsxw/cl1001_fde_explore_01/exec
nice -n 15 ionice -c2 -n7 "$PY" -Bu fde_explore.py CFG_FDE_s07.json 437f401bffd961f4e49c52951a9da6e77fc36692b689ea743f8328d44adfd912 > /home/thsxw/cl1001_fde_explore_01/fde_s07.out 2>&1; rc=$?
echo "END fde_s07 rc=$rc $(date '+%F %T')" >> $LOG
[ $rc -eq 0 ] && grep -q "^FDE_DONE " /home/thsxw/cl1001_fde_explore_01/fde_s07.out || stop "fde_s07"
echo "START fde_s08 $(date '+%F %T')" >> $LOG; cd /home/thsxw/cl1001_fde_explore_01/exec
nice -n 15 ionice -c2 -n7 "$PY" -Bu fde_explore.py CFG_FDE_s08.json 7e77c2d3264fc11fd2682bed9c21a2fa3aa555616fbb94a0451baff6b5e8a5d2 > /home/thsxw/cl1001_fde_explore_01/fde_s08.out 2>&1; rc=$?
echo "END fde_s08 rc=$rc $(date '+%F %T')" >> $LOG
[ $rc -eq 0 ] && grep -q "^FDE_DONE " /home/thsxw/cl1001_fde_explore_01/fde_s08.out || stop "fde_s08"
echo "RUN_DONE $(date '+%F %T')" >> $LOG; echo 0 > /home/thsxw/cl1001_placebo_real_01/REAL.rc
