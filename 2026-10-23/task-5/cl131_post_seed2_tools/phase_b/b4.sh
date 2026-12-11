date -Iseconds
nvidia-smi
pick=$(nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | sort -t, -k2 -n -r | head -1)
gi=$(echo $pick | cut -d, -f1 | tr -d ' '); gf=$(echo $pick | cut -d, -f2 | tr -d ' ')
echo "picked_gpu=$gi free_mib=$gf"
[ "$gf" -ge 8192 ] || { echo "STOP: no GPU with >= 8 GiB free"; exit 5; }
export CUDA_VISIBLE_DEVICES=$gi CUBLAS_WORKSPACE_CONFIG=:4096:8
C=/home/thsxw/cl131; PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
CK=$C/ckpt/epoch=048-b32f9d9371c094e85.ckpt; CS=58d964f49dfe18e341c3e726fbad50b097d5a3757ef0a8299611b9065f3cdf04
cd $C/code; mkdir -p $C/out
COMMON="--unitraj-root $UR --bound-json bound_seed2.json --checkpoint $CK --checkpoint-sha256 $CS --device cuda:0"
for pr in highest medium; do
  $PY -B -m cl131.invariants --cache $C/cache_probe --out $C/out/inv_$pr.json $COMMON --matmul-precision $pr --windows probe_windows_h5.txt < /dev/null 2>&1 | tail -3
  echo "inv_$pr rc=${PIPESTATUS[0]}"
done
$PY -B s0_precision_diff.py $C/cache_probe bound_seed2.json $UR $CK $CS probe_windows_h5.txt $C/out/s0_precision_diff.json < /dev/null 2>&1 | tail -3
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
echo === end
