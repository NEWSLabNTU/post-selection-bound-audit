# CL715 plan addendum 01 s15: deploy the K0 locate script to a NEW dir on 241, run its self-test, the formal-vs-formal rehearsal
# (seed 20261007; must give all zero) and the real run for seed 20261007. CPU only, nice 19. Each step stops the script on failure.
# Time limits: 1500 s per ledger pass. Basis: the K run read the same two ledgers' shards in 45 s (#133).
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
grep -q '^seed 20261007 compare rc=0' $D/b/chain.rc || { echo "STOP: seed 20261007 comparison not finished with rc=0"; exit 3; }
for p in $D/code_locate $D/code_locate.tar $D/out_locate $D/b/locate_rehearsal_s20261007 $D/b/s20261007/locate; do
  test -e $p && { echo "STOP: $p exists"; exit 3; }
done
df -B1 /home | tail -1
mkdir -p $D/code_locate $D/out_locate
cat <<'B64' | base64 -d > $D/code_locate.tar
__B64__
B64
sha256sum $D/code_locate.tar
tar -xf $D/code_locate.tar -C $D/code_locate
cd $D/code_locate && sha256sum *.py
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= MPLCONFIGDIR=$D/work/mpl PYTHONPATH=$B/formal_s20261007/code
$PY -B cl715_b_locate.py --selftest $D/out_locate/selftest.json; rc=$?
echo "selftest rc=$rc"
[ $rc -eq 0 ] || { echo "STOP: self-test did not pass"; exit 4; }
mkdir $D/b/locate_rehearsal_s20261007
timeout 1500 /usr/bin/time -v -o $D/out_locate/rehearsal_s20261007.time nice -n 19 $PY -B cl715_b_locate.py \
  --formal $B/formal_s20261007/ledger --new $B/formal_s20261007/ledger --out $D/b/locate_rehearsal_s20261007/LOCATE.json \
  > $D/out_locate/rehearsal_s20261007.log 2>&1
echo "rehearsal rc=$?"
grep -E 'Elapsed|Maximum resident' $D/out_locate/rehearsal_s20261007.time
R=$D/b/locate_rehearsal_s20261007/LOCATE.json
grep -q '"m_all_modes_mm":{"max":0.0,' $R && grep -q '"m_top1_mode_mm":{"max":0.0,' $R && grep -q '"top1_different":0,' $R \
  || { echo "STOP: rehearsal is not all zero"; tail -c 2000 $D/out_locate/rehearsal_s20261007.log; exit 4; }
echo "rehearsal all zero: yes"
mkdir $D/b/s20261007/locate
timeout 1500 /usr/bin/time -v -o $D/b/s20261007/out/locate.time nice -n 19 $PY -B cl715_b_locate.py \
  --formal $B/formal_s20261007/ledger --new $D/b/s20261007/ledger --out $D/b/s20261007/locate/LOCATE.json \
  > $D/b/s20261007/out/locate.log 2>&1
echo "locate rc=$?"
grep -E 'Elapsed|Maximum resident' $D/b/s20261007/out/locate.time
cat $D/b/s20261007/locate/LOCATE.json
echo
sha256sum $D/out_locate/selftest.json $R $D/b/s20261007/locate/LOCATE.json
cat $D/b/chain.rc
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
echo "=== end"
