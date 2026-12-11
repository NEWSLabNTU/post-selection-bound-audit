N=/home/thsxw/cl131/cl449_blindfit; V=$N/v4; O=$N/evidence_v4; R=$N/rehearsal_v4
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $O/rerun.sh && { echo "STOP: rerun exists"; exit 3; }
cat > $O/rerun.sh <<RUN
while [ ! -e $R/queue.done ]; do sleep 60; done
cd $V
env -i PATH=/usr/bin:/bin HOME=$O OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 nice -n 19 ionice -c2 -n7 \
  $PY -B tests/obs_driver.py $V $O/fixtures_rerun F08_partial_write F08b_relaunch_after_partial < /dev/null > $O/rerun.log 2>&1; echo \$? > $O/rerun.rc
RUN
nohup setsid bash $O/rerun.sh > /dev/null 2>&1 < /dev/null &
echo queued-rerun; cat $R/queue.log
