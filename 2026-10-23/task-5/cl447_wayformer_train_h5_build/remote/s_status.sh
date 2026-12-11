# CL447 status (read-only): wait up to WAIT s for a new BATCH_RECEIPT (or the driver to exit), then print summaries.
WAIT=${WAIT:-300}
S=/mnt/disk1/thsxw/cl447_wayformer_h5
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
before=$(ls $S/runtime/*/attempt-*/BATCH_RECEIPT.json 2>/dev/null | wc -l)
t=0
while [ $t -lt $WAIT ]; do
  now=$(ls $S/runtime/*/attempt-*/BATCH_RECEIPT.json 2>/dev/null | wc -l)
  alive=$(pgrep -f "cl447_wayformer_h5/code/wf_driver.py" | wc -l)
  [ "$now" -gt "$before" ] && break
  [ "$alive" -eq 0 ] && break
  sleep 15; t=$((t+15))
done
date -Iseconds; df -B1 /mnt/disk1 | tail -1; grep MemAvailable /proc/meminfo
echo "driver procs:"; pgrep -af "cl447_wayformer_h5/code/wf_driver.py" | cut -c1-200
echo "=== progress"; cat $S/runtime/progress.jsonl 2>/dev/null
echo "=== space ledger tail"; tail -3 $S/runtime/space_ledger.jsonl 2>/dev/null | cut -c1-600
echo "=== driver logs tail"; for f in $(ls -t $S/runtime/driver-*.stdout.log | head -2); do echo "--- $f"; tail -n ${TAILN:-12} $f | cut -c1-700; done
for f in $(ls -t $S/runtime/driver-*.stderr.log | head -2); do echo "--- $f ($(wc -c <$f) B)"; tail -5 $f | cut -c1-500; done
echo "=== products"; ls -la $S/h5/*/ 2>/dev/null | cut -c1-200 | tail -40
echo "=== receipts"
for r in $(ls -t $S/runtime/*/attempt-*/BATCH_RECEIPT.json 2>/dev/null | head -${NREC:-2}); do
  echo "--- $r"
  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I - "$r" <<'PYEOF'
import json, sys
r = json.load(open(sys.argv[1]))
keep = ('batch_id','gate','attempt','status','failure','verification_status','seconds','h5_bytes','reservation_bytes','manifest_sha256','stop_class')
print(json.dumps({k: r.get(k) for k in keep}))
w = r.get('writer') or {}
print('writer', json.dumps({k: w.get(k) for k in ('status','error','expected','checker','scene_reads_verified','config_diff_vs_autobot')})[:1500])
print('provenance', json.dumps(w.get('provenance'))[:600])
print('tree', json.dumps(r.get('tree_state')))
for s in r['steps']:
    res = s.get('result') or {}
    print(' step', s['step'], s.get('returncode', ''), s.get('seconds', ''), s.get('ok', ''), s.get('status', ''),
          json.dumps(s.get('last_line'))[:300] if s.get('last_line') else '',
          ('mem_peak=%s' % res.get('memory_peak')) if 'memory_peak' in res else '', (s.get('stderr_tail') or '')[-300:])
for k in ('verify', 'xcheck', 'verification'):
    if r.get(k): print(k, json.dumps(r[k], default=str)[:1500])
PYEOF
done
