N=/home/thsxw/cl131/cl449_blindfit; V=$N/v5r2; O=$N/evidence_v5r2; C=$O/code_rerun14; PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $C && { echo "STOP: $C exists"; exit 3; }
cp -r $V $C && cp $O/obs_driver_final.py $C/tests/obs_driver.py
cd $C && env -i PATH=/usr/bin:/bin $PY -I -B -c "import sys;sys.path.insert(0,\".\");from cl449 import codefiles;print(codefiles.manifest(\".\")[0])"
cat > $O/rerun14b.sh <<RUN
cd $C
env -i PATH=/usr/bin:/bin HOME=$O OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 nice -n 19 ionice -c2 -n7 \
  $PY -B tests/obs_driver.py $C $O/fixtures_rerun14b F14a_pause_before_commit F14b_during_commit_gap < /dev/null > $O/rerun14b.log 2>&1; echo \$? > $O/rerun14b.rc
RUN
nohup setsid bash $O/rerun14b.sh > /dev/null 2>&1 < /dev/null &
echo queued-rerun14b
