# CL772 s38: supplement 02 section 3 (M), the 241 part: per vehicle-day series y_d and beta_d of every banded reading (three seeds)
# and of the six migration directions, with checks M0 and M4 (cl715_s02_days.py, deployed in code_s02 by s35). CPU only
# (CUDA_VISIBLE_DEVICES empty), nice 19. Every input outside this task's dir is opened by its explicit path (supplement 02 section 6:
# the city file; the stored actions.csv / windows.csv that the K and X runs read). DAYS.json is printed as one line between marker
# lines with its sha256. Limit 1800 s. Basis: the X run read the same three actions.csv files in 16 s (#148).
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
test -e $D/m_days && { echo "STOP: $D/m_days exists"; exit 3; }
A6=$B/formal_s20261006/cl182/scoring/out; A7=$B/cl151_scoring/out; A8=$B/formal_s20261008/cl167/scoring/out
CITY=$B/cl152_desc/inputs/development_v2_full_recordings.csv
sha256sum $CITY $A6/actions.csv $A6/windows.csv $A7/actions.csv $A7/windows.csv $A8/actions.csv $A8/windows.csv $D/x/X_SUMMARY.json \
  $D/b/s2026100[678]/k/*
mkdir $D/m_days
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= MPLCONFIGDIR=$D/work/mpl PYTHONPATH=$B/formal_s20261007/code
cd $D/code_s02
timeout 1800 /usr/bin/time -v -o $D/out_s02/days.time nice -n 19 $PY -B cl715_s02_days.py --seeds 20261006,20261007,20261008 \
  --k-dirs $D/b/s20261006/k,$D/b/s20261007/k,$D/b/s20261008/k --actions $A6/actions.csv,$A7/actions.csv,$A8/actions.csv \
  --windows $A6/windows.csv,$A7/windows.csv,$A8/windows.csv --city $CITY --x-summary $D/x/X_SUMMARY.json \
  --out $D/m_days/DAYS.json > $D/out_s02/days.log 2>&1
echo "days rc=$?"
grep -E 'Elapsed|Maximum resident' $D/out_s02/days.time
tail -c 2000 $D/out_s02/days.log
echo
echo DAYS_BEGIN
cat $D/m_days/DAYS.json
echo DAYS_END
echo "DAYS_SHA256 $(sha256sum $D/m_days/DAYS.json | cut -d' ' -f1)"
date -Iseconds
echo "=== end"
