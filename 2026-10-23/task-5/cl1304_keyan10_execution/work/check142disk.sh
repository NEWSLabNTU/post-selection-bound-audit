date -Is
df -B1 /home /tmp3
df -i /home /tmp3
nvidia-smi --query-gpu=index,uuid,name,memory.free,memory.used,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
free -b
nvidia-smi -L
R=/tmp3/thsxw_mtr_formal
cd "$R/runs/cl829-mtr-nuplan-s20261007-a0001/runs" || exit 1
for f in */timing_rank0.jsonl; do echo "$f"; wc -l "$f"; grep -E '"batch_idx"[ :]+0[,}]' "$f" | tail -8 | grep -Eo '"(epoch|batch_idx|end_s)"[ :]+[.0-9]+'; tail -1 "$f" | grep -Eo '"(epoch|batch_idx|end_s)"[ :]+[.0-9]+'; done
ls -lt "$R/control/cl829-mtr-nuplan-s20261007" | head -13
for s in 07 08;do echo "WATCH $s"; if test -f "$R/mtr0708_resume/state_$s/watch.log"; then tail -2 "$R/mtr0708_resume/state_$s/watch.log" |cut -c1-220;fi
if test -f "$R/mtr0708_resume/state_$s/WATCH_DONE.json";then head -c 236 "$R/mtr0708_resume/state_$s/WATCH_DONE.json";fi;done
cd /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261007-a0001 || exit 1
ls -lt checkpoints |head -9
grep -n 'checkpoint_complete' RUN_LINEAGE.jsonl |tail -2 | cut -c1-432
tail -n 1 runs/*/timing_rank0.jsonl|grep -Eo '"(epoch|batch_idx|end_s)"[ :]+[.0-9]+'
date -Is
