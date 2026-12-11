nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 wait: bounded (at most __MAXMIN__ min); returns when __UNTIL__.rc or a STOP/YIELD record exists. Read-only.
T=/home/thsxw/cl131/cl308_womd_noise_w1; S=$T/work/status
for i in $(seq 1 __MAXMIN__); do
  if [ -e "$S/__UNTIL__.rc" ] || ls "$S"/STOP* >/dev/null 2>&1 || [ -e "$S/YIELD" ]; then break; fi
  sleep 60
done
date -Ins; cat /proc/loadavg
cat "$S/stages.log"; ls "$S"
tail -n 3 "$S/monitor.jsonl" 2>/dev/null | cut -c1-600
for f in "$T"/work/logs/*.log; do echo "== $f"; tail -n 4 "$f" | cut -c1-400; done
python3 - <<'PY'
import json, glob, os
for p in sorted(glob.glob('/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/GATE_*.json')):
    d = json.load(open(p))
    keep = {k: d.get(k) for k in ('gate', 'passed', 'seconds', 'failures', 'totals', 'per_seed', 'counts',
                                  'lexical_vs_stored_index', 'identity_map_sha256', 'status', 'max_abs_traj_xy30_m',
                                  'top1_diff', 'T1D', 'max_abs_probs', 'argmax_traj', 'investigation',
                                  'rows_ok', 'aligned_ok', 'zero_count_ok', 'n2_kinds_ok', 'fixtures_passed', 'real_passed')
            if k in d}
    print('###', os.path.basename(p), os.path.getsize(p))
    print(json.dumps(keep, sort_keys=True, default=str)[:3000])
    if d.get('fail_samples'):
        print('fail_samples', json.dumps(d['fail_samples'][:5])[:1500])
PY
sha256sum "$T"/work/gates/*.json "$T"/work/gates/*.jsonl 2>/dev/null
df -B1 /home | tail -1
echo === end
