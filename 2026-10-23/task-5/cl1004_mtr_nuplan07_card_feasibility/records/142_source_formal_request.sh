export LC_ALL=C
date -Is
root=/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002
d="$root/runs/bb2dada56e5546769cbf5c08950e2de9"
find "$root" -maxdepth 4 \( -iname '*truth*' -o -iname '*sealed*' -o -iname '*confirmation*' -o -iname '*judgement*' \) -prune -o -type f \( -iname '*stdout*' -o -iname '*stderr*' -o -iname '*gpu*.log' -o -iname '*telemetry*' -o -iname '*resource*' -o -iname '*timing*' -o -name run_end_record.json -o -name RUN_LINEAGE.jsonl \) -printf '%p %s\n' | head -60
python3 -B - "$d" <<'PY'
import sys, json, pathlib, collections
d=pathlib.Path(sys.argv[1]); a=json.loads((d/'run_end_record.json').read_text())
print('TERMINAL_KEYS',list(a))
p=d/'timing_rank0.jsonl'
if p.is_file():
 seen=collections.Counter()
 for line in p.open():
  try: x=json.loads(line)
  except ValueError: continue
  seen.update(x.keys())
 print('TIMING_LOG_KEYS',dict(seen))
 for name in sorted(d.glob('*.json')):
  if name.name in ('run_start.json','run_end_record.json','resource_snapshot.json','training_summary.json'):
   y=json.loads(name.read_text()); print('SUMMARY_KEYS',name.name,sorted(y))
PY
date -Is
