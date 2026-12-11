nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total,utilization.gpu --format=csv,noheader
date -Iseconds
D=@@DDIR@@; W=@@WD@@
ps -o pid,etime,stat,cmd -u thsxw | grep -F "$D" | grep -v grep | cut -c1-160
SL=$(find "$W" -name step_log_rank0.jsonl 2>/dev/null | head -1); TL=$(find "$W" -name timing_rank0.jsonl 2>/dev/null | head -1)
echo "step_rows=$( [ -n "$SL" ] && wc -l < "$SL" || echo 0) timing_rows=$( [ -n "$TL" ] && wc -l < "$TL" || echo 0)"
python3 - "$D/job/job.out" "$TL" <<'PYS'
import json, sys, statistics
peak = None; gates = {}; ev = []
for line in open(sys.argv[1], errors='replace'):
    try: r = json.loads(line)
    except ValueError: continue
    s = r.get('section'); ev.append(s)
    if s == 'gpu_sample' and r.get('state') == 'read' and isinstance(r.get('used_mib'), int): peak = r['used_mib'] if peak is None else max(peak, r['used_mib'])
    if s == 'gpu_gate': gates[r.get('state')] = gates.get(r.get('state'), 0) + 1
print('gates', gates, 'peak_used_mib', peak, 'last_sections', ev[-6:])
if sys.argv[2]:
    rows = [json.loads(l) for l in open(sys.argv[2])]
    st = [r.get('before_batch_s', 0) + r.get('batch_s', 0) for r in rows]
    if st: print('steps', len(st), 'median_s', round(statistics.median(st), 4), 'median_after_20', round(statistics.median(st[20:]), 4) if len(st) > 25 else None)
PYS
tail -c 1500 "$D/job/job.err"; [ -e "$D/job/terminal.json" ] && head -c 800 "$D/job/terminal.json"; echo
