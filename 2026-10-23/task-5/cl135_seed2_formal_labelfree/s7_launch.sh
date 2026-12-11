set -u
nvidia-smi
date -Iseconds
row=$(nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits | awk -F', ' '$1==1')
bus=$(echo "$row" | cut -d, -f2 | tr -d ' '); free=$(echo "$row" | cut -d, -f3 | tr -d ' ')
echo "gpu1 bus=$bus free_mib=$free"
[ "$bus" = "00000000:04:00.0" ] || { echo "STOP: GPU1 bus differs"; exit 5; }
[ "$free" -ge 8192 ] || { echo "STOP: GPU1 free < 8 GiB"; exit 5; }
echo "== other processes on GPU1"; nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader | grep 00000000:04:00.0 | while IFS=, read b p m; do echo "pid=$p mem=$m user=$(ps -o user= -p $p) cmd=$(ps -o args= -p $p | cut -c1-120)"; done; echo "== end other"
export CUDA_VISIBLE_DEVICES=1 CUBLAS_WORKSPACE_CONFIG=:4096:8
C=/home/thsxw/cl131/formal_s20261007; PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
CK=$C/ckpt/epoch=100-b32f9d9371c094e85.ckpt; CS=e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645
export PYTHONPATH=$C/code MPLCONFIGDIR=$C/work/mpl
cd $C/code; mkdir -p $C/out
MOD="--unitraj-root $UR --bound-json bound_seed2.json --checkpoint $CK --checkpoint-sha256 $CS --device cuda:0"
df -B1 /home
test -e $C/ledger && { echo "STOP: ledger exists"; exit 3; }
cat > $C/ledger_run.sh <<RUN
export CUDA_VISIBLE_DEVICES=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH=$C/code MPLCONFIGDIR=$C/work/mpl
cd $C/code
for run in 1 2; do
  /usr/bin/time -v -o $C/out/s7_ledger_run\$run.time $PY -B -m cl131.ledger --cache $C/cache_v2 --out $C/ledger $MOD --matmul-precision highest --batch-size 128 --store full < /dev/null > $C/out/s7_ledger_run\$run.log 2>&1
  echo "run\$run rc=\$?" >> $C/out/s7_ledger.rc
done
RUN
sha256sum $C/ledger_run.sh; cat $C/ledger_run.sh | head -6
nohup setsid sh $C/ledger_run.sh < /dev/null > $C/out/s7_ledger_wrapper.log 2>&1 &
echo $! > $C/out/s7_ledger.pid
sleep 30; cat $C/out/s7_ledger.rc 2>/dev/null; tail -2 $C/out/s7_ledger_run1.log; nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
echo === end
