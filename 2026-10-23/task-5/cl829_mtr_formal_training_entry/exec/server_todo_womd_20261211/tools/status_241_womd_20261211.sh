set -u
# Read-only status of the MTR WOMD line on 241 (12-11). No writes, no launches, no signals.
date -Iseconds
uptime
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
echo GPU_APPS
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader,nounits); do ps -o pid=,user=,etime=,comm= -p "$p"; done
echo TMUX
tmux ls 2>&1 | head -20
echo DF
df -B1 --output=target,avail /home 2>&1 | tail -n +1
/usr/bin/python3 -I -S -B - <<'CL829_STATUS'
import json,time,glob
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
def read(p):
    try:return json.loads(p.read_bytes()) if p.is_file() else None
    except Exception as e:return {'unreadable':repr(e)}
def alive(r):
    if not isinstance(r,dict) or 'pid' not in r or 'start_ticks' not in r:return None
    try:
        f=(Path('/proc')/str(r['pid'])/'stat').read_text().rsplit(')',1)[1].split()
        return f[0]!='Z' and f[19]==str(r['start_ticks'])
    except (OSError,IndexError):return False
def rows(p,n):
    with p.open('rb') as f:f.seek(max(0,p.stat().st_size-65536));lines=f.read().splitlines()
    out=[]
    for raw in lines:
        try:out.append(json.loads(raw))
        except ValueError:pass
    return out[-n:]
def pick(d):
    if not isinstance(d,dict):return d
    keep={}
    for k,v in d.items():
        if k in ('epoch','batch_idx','global_step','kind','exit_code','error','run_id','completed_seeds') or 'utc' in k or 'time' in k or k in ('wall','t','ts'):
            keep[k]=v if not isinstance(v,str) else v[:160]
    return keep
now=time.time()
print('NOW_UTC',datetime.now(timezone.utc).isoformat())
for seed,pat in ((20261007,'f70*'),(20261008,'f08a*')):
    for w in sorted(root.glob(pat)):
        sd=w/('s%d'%seed)
        o={'work':w.name,'serial_launch':pick(read(w/'serial_launch.json')),'serial_exit':pick(read(w/'serial_exit.json')),
           'child_launch':pick(read(sd/'launch.json')),'child_exit':pick(read(sd/'exit.json')),'seed_complete':(sd/'seed_complete.json').is_file(),
           'driver_alive':alive(read(w/'serial_launch.json')),'child_alive':alive(read(sd/'launch.json'))}
        print('WORK',seed,json.dumps(o,sort_keys=True,default=str))
for a in sorted((root/'runs').glob('cl829-mtr-womd-s20261008-a*'))+sorted((root/'runs').glob('cl829-mtr-womd-s20261007-a0008')):
    o={'attempt':a.name}
    logs=list((a/'runs').glob('*/step_log_rank0.jsonl'))
    o['step_logs']=len(logs)
    if len(logs)==1:
        r=rows(logs[0],1)
        o['last_step']=pick(r[-1]) if r else None
        o['last_step_keys']=sorted(r[-1].keys()) if r else None
        o['step_age_s']=int(now-logs[0].stat().st_mtime)
        with logs[0].open('rb') as f:first=f.readline()
        try:o['first_step']=pick(json.loads(first))
        except ValueError:o['first_step']=None
    lin=a/'RUN_LINEAGE.jsonl'
    if lin.is_file():
        rr=rows(lin,400)
        o['lineage_kinds']=sorted(set(x.get('kind') for x in rr))
        o['lineage_checkpoints']=[pick(x) for x in rr if 'checkpoint' in str(x.get('kind'))][-12:]
        o['lineage_last']=pick(rr[-1]) if rr else None
    print('ATTEMPT',json.dumps(o,sort_keys=True,default=str))
for c in sorted(root.glob('nas_s08_a*/*.claim'))+sorted(root.glob('nas_s07_a*/*.claim')):
    print('CLAIM',c.parent.name,c.name,c.read_text()[:300].strip())
for lg in sorted(root.glob('nas_s08_a*/*watch*.log'))+sorted(root.glob('nas_s07_a0005/nightwatch_20261209/*.log')):
    try:
        with lg.open('rb') as f:f.seek(max(0,lg.stat().st_size-1200));t=f.read().decode('utf-8','replace').splitlines()[-3:]
    except OSError as e:t=[repr(e)]
    print('WLOG',lg.parent.name,lg.name,int(now-lg.stat().st_mtime))
    for x in t:print('  ',x[:300])
tp=root/'throughput06_20261206'
for d in sorted(tp.glob('production_*'))+sorted(tp.glob('*s07*'))+sorted(tp.glob('*s08*'))+sorted(tp.glob('*certificate*')):
    print('PROD_DIR',d.name,datetime.fromtimestamp(d.stat().st_mtime,timezone.utc).isoformat())
    for lg in sorted(list(d.glob('*.log'))+list(d.glob('*/*.log'))+list(d.glob('*.txt')))[:12]:
        try:
            with lg.open('rb') as f:f.seek(max(0,lg.stat().st_size-1500));t=f.read().decode('utf-8','replace').splitlines()
        except OSError as e:t=[repr(e)]
        hits=[x for x in t if any(k in x for k in ('LEDGER_','READBACK','VERIFY','DONE','EXIT','exit','PROGRESS','ERROR','Error'))][-4:]
        print('  PLOG',lg.relative_to(d),lg.stat().st_size,int(now-lg.stat().st_mtime))
        for x in hits:print('    ',x[:260])
CL829_STATUS
echo CL829_STATUS_END
