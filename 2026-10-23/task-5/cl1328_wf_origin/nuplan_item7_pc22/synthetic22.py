"""No input files beyond the three public source modules."""
import types,json,hashlib
from pathlib import Path
def load(p,pin):
    b=p.read_bytes()
    if hashlib.sha256(b).hexdigest()!=pin:raise ValueError('source changed')
    m=types.ModuleType('fixture')
    exec(compile(b,str(p),'exec'),vars(m))
    return m
d=Path(__file__).resolve().parent
p=load(d/'projection22.py','a37b5fc9696b3f49d89d165807c6b0c00818f91b99694352ca7076f7d78f54cb')
t=load(d/'to_stage22.py','f9572557b1c868dcc2a3b556db862d5e84cc8f42f0738f543dc907707c0ba26f')
api=load(d.parents[1]/'cl1330_keyan10/wf/approval22/addenda/exposure22.py','f94e1496db262c5da49f5e1532567ca4519e07ef3308187756d713cd8cd3fbcc')
recs=[];attrs=[];obs=[];meta=[];flags=[]
for i in range(4):
    rec='rec'+str(i);day='d'+str(i)
    k=p.wire([rec,100+i,'ego']).decode()
    recs.append(dict(recording_id=rec,vehicle_day=day,city='city',date=day,vehicle='v'))
    attrs.append(dict(window_id=rec+'|'+str(100+i)+'|ego',recording_id=rec,vehicle_day=day,city='city'))
    flags.append(dict(day=['city',day],**dict(zip(p.FLAGS,[True,None,False,True]))))
    bits=[1]*29+[int(i!=1)]
    obs.append(dict(key=k,bits=bits,scene_bits=bits.copy(),eligible=True))
    if all(bits):meta.append(dict(key=k,day=day,city='city',recording=rec,date=day,vehicle='v'))
meta.reverse()
keys=[v['key'] for v in obs]
seq=[r['key'] for r in meta]
e=dict(daily_flags=flags,coverage={})
for lvl,h in [('tight',1),('wide',2)]:
    e[lvl+'_hit_keys']=[a['window_id'] for a in attrs[:h]]
    e[lvl+'_undetermined_keys']=[attrs[2]['window_id']]
    counts=dict(verified_hit=h,undetermined=1,verified_no_hit=3-h)
    e['coverage'][lvl]=dict(windows=dict(counts,total=4),vehicle_days_with=counts,vehicle_days_total=4)
def project(a=attrs,m=meta,s=(seq,seq,seq),o=obs):
    return p._project(e,a,recs,keys,o,m,s)
x=project()
raw=p.wire(e)
blob,proof=t._join(api,x,raw,dict(rows=meta),'a'*64)
p.need(proof['qualified']==3 and len(json.loads(blob)['rows'])==3 and x['rows'][1]['tight'] is None)
def reject(fn):
    try:fn()
    except ValueError:return
    raise RuntimeError('synthetic false pass')
reject(lambda:project(a=attrs[:-1]))
reject(lambda:project(s=[seq,seq,seq[::-1]]))
reject(lambda:project(m=meta[:-1]))
reject(lambda:project(o=obs[:-1]))
reject(lambda:t.verify(raw,dict(rows=meta),blob,'b'*64))
reject(lambda:t.verify(raw,dict(rows=meta),blob.replace(b'"wide":null',b'"wide":false'),'a'*64))
print('synthetic only: aligned stage, partial day excluded, unknown retained, six negatives rejected')
