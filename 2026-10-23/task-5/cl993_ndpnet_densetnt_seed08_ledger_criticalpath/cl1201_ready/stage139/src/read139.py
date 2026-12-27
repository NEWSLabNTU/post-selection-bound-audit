"""CL1201 section 3 only. Read r5 outputs with CL1187's 60-frame gate."""
import json,sys,sqlite3,hashlib
from pathlib import Path
import numpy as np
from check_ndp import gate,values_ok,load_formal,meta,keys
J=Path(__file__).resolve().parent
tag=sys.argv[1]
raw=(J.parent/'native_v1/windows.jsonl').read_bytes()
table={r['window_id']:r for r in map(json.loads,raw.splitlines())}
weight='91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17'
ref,bad=load_formal(J/'formal_s0_20261008.npz',20261008,weight)
assert not bad and len(table)==5858 and set(table)==set(ref)
wins=(J/'card_two.txt').read_text().split() if tag=='two' else list(table)
def read(t,arm):
    run=J/t
    db=sqlite3.connect(f'file:{run}/{arm}_0.sqlite?mode=ro',uri=True)
    m=meta(db)
    want=dict(model='ndpnet',seed=20261008,checkpoint_sha256=weight,n0_sha256='f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a',action_table_sha256=hashlib.sha256(raw).hexdigest(),product=arm,amplitude=0.0,predictor='model')
    assert all(m[k]==v for k,v in want.items()),(t,arm,m)
    assert [x['window_id'] for x in map(json.loads,(run/'timing.jsonl').read_text().splitlines()) if x['arm']=='window_setup']==wins
    expected=set()
    for w in wins:
        r=table[w]; n=len(r['roster']); L=len(r['outside'])
        ks={'S0'} if arm=='S0' else keys(r) if arm=='N1' else {'S0'}|{f'D:{i}' for i in range(1,n)}|{f'R:{i}:{j}' for i in range(1,n) for j in range(L)}
        expected.update((w,k) for k in ks)
    for tab in ['rows','tail']:
        assert set(db.execute('select window_id,key from '+tab))==expected,(arm,tab)
    out={}
    for w,k,i,x,s,b in db.execute('select window_id,key,top_index,xy30,scores,xy from rows join tail using(window_id,key)'):
        pair=(np.array([i]),np.concatenate([np.frombuffer(q,'<f8').reshape(1,6,30,2) for q in (x,b)],axis=2),np.frombuffer(s,'<f8').reshape(1,6))
        assert values_ok(*pair),(w,k)
        out[w,k]=pair
    db.close()
    return out
def compare(a,b):
    windows=list(a)
    stack=lambda rows:tuple(np.concatenate([rows[w][j] for w in windows]) for j in range(3))
    A,B=stack(a),stack(b)
    d,e,ds,same=gate(*A,*B)
    changed=[]
    for i in np.flatnonzero(~same):
        rank=np.argsort(-B[2][i],kind='stable')
        gap=float(B[2][i,rank[0]]-B[2][i,rank[1]])
        changed.append(dict(window=windows[i],formal_top=int(B[0][i]),other=int(A[0][i]),second=int(rank[1]),gap=gap))
    return dict(rows=len(d),xy_equal=sum(a[k][1].astype('<f8',copy=False).tobytes()==b[k][1].astype('<f8',copy=False).tobytes() for k in windows),scores_equal=sum(a[k][2].astype('<f8',copy=False).tobytes()==b[k][2].astype('<f8',copy=False).tobytes() for k in windows),bitwise_equal=sum((int(a[k][0][0])==int(b[k][0][0]) and all(x.astype('<f8',copy=False).tobytes()==y.astype('<f8',copy=False).tobytes() for x,y in zip(a[k][1:],b[k][1:]))) for k in windows),max60=float(d.max()),max30=float(e.max()),score=float(ds.max()),over1e5=int((d>1e-5).sum()),over1e3=int((d>1e-3).sum()),choice=changed)
def s0(t):
    return {w:v for (w,k),v in read(t,'S0').items()}
a=s0(tag)
result=dict(tag=tag,formal=compare(a,ref))
if tag=='two':
    for arm in ['N1','N2']:
        rows=read(tag,arm)
        result[arm]=len(rows)
        if arm=='N1': result['N1_native']=compare(rows,{k:a[k[0]] for k in rows})
        else: result['N2_native']=compare({w:rows[w,'S0'] for w in wins},a)
if tag=='p2': result['repeat']=compare(a,s0('p1'))
g=result['formal']
rc=3 if g['over1e3'] or any(x['gap']>1e-4 or x['other']!=x['second'] for x in g['choice']) else 0
result['exit']=rc
with (J/(tag+'.json')).open('x') as f: json.dump(result,f)
print(json.dumps(result),flush=True)
sys.exit(rc)
