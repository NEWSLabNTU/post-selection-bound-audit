nvidia-smi
R=/tmp3/thsxw_wf/pilot2
cat > $R/code/run_2a.sh <<'EOS'
set -u
R=/tmp3/thsxw_wf/pilot2; V=/home/thsxw/cl464/venv310/bin
P=train-s02-batch-0001-wayformer-full-a2; D=/tmp3/thsxw_wf/repack/lzf
export PYTHONDONTWRITEBYTECODE=1 PYTHONBREAKPOINT=0 CUBLAS_WORKSPACE_CONFIG=:4096:8
mon() { while [ ! -f $R/stop_mon_$1 ]; do { date -Iseconds; uptime; top -b -n 1 -w 200 | head -20; } >> $R/monitor_$1.log; sleep 30; done; }
run() { tag=$1; dev=$2; smi=$3; prec=$4; bs=$5; wk=$6; seed=$7
  echo "=== $tag start $(date -Iseconds)"; uptime
  used=$(nvidia-smi -i $smi --query-gpu=memory.used --format=csv,noheader,nounits | tr -d ' ')
  if [ "$used" -gt 200 ]; then echo "SKIP $tag: GPU $smi memory.used=$used MiB"; return; fi
  fincore $D/$P/0.h5 | tail -1
  CUDA_VISIBLE_DEVICES=$dev $V/python -B $R/code/pilot_wf2.py --unitraj-root /home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch \
    --data-root $D --dataset $P --h5-from /mnt/disk1/thsxw/cl447_wayformer_h5/h5/$P --out $R/run_$tag --steps 300 --tag $tag \
    --smi-gpu $smi --seed $seed --precision $prec --batch $bs --workers $wk
  echo "=== $tag end rc=$? $(date -Iseconds)"; }
mon 2a & 
run ${1:-C1_bf16_b128_w8} GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe 1 bf16-mixed 128 8 1
run ${2:-C2_bf16_b256_w8} GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe 1 bf16-mixed 256 8 1
touch $R/stop_mon_2a
echo ALL_DONE_2A
EOS
cd $R && nohup setsid bash $R/code/run_2a.sh > $R/run_2a.log 2>&1 < /dev/null &
echo launched
