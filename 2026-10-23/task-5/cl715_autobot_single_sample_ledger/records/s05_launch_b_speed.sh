# CL715 s05: B speed test, seed 20261007: the deployed ledger tool, same cache/checkpoint/precision/determinism/env as the formal
# ledger, only --batch-size 1 and --store xy30, on the first 50 cached windows (52,533 actions), into a NEW dir; detached, GPU0.
# Time limit 7200 s. Basis: the formal batch-128 ledger wrote 1,688,922 actions in 25:15 (REPORT_CL165 section 5); even at 30 ms
# per single-action forward the 52,533 actions take ~26 min; 7200 s is ~4.5x that.
nvidia-smi
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
grep -q '^DONE' $D/out/a.rc || { echo "STOP: A not finished"; exit 3; }
S=$D/b/s20261007
test -e $S && { echo "STOP: $S exists"; exit 3; }
n0=$(nvidia-smi --query-compute-apps=gpu_bus_id --format=csv,noheader | grep -c 00000000:02:00.0)
echo "gpu0 compute apps: $n0"
[ "$n0" -eq 0 ] || { echo "STOP: GPU0 has compute processes"; exit 5; }
df -B1 /home
mkdir -p $S/out
cat > $S/run_speed.sh <<'RUN'
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
S=$D/b/s20261007
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
export CUDA_VISIBLE_DEVICES=0 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH=$B/formal_s20261007/code MPLCONFIGDIR=$D/work/mpl
cd $D/code
echo "speed50 start $(date -Iseconds)" >> $S/out/b.rc
timeout 7200 /usr/bin/time -v -o $S/out/speed50.time $PY -B -m cl131.ledger --cache $B/formal_s20261007/cache_v2 --out $S/ledger \
  --unitraj-root $UR --bound-json $B/formal_s20261007/code/bound_seed2.json \
  --checkpoint $B/formal_s20261007/ckpt/epoch=100-b32f9d9371c094e85.ckpt \
  --checkpoint-sha256 e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645 \
  --device cuda:0 --matmul-precision highest --batch-size 1 --store xy30 --windows $D/out/first50.txt < /dev/null > $S/out/speed50.log 2>&1
echo "speed50 rc=$? end $(date -Iseconds)" >> $S/out/b.rc
RUN
sha256sum $S/run_speed.sh
nohup setsid sh $S/run_speed.sh < /dev/null > $S/out/speed_wrapper.log 2>&1 &
echo "launched pid $!"
sleep 45
cat $S/out/b.rc
grep -v -E 'UserWarning|attn_layers|warnings.warn' $S/out/speed50.log | tail -3 | cut -c1-200
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
echo "=== end"
