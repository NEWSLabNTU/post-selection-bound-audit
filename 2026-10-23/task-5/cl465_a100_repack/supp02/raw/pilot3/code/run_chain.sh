set -u
R=/tmp3/thsxw_wf/pilot3; V=/home/thsxw/cl464/venv310/bin
U=/home/thsxw/cl464/src_patched/UniTraj_dea7c744_worker_patch
D=/tmp3/thsxw_wf/repack/lzf; H=/mnt/disk1/thsxw/cl447_wayformer_h5/h5
P1=train-s02-batch-0001-wayformer-full-a2; P2=train-s02-batch-0002-wayformer-full; P3=train-s02-batch-0003-wayformer-full
G1=GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe; G0=MIG-1f985427-c4d5-5325-8248-9d6294931ce8
export PYTHONDONTWRITEBYTECODE=1 PYTHONBREAKPOINT=0 CUBLAS_WORKSPACE_CONFIG=:4096:8
mon() { while [ ! -f $R/stop_mon_$1 ]; do { date -Iseconds; uptime; top -b -n 1 -w 200 | head -20; } >> $R/monitor_$1.log; sleep 30; done; }
pil() { tag=$1; dev=$2; smi=$3; seed=$4; prec=$5; det=$6; steps=$7; ds=$8
  used=$(nvidia-smi -i $smi --query-gpu=memory.used --format=csv,noheader,nounits | tr -d ' ')
  if [ "$used" -gt 200 ]; then echo "SKIP $tag: GPU $smi memory.used=$used MiB"; return; fi
  CUDA_VISIBLE_DEVICES=$dev $V/python -B $R/code/pilot_wf4.py --unitraj-root $U --data-root $D --dataset $ds --h5-from $H \
    --out $R/run_$tag --steps $steps --tag $tag --smi-gpu $smi --seed $seed --precision $prec --batch 128 --workers 8 --deterministic $det > $R/run_$tag.log 2>&1
  echo "=== $tag end rc=$? $(date -Iseconds)"; grep SUMMARY $R/run_$tag.log | cut -c1-1900; }
echo "=== chain start $(date -Iseconds)"
# F0: fp32 deterministic, 8 workers, GPU 1 (clean pair for F1)
mon single2 & pil F0_fp32_w8_det $G1 1 1 32-true on 300 $P1; touch $R/stop_mon_single2
# dual F1 (supp03 rule 3)
mon dual & echo "=== dual start $(date -Iseconds)"
pil DF1_gpu1_s1 $G1 1 1 32-true off 300 $P1 & pil DF1_mig_s2 $G0 0 2 32-true off 300 $P1 & wait $(jobs -p | tail -n 2)
touch $R/stop_mon_dual; echo "=== dual end $(date -Iseconds)"
# repack + verify 0002 and 0003 in parallel
rp() { p=$1; mkdir -p $D/$p; cp -p /tmp3/thsxw_wf/data/$p/file_list.pkl $D/$p/file_list.pkl
  $V/python -B /tmp3/thsxw_wf/tools/repack_h5.py /tmp3/thsxw_wf/data/$p/0.h5 $D/$p/0.h5 lzf > $R/repack_$p.log 2>&1; echo "repack $p rc=$?" >> $R/repack_$p.log
  $V/python -B /tmp3/thsxw_wf/tools/verify_repack.py /tmp3/thsxw_wf/data/$p/0.h5 $D/$p/0.h5 >> $R/repack_$p.log 2>&1; echo "verify $p rc=$?" >> $R/repack_$p.log
  sha256sum /tmp3/thsxw_wf/data/$p/0.h5 $D/$p/0.h5 /tmp3/thsxw_wf/data/$p/file_list.pkl $D/$p/file_list.pkl >> $R/repack_$p.log; }
echo "=== repack start $(date -Iseconds)"
rp $P2 & rp $P3 & wait $(jobs -p | tail -n 2)
echo "=== repack end $(date -Iseconds)"; grep -h "REPACK\|VERIFY\|rc=" $R/repack_*.log | cut -c1-600
if ! grep -q "verify $P2 rc=0" $R/repack_$P2.log || ! grep -q "verify $P3 rc=0" $R/repack_$P3.log; then echo "STOP: repack verification failed"; exit 3; fi
# long comparison on GPU 1, same data/seed/order, deterministic on, one after the other
pil L_fp32 $G1 1 1 32-true on 2000 $P1,$P2,$P3
pil L_bf16 $G1 1 1 bf16-mixed on 2000 $P1,$P2,$P3
echo ALL_DONE_CHAIN
