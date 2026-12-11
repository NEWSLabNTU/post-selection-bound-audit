# CL447 read-only: step timings of batches 0010+ from all driver logs; drivers alive; progress tail; swap
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds; grep -E "MemAvailable|SwapFree" /proc/meminfo | tr -s ' ' | tr '\n' ' '; echo
ps -eo pid,etime,args | grep "cl447_wayformer_h5/code/wf_driver" | grep -v grep | sed 's#.*code/##' | cut -c1-80
cat $S/runtime/driver-run-*.stdout.log | grep -E '"(step|auto_retry|external_kill)"|"event": "auto_retry"|"event": "external_kill"' | python3 -c "
import sys,json
rows=[]
for l in sys.stdin:
    try: d=json.loads(l)
    except Exception: continue
    b=d.get('batch','')
    if b[-4:] < '0010': continue
    if d.get('event') in ('auto_retry','external_kill','lanes_reduced_to_1') or d.get('step','').startswith('shell_') or d.get('step') in ('xcheck','serial_lock_acquired','space_gate'):
        rows.append((d['t'], b[-4:], d.get('attempt',''), d.get('event') if d.get('event')!='step' else d.get('step'), d.get('returncode',''), d.get('ok',''), d.get('waited_seconds',''), d.get('seconds','')))
for r in sorted(rows, key=lambda r: r[0]): print(*r)
"
grep -o '"batch": "[^"]*"[^}]*"status": "[A-Z]*"' $S/runtime/progress.jsonl | tail -3 | cut -c1-200
