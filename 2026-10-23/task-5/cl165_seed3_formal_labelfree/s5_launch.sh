nvidia-smi
date -Iseconds
APPS=$(nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader)
pick=""; best=-1; bestfree=-1
while IFS=, read gi gbus gfree; do
  gi=$(echo $gi|tr -d ' '); gbus=$(echo $gbus|tr -d ' '); gfree=$(echo $gfree|tr -d ' ')
  n=$(echo "$APPS" | grep -c "$gbus"); mem=$(echo "$APPS" | grep "$gbus" | awk -F', ' '{gsub(/ MiB/,"",$3); s+=$3} END{print s+0}')
  echo "gpu$gi bus=$gbus free_mib=$gfree other_procs=$n other_mem_mib=$mem"
  # rank: empty cards first, then free memory; tie -> higher index (GPU1, as seed 2)
  score=$(( (n==0 ? 1000000 : 0) + gfree ))
  if [ $score -ge $best ]; then best=$score; pick=$gi; bestfree=$gfree; pickbus=$gbus; pickn=$n; pickmem=$mem; fi
done <<< "$(nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits)"
echo "PICKED gpu=$pick bus=$pickbus free_mib=$bestfree other_procs=$pickn other_mem_mib=$pickmem"
[ "$bestfree" -ge 8192 ] || { echo "STOP: no card satisfies the rule (>= 8 GiB free)"; exit 5; }
echo "== other processes on picked card"; echo "$APPS" | grep "$pickbus" | while IFS=, read b p m; do echo "pid=$p mem=$m user=$(ps -o user= -p $p) cmd=$(ps -o args= -p $p | cut -c1-120)"; done; echo "== end other"
export CUDA_VISIBLE_DEVICES=$pick CUBLAS_WORKSPACE_CONFIG=:4096:8
C=/home/thsxw/cl131/formal_s20261008; S2=/home/thsxw/cl131/formal_s20261007
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
CK=$C/ckpt/epoch=100-b64f61b32ff894cdf.ckpt; CS=2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381
CACHE=$S2/cache_v2
export PYTHONPATH=$C/code MPLCONFIGDIR=$C/work/mpl
cd $C/code; mkdir -p $C/out
MOD="--unitraj-root $UR --bound-json bound_seed2.json --checkpoint $CK --checkpoint-sha256 $CS --device cuda:0"
df -B1 /home
test -e $C/ledger && { echo "STOP: ledger exists"; exit 3; }
cat > $C/ledger_run.sh <<RUN
export CUDA_VISIBLE_DEVICES=$pick CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH=$C/code MPLCONFIGDIR=$C/work/mpl
cd $C/code
for run in 1 2; do
  /usr/bin/time -v -o $C/out/s5_ledger_run\$run.time $PY -B -m cl131.ledger --cache $CACHE --out $C/ledger $MOD --matmul-precision highest --batch-size 128 --store full < /dev/null > $C/out/s5_ledger_run\$run.log 2>&1
  echo "run\$run rc=\$?" >> $C/out/s5_ledger.rc
done
RUN
sha256sum $C/ledger_run.sh; cat $C/ledger_run.sh
nohup setsid sh $C/ledger_run.sh < /dev/null > $C/out/s5_ledger_wrapper.log 2>&1 &
echo $! > $C/out/s5_ledger.pid
sleep 40; cat $C/out/s5_ledger.rc 2>/dev/null; grep -v -E "UserWarning|attn_layers" $C/out/s5_ledger_run1.log | tail -3; nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
echo === end
