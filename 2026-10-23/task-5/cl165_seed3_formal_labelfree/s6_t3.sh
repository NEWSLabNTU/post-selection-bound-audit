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
E=$C/t3; cd $E
test -e $E/cl165_t3_summary.json && { echo "STOP: t3 output exists"; exit 3; }
sha256sum cl143_t3.py $CACHE/HEADER.json $C/code/THROUGHPUT_7bT_WINDOWS.csv $CK
[ "$(sha256sum cl143_t3.py | cut -c1-64)" = ed438257bdbadf01a1c926c0e1e4b6041cffa6b7026c3129db0205782025bb85 ] || { echo "STOP: t3 script"; exit 4; }
[ "$(sha256sum $CACHE/HEADER.json | cut -c1-8)" = b3beef9b ] || { echo "STOP: cache header"; exit 4; }
[ "$(sha256sum $C/code/THROUGHPUT_7bT_WINDOWS.csv | cut -c1-8)" = 01b3d9c8 ] || { echo "STOP: list"; exit 4; }
/usr/bin/time -v -o $E/run.time env PYTHONPATH=$E:$C/code $PY -B cl143_t3.py --cache $CACHE --list-csv $C/code/THROUGHPUT_7bT_WINDOWS.csv --out-prefix $E/cl165_t3 --unitraj-root $UR --bound-json $C/code/bound_seed2.json --checkpoint $CK --checkpoint-sha256 $CS --device cuda:0 < /dev/null 2>&1 | grep -v -E "UserWarning|attn_layers.append" | tail -4
echo "rc=${PIPESTATUS[0]}"; grep -E "Elapsed|Maximum resident|Exit status" $E/run.time
sha256sum $E/cl165_t3_summary.json $E/cl165_t3_per_input.csv 2>/dev/null; wc -l < $E/cl165_t3_per_input.csv 2>/dev/null
cat $E/cl165_t3_summary.json
echo "== GPU processes after"; nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
echo === end
