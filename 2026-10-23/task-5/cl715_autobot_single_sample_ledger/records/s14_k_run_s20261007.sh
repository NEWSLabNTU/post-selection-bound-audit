# CL715 supplement 01 s14: K1-K5 for seed 20261007 (real run), CPU only, after its batch-1 ledger and the B comparison finished.
# Time limit 1500 s. Basis: the s13 rehearsal on the same inputs took 6:25 at nice 19.
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
S=$D/b/s20261007
grep -q '^seed 20261007 compare rc=0' $D/b/chain.rc || { echo "STOP: seed 20261007 comparison not finished with rc=0"; exit 3; }
test -e $S/k && { echo "STOP: $S/k exists"; exit 3; }
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= MPLCONFIGDIR=$D/work/mpl PYTHONPATH=$B/formal_s20261007/code
cd $D/code_supp01
timeout 1500 /usr/bin/time -v -o $S/out/k.time nice -n 19 $PY -B cl715_k_run.py --seed 20261007 \
  --formal $B/formal_s20261007/ledger --new $S/ledger --actions $B/cl151_scoring/out/actions.csv \
  --windows $B/cl151_scoring/out/windows.csv --policy-dir $B/policy_real_cl231/runs/own/actions \
  --p7 $B/policy_real_cl231/runs/own/report_P7.json --t1b1 $B/cl152_desc/out/T1_B1.csv --out-dir $S/k > $S/out/k.log 2>&1
echo "k rc=$?"
grep -E 'Elapsed|Maximum resident' $S/out/k.time
cat $S/k/K_SUMMARY.json
echo
sha256sum $S/k/*
date -Iseconds
echo "=== end"
