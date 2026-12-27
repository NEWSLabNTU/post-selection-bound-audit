nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118: the full run's way of making the common arrays (one member list for all 100 roots), on the trial's 66 records of one root; CPU, nice 19, no model call. Writes under trial_04. Deletes nothing.
set -u
J=/home/thsxw/cl1148_ctrain; PY=/home/thsxw/cl820/cl823/venv/bin/python; export CL1148_SET=trial_04 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 TMPDIR=$J/tmp
mkdir -p $J/tests_04; cat > $J/tests_04/all_route.py <<'PYEOF'
import sys, time
sys.path.insert(0, '/home/thsxw/cl1148_ctrain/code')
import json, ego_arrays as E, ctrain_lib as L
t = time.time(); roots = E.all_roots(); every, n = E.member_lists(roots); t1 = time.time(); L.yield_point()
dest = E.arrays('training-00008', 66, lists=every); t2 = time.time()
same = L.sha(dest) == L.sha(L.BASE / 'trial_03/common/training-00008.npz')
print('ROUTE roots', len(roots), 'member rows', n, 'list_s', round(t1 - t, 1), 'arrays_66_s', round(t2 - t1, 1), 'same_file_as_trial_03', same)
PYEOF
nice -n 19 $PY -B $J/tests_04/all_route.py; echo "EXIT_ROUTE $?"
nice -n 19 $PY -B $J/code/build_table.py densetnt 20261006 /mnt/renegade/thsxw/cl1148_ctrain/trial_04/tables all; echo "EXIT_TABLE_WITHOUT_ROOTS $?"
nice -n 19 $PY -B $J/code/forward_train.py densetnt cpu all; echo "EXIT_FORWARD_WITHOUT_ARRAYS $?"
bash $J/code/wait_full.sh check; sha256sum $J/code/full_job.sh; date -Is
