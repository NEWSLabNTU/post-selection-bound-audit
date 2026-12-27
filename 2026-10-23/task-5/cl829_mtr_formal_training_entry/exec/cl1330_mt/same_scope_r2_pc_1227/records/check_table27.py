from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
pins={"first27.py":"120435523ed9eee2d7087b3ffc4fc154968afc3a5e0573e4ad14f164a3ed0996","records/fixture27.py":"1ff77d096cf6cbf8844a19021aaf36b74965e55b4cb38d189dd6cdc585f4e484"}
def audit(phase):
    for f0,h0 in pins.items():ck(phase+' '+f0,sha((home/f0).read_bytes()),h0)
def finish():
    audit('post')
    ck('after',sha(src.read_bytes()),sys.argv[1])
    say('RESULT: PASS')
import traceback
def caught(t,e,b):traceback.print_exception(t,e,b,file=out)
sys.excepthook=caught
audit('pre')
sys.path[:0]=[str(home),str(rec)]
import numpy as np
import first27 as f
from fixture27 import trial
def negative(label,func,want):
    try:func()
    except (ValueError,f.P.Stop) as err:code=str(err)
    else:code='not rejected'
    ck(label,code,want)
pins['scope27.py']=sys.argv[2]
ck('pre scope27.py',sha((home/'scope27.py').read_bytes()),sys.argv[2])
import scope27 as table
from fixture27 import blob
import copy
auth,buffers,primary,ref=trial()
M=f.C.registered(auth['n'])
q=f._prepare(auth,buffers,primary,M)
i=np.arange(16)
u=i<15
use=u&(i!=0)
# The increments are specified before addition of the non-zero baseline.
truth={f.S:use*(16.*(i+1)+1)}
for k,arm in enumerate(f.TEN,1):
    truth[arm]=truth[f.S]-use*(k*(i-6.) if k!=10 else 7.*((i%2)*2-1))
native={}
gain={}
for j,r in enumerate(q.rows):
    # Synthetic independent authorization, no live files.
    s=r.seed
    native[s]=dict(n=16,mean=float(400+j))
    x=np.column_stack((use*(16.*(i+1)+j),np.full(16,350.+j)))[u].ravel()
    key='F_gain'
    h=dict(source=r.h['source'],index=r.h['index'],gate=r.h['gate'],
           order_sha256=auth['order_sha256'],counts=dict(replaceable=15,replacements=30))
    raw=blob(s,key,h,dict(replacements=u.astype(int)*2,gain=x))
    auth['handed'][s]['receipts'][key]=sha(raw)
    gain[s]={key:raw}
tables=table.tables(q,auth,native,gain)
ck('P2 nonzero baseline',all(np.all(row.t['baseline']!=0) for row in q.rows),True)
def exact(a):return float(a).hex()
for sup in ('all','own'):
    U=q.masks[sup]
    v=tables[sup]
    ck('P2 '+sup+' n and n_replaceable',(v['n'],v['n_replaceable']),(int(U.sum()),15))
    for arm in f.FAMILY:
        b=1.25+i/4
        want=(float((b+truth[arm])[U].mean()),float(truth[arm][U].mean()))
        cell=v['arms'][arm]
        ck('P2 '+sup+' '+arm+' native and calibration',(cell['native'],cell['increment']),want)
    for s in f.SEEDS:
        ck('P2 '+sup+' actual flags '+str(s),v['counts'][s],{f.S:15,f.N:14,f.G:14})
    h0=401.*16/U.sum()
    c0=351.*15/U.sum()
    ck('P2 '+sup+' separate bounds',(v['upper']['native'],v['upper']['calibrated']),(h0,c0))
    for arm in (f.S,f.N,f.G):
        g=v['arms'][arm]
        ck('P2 '+sup+' '+arm+' ratio of means',v['shares'][arm],dict(native=g['native']/h0,calibrated=g['increment']/c0))
negative('P2 total passed as increment',lambda:table.require_increment(q.rows[0],f.G,q.rows[0].t[f.G]),'increment')
auth9=copy.deepcopy(auth)
auth9['available'][f.SEEDS[-1]]=f.FAMILY[:-1]
q9=f._prepare(auth9,buffers,primary,M)
less=table.tables(q9,auth9,None,None)
ck('P3 one missing source',q9.missing,{'M1':[f.SEEDS[-1]]})
ck('P3 no numeric upper by substitution',less['all']['upper'],{'native':None,'calibrated':None})
def reference_band(sup,arms):
    # Independent multiplicity expansion and maximum over named columns.
    U=q.masks[sup]
    vals=np.stack([truth[f.S]-truth[k] for k in arms],axis=1)
    pts=vals[U].mean(axis=0)
    mask=U[ref]
    cnt=mask.sum(axis=1)
    y=(vals[ref]*mask[:,:,None]).sum(axis=1)/cnt[:,None]
    sd=y.std(axis=0,ddof=1)
    z=np.abs(y-pts)/sd
    quant=float(np.quantile(z.max(axis=1),.95))
    ordinary=np.quantile(y,[.025,.975],axis=0).T.tolist()
    simultaneous=np.column_stack((pts-quant*sd,pts+quant*sd)).tolist()
    return quant,[(float(p),a,b) for p,a,b in zip(pts,ordinary,simultaneous)]
for sup in ('all','own'):
    for obj,arms in ((tables,f.TEN),(less,f.TEN[:-1])):
        v=obj[sup]
        want,triples=reference_band(sup,arms)
        ck('P3 '+sup+' rows and family',(tuple(v['pairs']),v['coverage'],v['critical']),(arms,len(arms),want))
        for k,triple in zip(arms,triples):
            d=v['pairs'][k]
            ck('P3 '+sup+' '+str(len(arms))+' '+k+' pair ordinary simultaneous',
               (d['point'],d['ordinary95'],d['simultaneous95']),triple)
    ck('P3 '+sup+' distinct criticals',less[sup]['critical']!=tables[sup]['critical'],True)
    bad=copy.deepcopy(tables[sup])
    bad['critical']=less[sup]['critical']
    negative('P3 '+sup+' only nine-arm critical in ten-arm table',
             lambda:table.check_family(q,sup,bad),'family-critical')
ck('P3 primary pair reused',tables['all']['pairs'][f.G]['ordinary95'],q.first['ordinary95'])
finish()
