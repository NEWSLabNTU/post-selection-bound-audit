nvidia-smi
R=/tmp3/thsxw_wf/pilot
cat > $R/code/run_pilots.sh <<'EOS'
set -u
R=/tmp3/thsxw_wf/pilot
V=/home/thsxw/cl464/venv310/bin
P=train-s02-batch-0001-wayformer-full-a2
D=/tmp3/thsxw_wf/data
export PYTHONDONTWRITEBYTECODE=1 PYTHONBREAKPOINT=0 CUBLAS_WORKSPACE_CONFIG=:4096:8
run() { tag=$1; dev=$2; smi=$3
  echo "=== $tag start $(date -Iseconds)"
  nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
  used=$(nvidia-smi -i $smi --query-gpu=memory.used --format=csv,noheader,nounits | tr -d ' ')
  if [ "$used" -gt 200 ]; then echo "SKIP $tag: GPU $smi memory.used=$used MiB (not idle)"; return; fi
  fincore $D/$P/0.h5 2>&1 | tail -1
  CUDA_VISIBLE_DEVICES=$dev $V/python -B $R/code/pilot_wf.py --unitraj-root /home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch \
    --data-root $D --dataset $P --h5-from /mnt/disk1/thsxw/cl447_wayformer_h5/h5/$P --out $R/run_$tag --steps 300 --tag $tag --smi-gpu $smi --seed 1
  echo "=== $tag end rc=$? $(date -Iseconds)"
}
run gpu1_full GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe 1
run gpu0_mig MIG-1f985427-c4d5-5325-8248-9d6294931ce8 0
echo ALL_DONE
EOS
cd $R && nohup setsid bash $R/code/run_pilots.sh > $R/run_pilots.log 2>&1 < /dev/null &
echo launched
