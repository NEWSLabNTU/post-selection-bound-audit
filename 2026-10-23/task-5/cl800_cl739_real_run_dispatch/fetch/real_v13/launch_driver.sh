#!/bin/bash
# CL800 step 3 wrapper (dispatch r2 section 3 step 3): runs the driver once, detached by the caller with nohup setsid,
# working directory real_v13/code; stdout and stderr go to real_v13/driver.stdout / driver.stderr (not read before stage
# 3 ends); the exit code is written to real_v13/driver_rc.txt (temporary name first, then renamed).
D=/home/thsxw/cl131/planted_signal_cl739/real_v13
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd $D/code || { echo 97 > $D/driver_rc.txt.partial; mv $D/driver_rc.txt.partial $D/driver_rc.txt; exit 97; }
nice -n 19 $PY -B -m cl162.driver_planted --config $D/driver_real.json < /dev/null > $D/driver.stdout 2> $D/driver.stderr
rc=$?
echo $rc > $D/driver_rc.txt.partial
mv $D/driver_rc.txt.partial $D/driver_rc.txt
