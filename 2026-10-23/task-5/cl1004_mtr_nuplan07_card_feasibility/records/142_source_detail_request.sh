export LC_ALL=C
date -Is
hostname; uname -m; nvidia-smi -L
timeout 30 du -sb -- /tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-00[0-2][0-9]
d=/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9
for f in run_end_record.json timing_rank0.jsonl RUN_LINEAGE.jsonl; do
 test ! -f "$d/$f" || stat -c '%n %s %y' "$d/$f"
done
python3 -B - "$d" <<'PY'
import sys, json, pathlib, re
d=pathlib.Path(sys.argv[1]);a=json.loads((d/'run_end_record.json').read_text())
print('TERMINAL', {k:v for k,v in a.items() if k in ('terminal_state','completed_epochs','elapsed_s','global_step','exit_code') or ('memory' in k and not isinstance(v,dict))})
for name in ('timing_rank0.jsonl','RUN_LINEAGE.jsonl'):
 p=d/name
 if not p.is_file(): continue
 best={}
 for line in p.open():
  try: x=json.loads(line)
  except ValueError: continue
  for k,v in x.items():
   if re.search(r'mem|all[oa]c|reserv|mib|gpu',k,re.I) and isinstance(v,(int,float)) and not isinstance(v,bool):
    best[k]=max(best.get(k,-1),v)
 print('LOG_TOP_LEVEL_MEMORY_MAX',name,best)
PY
date -Is
