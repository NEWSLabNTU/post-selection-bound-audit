nvidia-smi
R=/tmp3/thsxw_wf/pilot2
cat > $R/code/run_dual.sh <<'EOS'
set -u
R=/tmp3/thsxw_wf/pilot2; V=/home/thsxw/cl464/venv310/bin
P=train-s02-batch-0001-wayformer-full-a2; D=/tmp3/thsxw_wf/repack/lzf
export PYTHONDONTWRITEBYTECODE=1 PYTHONBREAKPOINT=0 CUBLAS_WORKSPACE_CONFIG=:4096:8
nvidia-smi --query-gpu=index,memory.used --format=csv
fincore $D/$P/0.h5 | tail -1
( while [ ! -f $R/stop_mon_dual ]; do { date -Iseconds; uptime; top -b -n 1 -w 200 | head -20; } >> $R/monitor_dual.log; sleep 30; done ) &
one() { tag=$1; dev=$2; smi=$3; seed=$4
  CUDA_VISIBLE_DEVICES=$dev $V/python -B $R/code/pilot_wf2.py --unitraj-root /home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch \
    --data-root $D --dataset $P --h5-from /mnt/disk1/thsxw/cl447_wayformer_h5/h5/$P --out $R/run_$tag --steps 300 --tag $tag \
    --smi-gpu $smi --seed $seed --precision 32-true --batch 128 --workers 4 > $R/run_$tag.log 2>&1
  echo "=== $tag end rc=$? $(date -Iseconds)"; }
echo "=== dual start $(date -Iseconds)"
one D1_fp32_b128_w4_gpu1_s1 GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe 1 1 &
one D2_fp32_b128_w4_mig_s2 MIG-1f985427-c4d5-5325-8248-9d6294931ce8 0 2 &
wait %2 %3 2>/dev/null; wait $(jobs -p | tail -n +2) 2>/dev/null
touch $R/stop_mon_dual
echo ALL_DONE_DUAL
EOS
cd $R && nohup setsid bash $R/code/run_dual.sh > $R/run_dual.log 2>&1 < /dev/null &
echo launched
