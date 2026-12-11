#!/usr/bin/env bash
# CL471 supp03 retest: the same two-process run with an NCCL transport setting for MIG (no peer access), then a back-to-back single baseline.
set -u
W=/home/thsxw/wf_train; V=/home/thsxw/cl464/venv310/bin/python; E2=$W/entry_v2; T=/tmp3/thsxw_wf/ddptest
G1=GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe; G0=MIG-1f985427-c4d5-5325-8248-9d6294931ce8
IDX=$W/frozen/gate_indices_0001_all.json; EXC=$W/configs/approved_env_exceptions_142.json
export PYTHONDONTWRITEBYTECODE=1
idle() { while true; do u=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | awk '$1>1024' | wc -l); a=$(nvidia-smi --query-compute-apps=pid --format=csv,noheader | grep -c .); [ "$u" = 0 ] && [ "$a" = 0 ] && return 0; echo "$(date -Iseconds) busy, wait 10 min"; sleep 600; done; }
sampler() { while [ ! -f $T/stop_sampler_$1 ]; do nvidia-smi --query-gpu=timestamp,index,memory.used,utilization.gpu --format=csv,noheader,nounits >> $T/smi_$1.csv; sleep 2; done; }
cfg() { $V -B $W/tools/make_config.py gate $W/configs/$1.json run_identity=$2 seed=$3 device=$4 bus=$5 pin=1 frozen_tag=g0001 out_root=$T indices=$IDX exceptions=$EXC entry_dir=$E2 num_nodes=$6 | tail -1; }
ddp() {  # tag nccl_env_assignments
  tag=$1; shift
  RID=$($V -c "import uuid;print(uuid.uuid4().hex)")
  cfg ${tag}_rank0 $tag 20261006 $G1 00000001:01:00.0 2; cfg ${tag}_rank1 $tag 20261006 $G0 00000000:01:00.0 2
  idle; sampler $tag & s=$(date +%s)
  for r in 0 1; do
    C=$W/configs/${tag}_rank$r.json; S=$(sha256sum $C | cut -c1-64)
    (cd $E2 && env "$@" CL471_RUN_ID=$RID NODE_RANK=$r LOCAL_RANK=0 WORLD_SIZE=2 MASTER_ADDR=127.0.0.1 MASTER_PORT=29572 NCCL_DEBUG=INFO \
       /usr/bin/python3 -B -I -S entry_launcher.py --config $C --config-sha256 $S --mode segment > $W/logs/${tag}_rank$r.out 2> $W/logs/${tag}_rank$r.err) &
  done
  wait $(jobs -p | tail -n 2); echo "$tag ranks exited secs=$(( $(date +%s)-s )) env: $*"
  touch $T/stop_sampler_$tag
  for r in 0 1; do echo "--- $tag rank $r"; grep -a '^{' $W/logs/${tag}_rank$r.out | tail -1 | cut -c1-400; done
  grep -q '"status": "finished"' $W/logs/${tag}_rank0.out; }
echo "=== retest start $(date -Iseconds)"; uptime
if ddp ddpt_ddp2_s20261006 NCCL_SHM_USE_CUDA_MEMCPY=1; then OK=ddpt_ddp2_s20261006
elif ddp ddpt_ddp3_s20261006 NCCL_SHM_DISABLE=1; then OK=ddpt_ddp3_s20261006
else OK=; fi
echo "working ddp run: ${OK:-none}"
# back-to-back single baseline
cfg ddpt_single2_s20261006 ddpt_single2_s20261006 20261006 $G1 00000001:01:00.0 1
C=$W/configs/ddpt_single2_s20261006.json; S=$(sha256sum $C | cut -c1-64)
idle; sampler ddpt_single2_s20261006 & s=$(date +%s)
(cd $E2 && /usr/bin/python3 -B -I -S entry_launcher.py --config $C --config-sha256 $S --mode segment > $W/logs/ddpt_single2_s20261006.out 2> $W/logs/ddpt_single2_s20261006.err); echo "single2 rc=$? secs=$(( $(date +%s)-s ))"
touch $T/stop_sampler_ddpt_single2_s20261006
if [ -n "$OK" ]; then
  R=$(ls -d $T/$OK/runs/*/ | head -1)
  CUDA_VISIBLE_DEVICES=$G1 timeout 900 $V -B $W/tools/ckpt_forward.py ${R}pilot_last.ckpt 2>&1 | grep -E 'FORWARD|Error' | tail -3
  $V -B $W/tools/ddp_metrics.py $T/$OK $OK
  echo "--- NCCL transport lines"; grep -ahE "NCCL INFO (Channel 0[0-3] |Using network|Init COMPLETE|NCCL_SHM|NCCL_P2P|ncclCommInitRankConfig)" $W/logs/${OK}_rank0.err $W/logs/${OK}_rank0.out | head -14
fi
$V -B $W/tools/ddp_metrics.py $T/ddpt_single2_s20261006 ddpt_single2_s20261006
echo "--- smi peaks (MiB) per index"; for f in $T/smi_*.csv; do echo "$f $(awk -F', ' '{if($3>m[$2])m[$2]=$3} END{for(i in m) printf "gpu%s=%s ", i, m[i]}' $f)"; done
echo "=== retest end $(date -Iseconds)"
