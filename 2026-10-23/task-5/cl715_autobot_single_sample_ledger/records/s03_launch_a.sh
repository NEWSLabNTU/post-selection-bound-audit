# CL715 s03: launch A1-A3 for the three seeds, detached, on GPU0 only (step 1: GPU1 runs a training process; GPU0 had none).
# Time limit per seed: 1800 s. Basis: per seed <= 50 windows x 3 batches x 6 forwards + 50 + 2 ~= 952 forwards of <= 128 rows;
# the formal batch-128 ledger did ~13,200 such forwards in 25:15 (REPORT_CL165 section 5), ~0.11 s each, so ~2 min of forwards plus
# model load and 50 shard reads; 1800 s is ~10x that. On timeout the seed's rc is 124 and the run continues with the next seed.
nvidia-smi
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
test -e $D/out/a.rc && { echo "STOP: A already launched"; exit 3; }
n0=$(nvidia-smi --query-compute-apps=gpu_bus_id --format=csv,noheader | grep -c 00000000:02:00.0)
echo "gpu0 compute apps: $n0"
[ "$n0" -eq 0 ] || { echo "STOP: GPU0 has compute processes"; exit 5; }
cat > $D/run_a.sh <<'RUN'
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
export CUDA_VISIBLE_DEVICES=0 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH=$B/formal_s20261007/code MPLCONFIGDIR=$D/work/mpl
cd $D/code
for spec in "20261007 epoch=100-b32f9d9371c094e85.ckpt e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645" \
            "20261006 epoch=100-b067089d59cd14d7d.ckpt 84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70" \
            "20261008 epoch=100-b64f61b32ff894cdf.ckpt 2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381"; do
  set -- $spec
  s=$1; ck=$B/formal_s$s/ckpt/$2; cs=$3
  n0=$(nvidia-smi --query-compute-apps=gpu_bus_id --format=csv,noheader | grep -c 00000000:02:00.0)
  if [ "$n0" -ne 0 ]; then echo "seed $s STOP gpu0 has $n0 compute processes" >> $D/out/a.rc; break; fi
  echo "seed $s start $(date -Iseconds)" >> $D/out/a.rc
  timeout 1800 /usr/bin/time -v -o $D/out/a_s$s.time $PY -B cl715_a_checks.py --seed $s --cache $B/formal_s20261007/cache_v2 \
    --formal $B/formal_s$s/ledger --ckpt $ck --ckpt-sha $cs --unitraj-root $UR --bound-json $B/formal_s20261007/code/bound_seed2.json \
    --out $D/out/a_s$s.json < /dev/null > $D/out/a_s$s.log 2>&1
  echo "seed $s rc=$? end $(date -Iseconds)" >> $D/out/a.rc
done
echo "DONE $(date -Iseconds)" >> $D/out/a.rc
RUN
sha256sum $D/run_a.sh
nohup setsid sh $D/run_a.sh < /dev/null > $D/out/a_wrapper.log 2>&1 &
echo "launched pid $!"
sleep 45
cat $D/out/a.rc
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
echo "=== end"
