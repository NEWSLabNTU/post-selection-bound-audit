N="/home/thsxw/cl131/cl449_blindfit"
V="/home/thsxw/cl131/cl449_blindfit/v5r2"
PY="/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
O="/home/thsxw/cl131/cl449_blindfit/evidence_v5r2"
cd $V
E="env -i PATH=/usr/bin:/bin HOME=$O OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4"
L="nice -n 19 ionice -c2 -n7"
date -Iseconds > $O/started
$E CUDA_VISIBLE_DEVICES= $L $PY -B -m unittest -v tests.test_cl449 tests.test_cl449_supp02 < /dev/null > $O/unittest.log 2>&1; echo $? > $O/unittest.rc
$E $L $PY -B tests/static_audit.py $V $O/STATIC_AUDIT.json < /dev/null > $O/static.log 2>&1; echo $? > $O/static.rc
$E $L $PY -B tests/strace_audit.py $V $O/strace < /dev/null > $O/strace.log 2>&1; echo $? > $O/strace.rc
$E $L $PY -B tests/obs_driver.py $V $O/fixtures < /dev/null > $O/obs.log 2>&1; echo $? > $O/obs.rc
date -Iseconds > $O/done
