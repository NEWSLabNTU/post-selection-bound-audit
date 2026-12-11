# CL715 plan addendum 02 s19: deploy the K0b top1diff script to a NEW dir on 241, run its self-test, the formal-vs-formal
# rehearsal (seed 20261006; must give no change) and the real runs for seeds 20261006 and 20261007. CPU only, nice 19. Each step
# stops the script on failure. Each real run's change count is checked against that seed's B comparison (B_COMPARE.json).
# Limits: 1500 s per run. Basis: the locate script read the same two ledgers' shards in 21-25 s (#134, #137).
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
grep -q '^seed 20261006 compare rc=0' $D/b/chain.rc || { echo "STOP: seed 20261006 comparison not finished with rc=0"; exit 3; }
for p in $D/code_top1diff $D/code_top1diff.tar $D/out_top1diff $D/b/top1diff_rehearsal_s20261006 $D/b/s20261006/top1diff \
         $D/b/s20261007/top1diff; do
  test -e $p && { echo "STOP: $p exists"; exit 3; }
done
df -B1 /home | tail -1
mkdir -p $D/code_top1diff $D/out_top1diff
cat <<'B64' | base64 -d > $D/code_top1diff.tar
__B64__
B64
sha256sum $D/code_top1diff.tar
tar -xf $D/code_top1diff.tar -C $D/code_top1diff
cd $D/code_top1diff && sha256sum *.py
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= MPLCONFIGDIR=$D/work/mpl PYTHONPATH=$B/formal_s20261007/code
$PY -B cl715_b_top1diff.py --selftest $D/out_top1diff/selftest.json; rc=$?
echo "selftest rc=$rc"
[ $rc -eq 0 ] || { echo "STOP: self-test did not pass"; exit 4; }
mkdir $D/b/top1diff_rehearsal_s20261006
R=$D/b/top1diff_rehearsal_s20261006/TOP1DIFF.json
timeout 1500 /usr/bin/time -v -o $D/out_top1diff/rehearsal_s20261006.time nice -n 19 $PY -B cl715_b_top1diff.py \
  --formal $B/formal_s20261006/ledger --new $B/formal_s20261006/ledger --out $R > $D/out_top1diff/rehearsal_s20261006.log 2>&1
echo "rehearsal rc=$?"
grep -E 'Elapsed|Maximum resident' $D/out_top1diff/rehearsal_s20261006.time
cat $R
echo
grep -q '"top1_different":0,' $R && grep -q '"changed_outside_reach":0,' $R && grep -q '"stored_top1_mismatch":0,' $R \
  && grep -q -F '"changed":[]' $R || { echo "STOP: rehearsal is not a no-change result"; tail -c 2000 $D/out_top1diff/rehearsal_s20261006.log; exit 4; }
echo "rehearsal no change: yes"
for s in 20261006 20261007; do
  S=$D/b/s$s
  T=$S/top1diff/TOP1DIFF.json
  mkdir $S/top1diff
  timeout 1500 /usr/bin/time -v -o $S/out/top1diff.time nice -n 19 $PY -B cl715_b_top1diff.py \
    --formal $B/formal_s$s/ledger --new $S/ledger --out $T > $S/out/top1diff.log 2>&1
  echo "top1diff s$s rc=$?"
  grep -E 'Elapsed|Maximum resident' $S/out/top1diff.time
  cat $T
  echo
  c_b=$(grep -o '"top1_different":[0-9]*' $S/compare/B_COMPARE.json | cut -d: -f2)
  c_t=$(grep -o '"top1_different":[0-9]*' $T | cut -d: -f2)
  echo "s$s changes: B comparison $c_b, top1diff $c_t"
  [ -n "$c_t" ] && [ "$c_b" = "$c_t" ] || { echo "STOP: change counts differ for s$s"; tail -c 2000 $S/out/top1diff.log; exit 4; }
  grep -q '"changed_outside_reach":0,' $T && grep -q '"stored_top1_mismatch":0,' $T \
    || { echo "STOP: s$s has a change outside reach or a stored top1 mismatch"; exit 4; }
  echo "s$s checks pass"
done
sha256sum $D/out_top1diff/selftest.json $R $D/b/s20261006/top1diff/TOP1DIFF.json $D/b/s20261007/top1diff/TOP1DIFF.json
cat $D/b/chain.rc
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
echo "=== end"
