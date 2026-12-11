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
echo "== step3 T1/T2/T4 on all actions of the 100 windows (no forward)"
$PY -B cl135_steps.py check --cache $CACHE --windows THROUGHPUT_7bT_WINDOWS.txt --out $C/out/s3_check.json < /dev/null 2>&1 | tail -2; cat $C/out/s3_check.json
echo "== step3 T3/T5/permutation/batch flip (highest)"
$PY -B -m cl131.invariants --cache $CACHE --out $C/out/s3_invariants.json $MOD --matmul-precision highest --windows THROUGHPUT_7bT_WINDOWS.txt < /dev/null 2>&1 | grep -v UserWarning | grep -v temporal_attn | tail -3
echo "rc=${PIPESTATUS[0]}"
$PY -B - <<'PY'
import json
r=json.load(open('/home/thsxw/cl131/formal_s20261008/out/s3_invariants.json'))
def worst(items):
    return max(items, key=lambda x: x[1]) if items else None
t5=[(w,v['max_xy_m'],v['max_prob'],v['top1_same'],v['within_T5_tol'],v['bitwise']) for w,v in r['T5'].items()]
pm=[(w,x['max_xy_m'],x['max_prob'],x['top1_same']) for w,v in r['permutation'].items() if v.get('applicable') for x in v['results']]
fl=[(w,x['max_xy_m'],x['max_prob'],x['top1_same'],k) for w,v in r['batch_flip'].items() for k,x in v.items() if isinstance(x,dict)]
t3=[(w,v['max_xy_m'],v['bitwise']) for w,v in r['T3'].items() if v.get('applicable')]
print('T5 n',len(t5),'worst',worst(t5),'all_within',all(x[4] for x in t5),'all_bitwise',all(x[5] for x in t5),'max_prob',max(x[2] for x in t5))
print('PERM n',len(pm),'worst',worst(pm),'top1_changes',sum(not x[3] for x in pm),'pass',all(x[1]<=1e-3 and x[3] for x in pm))
print('FLIP n',len(fl),'worst',worst(fl),'top1_changes',sum(not x[3] for x in fl),'pass',all(x[1]<=1e-3 and x[3] for x in fl))
print('T3 n',len(t3),'all_bitwise',all(x[2] for x in t3),'worst',worst(t3))
PY
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
echo === end
