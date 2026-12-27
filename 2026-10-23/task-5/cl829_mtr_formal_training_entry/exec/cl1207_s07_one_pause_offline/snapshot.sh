nvidia-smi
set -eu
date -Is
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name --format=csv
for pid in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do
  if [ -d "/proc/$pid" ]; then ps -p "$pid" -o user,pid,comm; fi
done
cd /tmp3/thsxw_mtr_formal
cat control/cl829-mtr-nuplan-s20261008/runner-cl829-mtr-nuplan-s20261008-a0001/terminal.json
ls -d control/cl829-mtr-nuplan-s20261008/runner-* runs/cl829-mtr-nuplan-s20261008-*
if [ -d /proc/2406577 ]; then ps -p 2406577 -o pid,etime,args; fi
tail -3 mtr0708_chain/state_07/chain.log
for p in mtr0708_chain/state_07/launch_called control/cl829-mtr-nuplan-s20261007/runner-* runs/cl829-mtr-nuplan-s20261007-*; do
 if [ -e "$p" ]; then echo "START $p"; fi
done
tail -1 /tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1/runs/f41ce3af9768476eb73998c11e868ab3/timing_rank0.jsonl