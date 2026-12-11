#!/usr/bin/env bash
# CL471 supplement 03 test on 142.  Writes only /tmp3/thsxw_wf/ddptest and /home/thsxw/wf_train/{configs,logs}.
set -u
W=/home/thsxw/wf_train; V=/home/thsxw/cl464/venv310/bin/python; E2=$W/entry_v2; T=/tmp3/thsxw_wf/ddptest
G1=GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe; G0=MIG-1f985427-c4d5-5325-8248-9d6294931ce8
IDX=$W/frozen/gate_indices_0001_all.json; EXC=$W/configs/approved_env_exceptions_142.json
mkdir -p $T
export PYTHONDONTWRITEBYTECODE=1
idle() {  # both cards: <= 1024 MiB used and no compute process of anyone
  while true; do
    u=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | awk '$1>1024' | wc -l)
    a=$(nvidia-smi --query-compute-apps=pid --format=csv,noheader | grep -c . )
    [ "$u" = 0 ] && [ "$a" = 0 ] && return 0
    echo "$(date -Iseconds) cards busy (over1GiB=$u apps=$a), waiting 10 min"; sleep 600
  done; }
sampler() { while [ ! -f $T/stop_sampler_$1 ]; do nvidia-smi --query-gpu=timestamp,index,memory.used,utilization.gpu --format=csv,noheader,nounits >> $T/smi_$1.csv; sleep 2; done; }
cfg() { $V -B $W/tools/make_config.py gate $W/configs/$1.json run_identity=$2 seed=$3 device=$4 bus=$5 pin=1 frozen_tag=g0001 out_root=$T indices=$IDX exceptions=$EXC entry_dir=$E2 num_nodes=$6 | tail -1; }
run1() {  # tag seed  (single process on GPU 1)
  cfg $1 $1 $2 $G1 00000001:01:00.0 1
  C=$W/configs/$1.json; S=$(sha256sum $C | cut -c1-64)
  idle; sampler $1 & s=$(date +%s)
  (cd $E2 && /usr/bin/python3 -B -I -S entry_launcher.py --config $C --config-sha256 $S --mode segment > $W/logs/$1.out 2> $W/logs/$1.err); echo "$1 rc=$? secs=$(( $(date +%s)-s ))"
  touch $T/stop_sampler_$1; tail -c 400 $W/logs/$1.out; echo; }
echo "=== DDP test start $(date -Iseconds)"; uptime
# A: single-card baseline, seed 20261006
run1 ddpt_single_s20261006 20261006
# B: two processes, one card each, global batch 128 (64 per rank), seed 20261006
RID=$($V -c "import uuid;print(uuid.uuid4().hex)")
cfg ddpt_ddp_rank0 ddpt_ddp_s20261006 20261006 $G1 00000001:01:00.0 2
cfg ddpt_ddp_rank1 ddpt_ddp_s20261006 20261006 $G0 00000000:01:00.0 2
idle; sampler ddp & s=$(date +%s)
for r in 0 1; do
  C=$W/configs/ddpt_ddp_rank$r.json; S=$(sha256sum $C | cut -c1-64)
  (cd $E2 && CL471_RUN_ID=$RID NODE_RANK=$r LOCAL_RANK=0 WORLD_SIZE=2 MASTER_ADDR=127.0.0.1 MASTER_PORT=29571 NCCL_DEBUG=INFO \
     /usr/bin/python3 -B -I -S entry_launcher.py --config $C --config-sha256 $S --mode segment > $W/logs/ddpt_ddp_rank$r.out 2> $W/logs/ddpt_ddp_rank$r.err) &
  echo "rank $r launched pid $!"
done
wait $(jobs -p | tail -n 2); echo "ddp both ranks exited secs=$(( $(date +%s)-s ))"
touch $T/stop_sampler_ddp
for r in 0 1; do echo "--- rank $r"; tail -c 400 $W/logs/ddpt_ddp_rank$r.out; echo; done
# C: single-card equivalence recheck on entry_v2 (seed 1 vs 54fa0987...)
run1 ddpt_gate1_v2_s1 1
R=$(ls -d $T/ddpt_gate1_v2_s1/runs/*/ | head -1)
$V -B $W/tools/compare_gate.py ${R}pilot_last.ckpt $T/ddpt_gate1_v2_s1/compare /tmp3/thsxw_wf/pilot3/run_F1_fp32_w8_nodet/pilot_last.ckpt | grep -o '"resaved_sha256": "[0-9a-f]*"\|"byte_identical": [a-z]*\|"all_keys_equal": [a-z]*'
# D: single-process load + forward of the two-process checkpoint
R=$(ls -d $T/ddpt_ddp_s20261006/runs/*/ | head -1)
CUDA_VISIBLE_DEVICES=$G1 timeout 900 $V -B $W/tools/ckpt_forward.py ${R}pilot_last.ckpt 2>&1 | grep -E 'FORWARD|Error|error' | tail -3
# metrics
for t in ddpt_single_s20261006 ddpt_ddp_s20261006; do $V -B $W/tools/ddp_metrics.py $T/$t $t; done
echo "--- NCCL transport lines"; grep -hE "NCCL INFO (Channel|Connected|via|Using network|comm |Bootstrap|NET/|P2P|SHM|NVLS|Init COMPLETE)" $W/logs/ddpt_ddp_rank0.err | head -30
echo "--- error lines"; grep -hiE "error|warn|timeout|hang" $W/logs/ddpt_ddp_rank0.err $W/logs/ddpt_ddp_rank1.err | grep -v "NCCL INFO" | head -20
echo "=== DDP test end $(date -Iseconds)"
