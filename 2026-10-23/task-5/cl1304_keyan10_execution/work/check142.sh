date -Is
nvidia-smi --query-gpu=index,uuid,name,memory.free,memory.used,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
free -b
nvidia-smi -L
R=/tmp3/thsxw_mtr_formal
cd "$R/runs/cl829-mtr-nuplan-s20261007-a0001/runs" || exit 1
for f in */timing_rank0.jsonl; do echo "$f"; wc -l "$f"; grep -E '"batch_idx"[ :]+0[,}]' "$f" | tail -8 | grep -Eo '"(epoch|batch_idx|end_s)"[ :]+[.0-9]+'; tail -1 "$f" | grep -Eo '"(epoch|batch_idx|end_s)"[ :]+[.0-9]+'; done
ls -lt */checkpoints |head -10
ls -lt "$R/control/cl829-mtr-nuplan-s20261007" | head -13
for s in 07 08;do echo "WATCH $s"; if test -f "$R/mtr0708_resume/state_$s/watch.log"; then tail -2 "$R/mtr0708_resume/state_$s/watch.log" |cut -c1-220;fi
if test -f "$R/mtr0708_resume/state_$s/WATCH_DONE.json";then head -c 236 "$R/mtr0708_resume/state_$s/WATCH_DONE.json";fi;done
date -Is
