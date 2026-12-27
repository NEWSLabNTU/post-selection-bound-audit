set -eu
date -Is
python3 -ISB - <<'PY'
import time,datetime,glob,json,hashlib,os
from pathlib import Path
R=Path('/tmp3/thsxw_mtr_formal')
NOW=time.time()-time.monotonic()
def ts(t):
    return datetime.datetime.fromtimestamp(NOW+t).isoformat(timespec='seconds')
print('BOOT_EST',ts(0))
def read(n):
    out={}
    for f in sorted((R/'runs').glob('cl829-mtr-nuplan-s202610%02d-a*/runs/*/timing_rank0.jsonl'%n)):
        ep={}
        with f.open('rb') as h:
            for l in h:
                if not l.endswith(b'\n'): continue
                r=json.loads(l)
                ep.setdefault(r['epoch'],[]).append((r['batch_idx'],r['end_s']))
        if ep:print('SPAN',f.parents[2].name,ts(next(iter(ep.values()))[0][1]),ts(ep[max(ep)][-1][1]),len(ep))
        for e,tab in sorted(ep.items()):
            b,t=tab[0];j,u=tab[-1]
            print('EPOCH',n,e,len(tab),b,j,round(t,4),round(u,4),round((u-t)/max(j-b,1),5),len(tab)==j-b+1)
            if b==0 and len(tab)==j+1:out[e]=tab
    return out
x=[0,246,829,1410,1939,2475,3125,3720,4245,4799,5349,5894,6441,6972,7525,8209,8701,9366,9956,10537,11029]
for n in (6,7,8):
    eps=read(n)
    if 1 in eps:
        tab=eps[1]
        for k,(a,b) in enumerate(zip(x,x[1:]),1):
            if b<=len(tab):
                print('PART',n,k,b-a-1,round((tab[b-1][1]-tab[a][1])/(b-a-1),6))
    if n==7 and 1 in eps:
        for span in [100,500,1000]:
            print('TRAIL',span,(tab[-1][1]-tab[-1-span][1])/span)
roots=[]
for n in (7,8):
    p=R/('control/cl829-mtr-nuplan-s202610%02d/MTR_NUPLAN_S202610%02d_CANDIDATE.json'%(n,n))
    v=json.loads(p.read_bytes())['fields']['train_roots']['value']
    q=[z['h5_dir'] for z in v]
    roots.append(q)
    print('TRAIN_CONFIG_ROOTS',n,len(q),hashlib.sha256(json.dumps(q).encode()).hexdigest(),len([k for k in q if k.startswith('/tmp3/')]))
print('IDENTICAL_PATHS',roots[0]==roots[1],'same_set',set(roots[0])==set(roots[1]))
PY
date -Is
