nvidia-smi
R=/tmp3/thsxw_wf/pilot3
cat > $R/code/run_single.sh <<'EOS'
set -u
R=/tmp3/thsxw_wf/pilot3; V=/home/thsxw/cl464/venv310/bin
U=/home/thsxw/cl464/src_patched/UniTraj_dea7c744_worker_patch
P=train-s02-batch-0001-wayformer-full-a2; D=/tmp3/thsxw_wf/repack/lzf
export PYTHONDONTWRITEBYTECODE=1 PYTHONBREAKPOINT=0 CUBLAS_WORKSPACE_CONFIG=:4096:8
( while [ ! -f $R/stop_mon_single ]; do { date -Iseconds; uptime; top -b -n 1 -w 200 | head -20; } >> $R/monitor_single.log; sleep 30; done ) &
run() { tag=$1; prec=$2; wk=$3; det=$4
  echo "=== $tag start $(date -Iseconds)"; uptime
  used=$(nvidia-smi -i 1 --query-gpu=memory.used --format=csv,noheader,nounits | tr -d ' ')
  if [ "$used" -gt 200 ]; then echo "SKIP $tag: GPU 1 memory.used=$used MiB"; return; fi
  CUDA_VISIBLE_DEVICES=GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe $V/python -B $R/code/pilot_wf3.py --unitraj-root $U \
    --data-root $D --dataset $P --h5-from /mnt/disk1/thsxw/cl447_wayformer_h5/h5/$P --out $R/run_$tag --steps 300 --tag $tag \
    --smi-gpu 1 --seed 1 --precision $prec --batch 128 --workers $wk --deterministic $det > $R/run_$tag.log 2>&1
  echo "=== $tag end rc=$? $(date -Iseconds)"; grep SUMMARY $R/run_$tag.log | cut -c1-1800; }
run B1_bf16_w8_det bf16-mixed 8 on
run B2_bf16_w8_nodet bf16-mixed 8 off
w=$(python3 -c "import json;print(json.load(open('$R/run_B2_bf16_w8_nodet/summary.json'))['mean_data_wait_s_after20'] or 0)" 2>/dev/null || echo 0)
echo "B2 mean data wait = $w"
if python3 -c "import sys; sys.exit(0 if float('$w') > 0.05 else 1)"; then run B2b_bf16_w12_nodet bf16-mixed 12 off; fi
run F1_fp32_w8_nodet 32-true 8 off
touch $R/stop_mon_single
echo ALL_DONE_SINGLE
EOS
cd $R && nohup setsid bash $R/code/run_single.sh > $R/run_single.log 2>&1 < /dev/null &
echo launched
