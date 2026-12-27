"""Recompose existing CL1218 aggregate estimates with the original agg3 functions.
Use the companion plan's digest-bound inputs. Only group summaries leave memory.
"""
from pathlib import Path
from types import SimpleNamespace
from collections import defaultdict
import csv, ast, hashlib, io, json, math, sys
import numpy as np
D=Path(__file__).resolve().parent
T=D.parent
assert not sys.flags.optimize and T==Path.cwd()
plan=(D/'PLAN_CL1224_RECOMPOSE_r2.md').read_text('utf-8')
pins={}
for line in plan.splitlines():
    cells=line.split(' | ')
    if len(cells)==4 and cells[1] in ('sha','exec'):
        pins[cells[0]]=cells[2][3:],cells[3]
def read(k):
    name,h=pins['C%02d'%k]
    b=(T/name).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h, name
    return b.decode('utf-8')
assert read(13)==Path(__file__).read_text('utf-8') and 'RESULT: PASS' in read(2)
source=ast.parse(read(10))
selected=[f for f in source.body if isinstance(f,ast.FunctionDef) and f.name in {'agg3','fsum_mean'}]
assert [(f.name,f.lineno) for f in selected]==[('fsum_mean',59),('agg3',183)]
scope=dict(np=np,math=math,FitStopped=ValueError)
exec(compile(ast.Module(body=selected,type_ignores=[]),'original-agg3','exec'),scope)
avg,agg=scope['fsum_mean'],scope['agg3']
old=json.loads(read(9))
summary=json.loads(read(7))['results']
data=[json.loads(ln) for ln in read(3).splitlines() if ln.startswith('[')]
idx,days,recs,cities,L,_,K=zip(*data)
assert len(idx)==len(set(idx))==2915 and old['cuts']==[4,9]
byr=defaultdict(list)
byd=defaultdict(set)
for j,(d,r) in enumerate(zip(days,recs)):
    byr[r].append(j)
    byd[d].add(r)
assert len(byr)==sum(map(len,byd.values()))==146 and len(byd)==40
rnum={r:i for i,r in enumerate(sorted(byr))}
dev=SimpleNamespace(n=len(idx),rec_members=[byr[r] for r in rnum],
    day_recs=[[rnum[r] for r in sorted(byd[d])] for d in sorted(byd)])
bin_id=np.digitize(K,[5,10])
opp=np.array(L)>0
def dev_errors(k):
    values={}
    for a in csv.DictReader(io.StringIO(read(k))):
        wid=a['window_id']
        assert wid not in values
        values[wid]=float(a['total|N6|F0'])-float(a['total|S|F0'])
    assert values.keys()==set(idx)
    return [values[w] for w in idx]
Y=np.asarray([dev_errors(k) for k in (4,5,6)]).T
assert np.all(np.isfinite(Y)) and np.all(Y[~opp]==0)
Z=np.column_stack((Y,np.array([avg(r) for r in Y])))
res=[]
def close(a,b):
    assert abs(a-b)<=1e-9,(a,b)
for i,name in enumerate(['20261006','20261007','20261008','average']):
    x=Z[:,i]
    rows=[]
    for g,ref in enumerate(old['groups']):
        use=(bin_id==g)
        subset=agg(dev,x,use)
        e=subset['mean']
        p=agg(dev,opp.astype(float),use)['mean']
        mu=agg(dev,np.where(opp,x,0.),use)['mean']/p
        share=agg(dev,use.astype(float))['mean']
        contribution=agg(dev,np.where(use,x,0.))['mean']
        close(p*mu,e)
        close(e,ref['E'] if i==3 else ref['E_seed'][i])
        close(p,ref['p'])
        close(share,ref['mass'])
        if i==3: close(contribution,ref['contribution'])
        rows.append(dict(bin=g,n=subset['n_windows'],recs=subset['n_recordings'],days=subset['n_days'],
            E=e,p=p,conditional=mu,product=p*mu,share=share,within_full=contribution/share,contribution=contribution))
    close(math.fsum(v['share'] for v in rows),1.)
    overall=agg(dev,x)['mean']
    total=math.fsum(v['contribution'] for v in rows)
    ref=(summary['average'] if i==3 else summary['systems'][name])['pairs']['K6: S(F0) - N6(F0)']['1_U']['value']
    close(total,overall)
    close(-total,ref)
    res.append(dict(system=name,rows=rows,contributions_sum=total,direct_E=overall,G=ref,
                    abs_residual=abs(total+ref),naive=math.fsum(r['E']*r['n'] for r in rows)/len(idx)))
out=json.dumps(res,ensure_ascii=True,allow_nan=False,indent=2)
with (D/'RECONCILED_CL1224.txt').open('x',encoding='utf8',newline='\n') as fh: fh.write(out+'\n')
for r in res: print(r['system'],r['contributions_sum'],r['G'],r['abs_residual'],r['naive'])
