nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
date -Is
echo "== readers of the speed test still alive (own user, python -I -B -)"; ps -u "$(id -u)" -o pid,ppid,lstart,etime,stat,args | grep -E "python -I -B -$" || echo none
echo "== 06 checkpoint events"; /usr/bin/python3 -I -S -B - <<'PY'
import glob, json, os
for p in sorted(glob.glob('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/*/run_events.jsonl')):
    r = [json.loads(x) for x in open(p) if x.strip()]
    print(p, len(r), sorted({e.get('kind') for e in r}))
    for e in [e for e in r if 'checkpoint' in str(e.get('kind'))][:8]:
        print(json.dumps({k: v for k, v in e.items() if not isinstance(v, (dict, list))})[:420])
for p in sorted(glob.glob('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/checkpoints/*'))[:4]:
    q = '/home/thsxw/labdrive_home/mtr_formal/nuplan/20261006/' + os.path.basename(p)
    s = os.stat(p)
    print(os.path.basename(p), s.st_size, 'local mtime %.1f' % s.st_mtime, 'replica mtime', os.stat(q).st_mtime if os.path.exists(q) else None)
PY
date -Is
