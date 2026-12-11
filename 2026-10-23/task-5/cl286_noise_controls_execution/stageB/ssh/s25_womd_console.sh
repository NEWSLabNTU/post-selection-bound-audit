# CL286 s25: read-only summary of the WOMD seed-20261008 v2 job console.log (its own monitor log). Changes nothing.
D=/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2
date -Ins
python3 - <<'PY'
import json, collections, datetime as dt
D='/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2'
sec=collections.Counter(); bad=0; ex={}
hourly=collections.defaultdict(lambda: collections.Counter())
hourmem=collections.defaultdict(list)
ep=[]
for line in open(D+'/job/console.log', errors='replace'):
    line=line.strip()
    if not line.startswith('{'): bad+=1; continue
    try: d=json.loads(line)
    except Exception: bad+=1; continue
    s=d.get('section'); sec[s]+=1
    if s not in ex: ex[s]=line[:400]
    t=d.get('t_ns')
    if t is None: continue
    h=dt.datetime.fromtimestamp(t/1e9).strftime('%m-%d %H')
    if s=='gpu_other':
        hourly[h][(d.get('pid'), d.get('name','')[-40:], d.get('memory_mib'))]+=1
    if s and ('epoch' in s or 'ckpt' in s or 'checkpoint' in s or 'progress' in s or 'train' in s):
        ep.append(line[:300])
print('sections', dict(sec), 'nonjson', bad)
for s,l in ex.items(): print('EX', s, l)
print('=== per-hour other GPU processes (pid, name tail, MiB): samples')
for h in sorted(hourly):
    print(h, sorted(((k[0],k[1].split('/')[-1] if '/' in k[1] else k[1],k[2]),v) for k,v in hourly[h].items())[:12])
print('=== epoch-like records', len(ep))
for l in ep[-70:]: print(l)
PY
echo === end
