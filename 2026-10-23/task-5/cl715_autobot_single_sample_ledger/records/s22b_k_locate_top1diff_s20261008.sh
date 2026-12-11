# CL715 s22b: same as s22 (23a22525, never run) except the start check reads the relaunch record b/resume_s20261008.rc (s26),
# because seed 20261008's comparison now runs in the relaunch instead of the chain.
# CL715 s22: for seed 20261008, after its batch-1 ledger and B comparison finished: supplement 01 K1-K5 (code_supp01), plan
# addendum 01 K0 locate (code_locate) and plan addendum 02 K0b top1diff (code_top1diff). Real runs; CPU only, nice 19; nothing is
# deployed here (all three code dirs were deployed and self-tested earlier: #132, #134, #138). Released by ruling CL742 section 4.
# Every stored file outside the task dir is opened by its explicit path (ruling CL742 section 2: no listing or search outside it).
# Each step stops the script on failure. Limits: 1500 s per run. Basis: seed 20261006 took 0:21 (K), 0:21 (locate), 0:15 (K0b) and
# seed 20261007's K0b took 5:52 (#137, #138).
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
S=$D/b/s20261008
F=$B/formal_s20261008
grep -q '^seed 20261008 compare rc=0' $D/b/resume_s20261008.rc || { echo "STOP: seed 20261008 comparison (relaunch) not finished with rc=0"; exit 3; }
for p in $S/k $S/locate $S/top1diff; do test -e $p && { echo "STOP: $p exists"; exit 3; }; done
IN="$F/cl167/scoring/out/actions.csv $F/cl167/scoring/out/windows.csv $F/cl167/desc/out/T1_B1.csv \
 $B/policy_real_cl231/runs/own/report_P7.json $B/policy_real_cl231/runs/own/actions/G_direct_s20261008.csv \
 $B/policy_real_cl231/runs/own/actions/H_cv_s20261008.csv $B/policy_real_cl231/runs/own/actions/P_del_s20261008.csv"
for f in $IN; do test -f $f || { echo "STOP: missing $f"; exit 3; }; done
echo "==== stored inputs as read (sha256)"
sha256sum $IN
echo "==== code"
sha256sum $D/code_supp01/*.py $D/code_locate/*.py $D/code_top1diff/*.py
df -B1 /home | tail -1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= MPLCONFIGDIR=$D/work/mpl PYTHONPATH=$B/formal_s20261007/code
cd $D/code_supp01
timeout 1500 /usr/bin/time -v -o $S/out/k.time nice -n 19 $PY -B cl715_k_run.py --seed 20261008 \
  --formal $F/ledger --new $S/ledger --actions $F/cl167/scoring/out/actions.csv \
  --windows $F/cl167/scoring/out/windows.csv --policy-dir $B/policy_real_cl231/runs/own/actions \
  --p7 $B/policy_real_cl231/runs/own/report_P7.json --t1b1 $F/cl167/desc/out/T1_B1.csv --out-dir $S/k > $S/out/k.log 2>&1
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
rc=$?
echo "locate rc=$rc"
grep -E 'Elapsed|Maximum resident' $S/out/locate.time
cat $S/locate/LOCATE.json
echo
sha256sum $S/locate/LOCATE.json
[ $rc -eq 0 ] || { echo "STOP: locate rc=$rc"; tail -c 2000 $S/out/locate.log; exit 4; }
cd $D/code_top1diff
T=$S/top1diff/TOP1DIFF.json
mkdir $S/top1diff
timeout 1500 /usr/bin/time -v -o $S/out/top1diff.time nice -n 19 $PY -B cl715_b_top1diff.py \
  --formal $F/ledger --new $S/ledger --out $T > $S/out/top1diff.log 2>&1
echo "top1diff s20261008 rc=$?"
grep -E 'Elapsed|Maximum resident' $S/out/top1diff.time
cat $T
echo
c_b=$(grep -o '"top1_different":[0-9]*' $S/compare/B_COMPARE.json | cut -d: -f2)
c_t=$(grep -o '"top1_different":[0-9]*' $T | cut -d: -f2)
echo "s20261008 changes: B comparison $c_b, top1diff $c_t"
[ -n "$c_t" ] && [ "$c_b" = "$c_t" ] || { echo "STOP: change counts differ for s20261008"; tail -c 2000 $S/out/top1diff.log; exit 4; }
grep -q '"changed_outside_reach":0,' $T && grep -q '"stored_top1_mismatch":0,' $T \
  || { echo "STOP: s20261008 has a change outside reach or a stored top1 mismatch"; exit 4; }
echo "s20261008 top1diff checks pass"
sha256sum $T
cat $D/b/chain.rc $D/b/resume_s20261008.rc
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=gpu_bus_id,pid --format=csv,noheader | awk -F', ' '$1=="00000000:02:00.0"{print $2}'); do
  ps -o pid=,user=,etime=,args= -p $p | cut -c1-240
done
date -Iseconds
echo "=== end"
