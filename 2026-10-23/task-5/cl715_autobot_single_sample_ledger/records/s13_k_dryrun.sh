# CL715 supplement 01 s13: rehearsal of cl715_k_run.py on CPU with --new = the formal ledger itself (seed 20261007), so e = 0 for
# every action. Exercises BIND, REPRO (stored points from stored gains), the policy-action mapping and all outputs before the real
# run. Not a result: written to a separate dir b/k_dryrun_s20261007. nice 19 so that the running batch-1 ledger is not slowed.
# Time limit 1500 s. Basis: one pass over 2 x 2,915 formal shards (2 x 12.45 GB) and a 474 MB CSV; ~10 min expected.
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
test -e $D/b/k_dryrun_s20261007 && { echo "STOP: dry-run dir exists"; exit 3; }
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= MPLCONFIGDIR=$D/work/mpl PYTHONPATH=$B/formal_s20261007/code
cd $D/code_supp01
timeout 1500 /usr/bin/time -v -o $D/out_supp01/k_dryrun_s20261007.time nice -n 19 $PY -B cl715_k_run.py --seed 20261007 \
  --formal $B/formal_s20261007/ledger --new $B/formal_s20261007/ledger --actions $B/cl151_scoring/out/actions.csv \
  --windows $B/cl151_scoring/out/windows.csv --policy-dir $B/policy_real_cl231/runs/own/actions \
  --p7 $B/policy_real_cl231/runs/own/report_P7.json --t1b1 $B/cl152_desc/out/T1_B1.csv --out-dir $D/b/k_dryrun_s20261007 \
  > $D/out_supp01/k_dryrun_s20261007.log 2>&1
echo "dryrun rc=$?"
grep -E 'Elapsed|Maximum resident' $D/out_supp01/k_dryrun_s20261007.time
tail -c 3000 $D/out_supp01/k_dryrun_s20261007.log
echo
ls -la $D/b/k_dryrun_s20261007
date -Iseconds
echo "=== end"
