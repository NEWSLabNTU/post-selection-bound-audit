# CL715 s08: B chain on 241, detached, GPU0 only. Order per dispatch: seed 20261007 first (its 50-window speed test is done),
# then 20261006 and 20261008. Per seed: [speed test on the first 50 windows] -> extrapolation gate -> full batch-1 ledger in the same
# dir (the tool skips the 50 verified shards) -> comparison with the formal ledger. Before each GPU step GPU0 must have no compute
# process; otherwise the chain stops and records why.
# Time limits (basis):
#  - speed test 7200 s: as s05 (52,533 actions; 30 ms per forward would be ~26 min); seed 20261007 measured 5:36.
#  - extrapolation gate 21600 s = the dispatch's 6 h per seed: elapsed(speed) x all actions / first-50 actions, computed below.
#  - full run: 1.5 x the extrapolation (the measured rate already includes model load), at least 3600 s.
#  - comparison 3600 s: reads 2,915 formal shards (12.45 GB) and 2,915 new shards (~2.7 GB) once on CPU.
nvidia-smi
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
test -e $D/b/chain.rc && { echo "STOP: chain already launched"; exit 3; }
grep -q '^speed50 rc=0' $D/b/s20261007/out/b.rc || { echo "STOP: seed 20261007 speed test not rc=0"; exit 3; }
n0=$(nvidia-smi --query-compute-apps=gpu_bus_id --format=csv,noheader | grep -c 00000000:02:00.0)
echo "gpu0 compute apps: $n0"
[ "$n0" -eq 0 ] || { echo "STOP: GPU0 has compute processes"; exit 5; }
df -B1 /home
cat > $D/b/run_b.sh <<'RUN'
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
export CUDA_VISIBLE_DEVICES=0 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH=$B/formal_s20261007/code MPLCONFIGDIR=$D/work/mpl
cd $D/code
R=$D/b/chain.rc
ALL=$(grep -o '"all_actions":[0-9]*' $D/out/counts.json | cut -d: -f2)
F50=$(grep -o '"first50_actions":[0-9]*' $D/out/counts.json | cut -d: -f2)
gpu0_free() {
  n=$(nvidia-smi --query-compute-apps=gpu_bus_id --format=csv,noheader | grep -c 00000000:02:00.0)
  [ "$n" -eq 0 ] || { echo "seed $1 STOP before $2: gpu0 has $n compute processes $(date -Iseconds)" >> $R; return 1; }
  return 0
}
elapsed_s() {
  grep 'Elapsed (wall clock)' $1 | awk '{t=$NF; n=split(t,a,":"); if (n==3) s=a[1]*3600+a[2]*60+a[3]; else s=a[1]*60+a[2]; printf "%.2f", s}'
}
ledger() {  # args: checkpoint, checkpoint sha, seed dir, windows option (may be empty), log/time prefix, timeout seconds
  timeout $6 /usr/bin/time -v -o $5.time $PY -B -m cl131.ledger --cache $B/formal_s20261007/cache_v2 --out $3/ledger \
    --unitraj-root $UR --bound-json $B/formal_s20261007/code/bound_seed2.json --checkpoint $1 --checkpoint-sha256 $2 \
    --device cuda:0 --matmul-precision highest --batch-size 1 --store xy30 $4 < /dev/null > $5.log 2>&1
}
echo "chain start $(date -Iseconds) all_actions=$ALL first50_actions=$F50" >> $R
for spec in "20261007 epoch=100-b32f9d9371c094e85.ckpt e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645" \
            "20261006 epoch=100-b067089d59cd14d7d.ckpt 84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70" \
            "20261008 epoch=100-b64f61b32ff894cdf.ckpt 2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381"; do
  set -- $spec
  s=$1; ck=$B/formal_s$s/ckpt/$2; cs=$3; S=$D/b/s$s
  if [ "$s" != 20261007 ]; then
    test -e $S && { echo "seed $s STOP: $S exists" >> $R; break; }
    mkdir -p $S/out
    gpu0_free $s speed || break
    echo "seed $s speed50 start $(date -Iseconds)" >> $R
    ledger $ck $cs $S "--windows $D/out/first50.txt" $S/out/speed50 7200
    rc=$?; echo "seed $s speed50 rc=$rc end $(date -Iseconds)" >> $R
    [ $rc -eq 0 ] || break
  fi
  el=$(elapsed_s $S/out/speed50.time)
  ex=$(awk -v e=$el -v a=$ALL -v f=$F50 'BEGIN{printf "%.0f", e*a/f}')
  echo "seed $s speed50_elapsed_s=$el extrapolated_full_s=$ex gate_s=21600" >> $R
  [ "$ex" -le 21600 ] || { echo "seed $s STOP: extrapolation above 6 h" >> $R; break; }
  lim=$(awk -v x=$ex 'BEGIN{l=int(1.5*x); if (l<3600) l=3600; print l}')
  gpu0_free $s full || break
  echo "seed $s full start $(date -Iseconds) limit_s=$lim" >> $R
  ledger $ck $cs $S "" $S/out/full $lim
  rc=$?; echo "seed $s full rc=$rc end $(date -Iseconds)" >> $R
  [ $rc -eq 0 ] || break
  echo "seed $s compare start $(date -Iseconds)" >> $R
  timeout 3600 /usr/bin/time -v -o $S/out/compare.time $PY -B cl715_b_compare.py --formal $B/formal_s$s/ledger --new $S/ledger \
    --out-dir $S/compare < /dev/null > $S/out/compare.log 2>&1
  rc=$?; echo "seed $s compare rc=$rc end $(date -Iseconds)" >> $R
  [ $rc -eq 0 ] || break
done
echo "DONE $(date -Iseconds)" >> $R
RUN
sha256sum $D/b/run_b.sh
nohup setsid sh $D/b/run_b.sh < /dev/null > $D/b/chain_wrapper.log 2>&1 &
echo "launched pid $!"
sleep 45
cat $D/b/chain.rc
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
echo "=== end"
