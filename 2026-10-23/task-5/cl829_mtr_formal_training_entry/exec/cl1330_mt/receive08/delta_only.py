"""Offline synthetic checks of the receive08 delta only. No connection, reader or scientific call."""
import sys,json,hashlib
from types import SimpleNamespace as NS
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import capture08 as c,feed29 as f,wire08 as w
enc,sha=c.enc,c.sha
assert sha((ROOT/'capture08.py').read_bytes())==w.CAPTURE
def reject(fn):
    try:fn()
    except (KeyError,ValueError):return
    raise AssertionError('missed rejection')
def arm(r):
    pins={k:'b'*64 for k in f.PINS}
    stages=[dict(rc=0,pid=i+1,stage=r+'_'+name,runtime_end='a'*64,
                 pins={k:h for k,h in pins.items() if i or k!='READBACK.json'})
            for i,name in enumerate(('produce','original_readback'))]
    return dict(pins=pins,runtime_end='a'*64,stages=stages,counts=[c.W,c.N])
arms={k:arm(k) for k in ('formal','certificate')}
# Synthetic count book. A single flip, same set and order, one triple hit.
n=c.N
v=[n,1,1,1,1,0,0,0,1,1,1,1,0,0]
part=lambda x:[x]+[0]*13
rows={'all':v,'full':v,'tail':part(0),'segment.unknown':v}
rows.update({'position.'+str(i):part(n//128+(i<n%128)) for i in range(128)})
rows['position.0'][1:]=v[1:]
book=dict(windows=c.W,actions=n,replaceable_windows=3247,unique_max_actions=n,
          outside=0,S0_outside=0,S0_replaceable_outside=0,outside_unique_max=0,hold_N4=False,
          columns=c.COLUMNS,counts=rows,gap_F_C_maxdiff=[[0.01,0.02,0.012]])
m=dict(windows=c.W,actions=n,winner_changes=1,order_changes=0,set_changes=0,A_mm=0.1,W_mm=0.2,
       **{k:[n,2.,1,1] for k in (*c.KEYS,'shared')})
z=dict(arms=arms,start=c.START,status='ADMIN_CLOSED',scientific_release=False,
       exception=dict(closed=c.ORIG['07'][-1],production_only=True,science07='NOT_ACCEPTED',
                      common='UNRESOLVED',C_exit=1,C_end='UNKNOWN'),
       diagnostics=dict(summary=m,union=1,ordered_window_hashes='d'*64),census_sha=sha(enc(book)))
# Substitute only the F arm hash in this artificial closure.
def synthetic_sha(b):
    if b==enc(arms['formal']):return '0689f095f00dae8e26cccc1d725d282bb67158d1ec4a6bc6e29ea8621d16c439'
    return sha(b)
with patch.object(c,'sha',synthetic_sha):
    c.validate_close(z)
    t=c.project(book,z)
    reject(lambda:c.validate_close(dict(z,exception=dict(z['exception'],C_exit=0))))
    for bad in (dict(book,hold_N4=True),dict(book,gap_F_C_maxdiff=[[.03,.02,.01]]),
                dict(book,counts=dict(rows,tail=part(1))),dict(book,columns=[])):
        reject(lambda:c.project(bad,dict(z,census_sha=sha(enc(bad)))))
assert t['gap_max']==[.01,.02,.012] and t['masks'] is None and not t['release'] and 'gap_F_C_maxdiff' not in t
out=enc(t)
status=enc(['2026-01-01T01:01:01+08:00','2026-01-01T01:01:03+08:00',0])
parts={'cmd':w.CMD.encode(),'input.sha256':w.CAPTURE.encode(),'out':out,'err':b'','status':status}
assert w.receipt(parts,sha(out))['closed']==sha(enc(z))
reject(lambda:w.receipt(dict(parts,err=b'x'),sha(out)))
reject(lambda:w.receipt(dict(parts,status=status.replace(b',0]',b',1]')),sha(out)))
reject(lambda:w.receipt(parts,'a'*64))
print('SYNTHETIC receive08 ADMIN, N4/gap/denominator/07B, transport binding and refusals PASS')
fit=enc(dict(cuts=list(range(9)),values=[[[0,0]]*30]*10,support=[5]*10,eligibility=dict(all=36854,eligible=55)))
files={'fit.private':sha(fit),'residuals.private':'e'*64}
close=enc(dict(artifact=sha(enc(files)),exit_sha256='c'*64))
sample={'c06':dict(rows=36854,closed=sha(close),exit_sha='c'*64)}
table=f.table(20261006,sample,close,files,fit)
reject(lambda:f.table(20261006,sample,close,files,fit+b' '))
reject(lambda:f.table(20261006,sample,close,dict(files,bad='a'*64),fit))
raw=(ROOT/'origins.json').read_bytes()
idx=f.bound(raw,f.ORIGINS)
def channel(s,arm):
    tag=str(s)[-2:];src=idx[tag]
    p={k:'b'*64 for k in f.PINS}
    if tag=='07':p=src['F_pins'] if arm=='F' else {k:v for k,v in p.items() if k!='READBACK.json'}
    return NS(arm=arm,seed=s,pins=p,receipt=t['closed'] if tag=='08' else src['receipt'],root=src[arm],
              host='241' if tag=='06' else '139',exception='07B',C_end='UNKNOWN',C_exit=1)
roster=[NS(sid=str(i),superset_index=i,slots=('synthetic',),outs=(1,) if i<3247 else (),
           physical=range(n//c.W+(i<n%c.W))) for i in range(c.W)]
def channels(role):
    return {s:channel(s,role) for s in f.SEEDS}
F=channels('F');I=channels('F');C=channels('C')
training={s:NS(seed=s,closed=idx['c'+str(s)[-2:]]['closed'],table=table) for s in f.SEEDS}
# Metadata stand-ins only. No model arrays, predictions, targets or draws.
for s in f.SEEDS:
    F[s].stream=((m,None,None,None,None) for m in roster)
    I[s].stream=((m,None,None,None,None) for m in roster)
    C[s].stream=((m,None) for m in roster)
args=dict(index_bytes=raw,terminal_bytes=out,terminal_sha=sha(out),roster=roster,
          draws=NS(shape=(20000,c.W)),history_cuts=(1,2),streams=F,checks=I,
          training=training,tolerance=(0,0),certificates=C)
reject(lambda:f.inputs(**args,authority=NS(claim_inputs_once=lambda *x:False)))
reject(lambda:f.inputs(**dict(args,roster=roster[::-1]),authority=None))
kwargs=f.inputs(**args,authority=NS(claim_inputs_once=lambda *x:True))
C[20261007].C_exit=0
def drain(seq):
    assert sum(1 for _ in seq)==c.W
    reject(lambda:iter(seq))
for s in f.SEEDS:
    v=kwargs['views'][s]
    drain(v.stream);drain(v.independent)
    stream=kwargs['certificate'][s].stream
    if s==20261007:
        reject(lambda:list(stream))
        reject(lambda:iter(stream))
    else:drain(stream)
C[20261007].C_exit=1
f.route(idx,t,20261007,'C',C[20261007])
print('SYNTHETIC fit binding, 3-seed order/menus/once, delayed C refusal, preserved 07B PASS')
