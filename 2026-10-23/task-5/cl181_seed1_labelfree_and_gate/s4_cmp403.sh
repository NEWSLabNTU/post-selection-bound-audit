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
C=/home/thsxw/cl131/formal_s20261006; S2=/home/thsxw/cl131/formal_s20261007
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
CK=$C/ckpt/epoch=100-b067089d59cd14d7d.ckpt; CS=84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70
CACHE=$S2/cache_v2
export PYTHONPATH=$C/code MPLCONFIGDIR=$C/work/mpl
cd $C/code; mkdir -p $C/out
MOD="--unitraj-root $UR --bound-json bound_seed2.json --checkpoint $CK --checkpoint-sha256 $CS --device cuda:0"
D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
stat -c '%s %Y %n' $D/h5_b1/0.h5 $D/data/h5/dev-v1-autobot-full/0.h5
$PY -B cl135_steps.py cmp403 --csv403 MAP_TIE_ORDER_403_RECORDS.csv --new-h5 $D/h5_b1/0.h5 --old-h5 $D/data/h5/dev-v1-autobot-full/0.h5 --out $C/out/s4_cmp403.json $MOD < /dev/null 2>&1 | grep -v UserWarning | grep -v temporal_attn | tail -2
echo "rc=${PIPESTATUS[0]}"
$PY -B - <<'PY'
import json
r=json.load(open('/home/thsxw/cl131/formal_s20261006/out/s4_cmp403.json'))['records']
w=max(r,key=lambda x:x['max_xy_m'])
print('n',len(r),'max_xy_m',w['max_xy_m'],'at',w['scenario_id'],w['center_objects_id'],'max_prob',max(x['max_prob'] for x in r),
      'top1_changes',sum(not x['top1_same'] for x in r),'over_tol',sum(not x['within_perm_tol'] for x in r),'bitwise',sum(x['bitwise'] for x in r),
      'map_inputs_differ',sum(not x['inputs_equal']['map_polylines'] for x in r),'agent_inputs_differ',sum(not (x['inputs_equal']['obj_trajs'] and x['inputs_equal']['obj_trajs_mask']) for x in r))
PY
date -Iseconds
echo === end
