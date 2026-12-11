date -Is
nvidia-smi -L
nvidia-smi --query-gpu=index,name,memory.total --format=csv,noheader,nounits
for p in /tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-*; do
  if test -d "$p"; then timeout 30 du -sb -- "$p"; fi
done
d=/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9
stat "$d/run_end_record.json"
python3 -B -c 'import json,sys; x=json.load(open(sys.argv[1])); print({k:v for k,v in x.items() if k in ("terminal_status","terminal_state","completed_epochs","last_global_step","ended_at","finished_utc") or "memory" in k})' "$d/run_end_record.json"
find "$d" -maxdepth 1 -type f \( -name '*step*' -o -name '*event*' -o -name '*epoch*' -o -name '*memory*' \) -printf '%f\n'
date -Is
