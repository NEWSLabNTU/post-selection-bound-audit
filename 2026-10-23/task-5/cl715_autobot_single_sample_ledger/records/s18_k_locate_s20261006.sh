# CL715 s18: supplement 01 K1-K5 and plan addendum 01 K0 locate for seed 20261006 (real runs; CPU only, nice 19), after its
# batch-1 ledger and B comparison finished ("seed 20261006 compare rc=0", read in #135). Nothing is deployed here: the K run uses
# code_supp01 (deployed #132) and the locate uses code_locate (deployed and self-tested #134). The locate rehearsal (formal vs
# formal) ran once, for seed 20261007, as addendum 01 plans; it is not repeated. Each step stops the script on failure.
# Limits: 1500 s per run. Basis: on ledgers of the same size seed 20261007 took 0:45 (K, #133) and 0:25 (locate, #134).
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
S=$D/b/s20261006
F=$B/formal_s20261006
grep -q '^seed 20261006 compare rc=0' $D/b/chain.rc || { echo "STOP: seed 20261006 comparison not finished with rc=0"; exit 3; }
for p in $S/k $S/locate; do test -e $p && { echo "STOP: $p exists"; exit 3; }; done
IN="$F/cl182/scoring/out/actions.csv $F/cl182/scoring/out/windows.csv $F/cl182/desc/out/T1_B1.csv \
 $B/policy_real_cl231/runs/own/report_P7.json $B/policy_real_cl231/runs/own/actions/G_direct_s20261006.csv \
 $B/policy_real_cl231/runs/own/actions/H_cv_s20261006.csv $B/policy_real_cl231/runs/own/actions/P_del_s20261006.csv"
for f in $IN; do test -f $f || { echo "STOP: missing $f"; exit 3; }; done
echo "==== stored inputs as read (sha256)"
sha256sum $IN
echo "==== code"
sha256sum $D/code_supp01/*.py $D/code_locate/*.py
df -B1 /home | tail -1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= MPLCONFIGDIR=$D/work/mpl PYTHONPATH=$B/formal_s20261007/code
cd $D/code_supp01
timeout 1500 /usr/bin/time -v -o $S/out/k.time nice -n 19 $PY -B cl715_k_run.py --seed 20261006 \
  --formal $F/ledger --new $S/ledger --actions $F/cl182/scoring/out/actions.csv \
  --windows $F/cl182/scoring/out/windows.csv --policy-dir $B/policy_real_cl231/runs/own/actions \
  --p7 $B/policy_real_cl231/runs/own/report_P7.json --t1b1 $F/cl182/desc/out/T1_B1.csv --out-dir $S/k > $S/out/k.log 2>&1
rc=$?
echo "k rc=$rc"
grep -E 'Elapsed|Maximum resident' $S/out/k.time
cat $S/k/K_SUMMARY.json
echo
sha256sum $S/k/*
[ $rc -eq 0 ] || { echo "STOP: K run rc=$rc"; tail -c 2000 $S/out/k.log; exit 4; }
cd $D/code_locate
mkdir $S/locate
timeout 1500 /usr/bin/time -v -o $S/out/locate.time nice -n 19 $PY -B cl715_b_locate.py \
  --formal $F/ledger --new $S/ledger --out $S/locate/LOCATE.json > $S/out/locate.log 2>&1
echo "locate rc=$?"
grep -E 'Elapsed|Maximum resident' $S/out/locate.time
cat $S/locate/LOCATE.json
echo
sha256sum $S/locate/LOCATE.json
cat $D/b/chain.rc
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=gpu_bus_id,pid --format=csv,noheader | awk -F', ' '$1=="00000000:02:00.0"{print $2}'); do
  ps -o pid=,user=,etime=,args= -p $p | cut -c1-240
done
date -Iseconds
echo "=== end"
