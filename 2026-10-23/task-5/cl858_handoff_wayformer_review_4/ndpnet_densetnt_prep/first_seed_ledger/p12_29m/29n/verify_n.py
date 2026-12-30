from pathlib import Path
import sys,json,hashlib,io,subprocess
from copy import deepcopy
D=Path(__file__).resolve().parent
T=D.parents[4]
P=T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i'
R=T/'cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
sys.path[:0]=list(map(str,(D,D.parent,P,R)))
import reader_n as q
import preflight_n as pf
import ndp_m as m
import numpy as np

def ck(label,got,want):
    print(label,'observed',got,'expected',want,flush=True)
    if got!=want: raise AssertionError(label)
for mod,path in [(m,D.parent/'ndp_m.py'),(q,D/'reader_n.py'),(pf,D/'preflight_n.py'),
                 (m.r9,R/'r9_input.py'),(m.r,R/'primitives.py'),(m.w,P/'worlds_i.py')]:
    ck('origin '+mod.__name__,Path(mod.__file__).resolve(),path)
def sha(raw):return hashlib.sha256(raw).hexdigest()
def enc(obj):return json.dumps(obj,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
def pin(obj):return sha(enc(obj))
def body(rows):return b''.join(enc(r)+b'\n' for r in rows)

class Handle(io.BytesIO):
    def __init__(self,data,trace):
        super().__init__(data)
        self.trace=trace
    def read(self,n=-1):
        if n>=0:self.trace.append((self.tell()//2933,n//2933))
        return super().read(n)

def fixture(case,seen,handles,trace):
    raw={}
    axis=('Y','X')
    pins=('toy-west','toy-north')
    view=m.w.link.View('NDPNet','F0-29',m.COLUMNS,axis,pins)
    native=[]
    cache=[]
    features=[]
    for k,index in [('X',13),('Z',24),('Y',7)]:
        slot=list(range(32)) if k=='X' else [44]
        out=[51] if k=='X' else []
        native.append(dict(window_id=k,scenario_id=k,anchor=20,sdc_id=slot[0],pose=[0,0,0],
                           roster=slot,outside=out,actions=94 if out else 1))
        cache.append(dict(window_id=k,scenario_id=k,superset_index=index,status='cached'))
        features.append(dict(id=k,fold=m.r.fold(k),history=dict(slot_ids=slot,cand_ids=out),
                   speed=3,N=32 if out else 0,L=len(out),eligible_context=bool(out),context=list(range(18))))
    if case=='index':cache[0]['superset_index']=6
    if case=='join':cache[0]['scenario_id']='other'
    if case=='slot':features[0]['history']['slot_ids']=list(range(32))[::-1]
    if case=='fold':features[0]['fold']=(features[0]['fold']+1)%5
    raw.update(native=body(native),cache=body(cache[::-1]),features=body(features[::-1]))
    inputs={v:sha(raw[k]) for k,v in pf.BASE.items()}
    inputs.update(order_sha=pin([['Y',7,1],['X',13,0],['Z',24,2]]),
                  folds=pin([[k,m.r.fold(k)] for k in ('Y','X','Z')]))
    ref=dict(INPUTS=inputs,CP=[],rows=96,windows=3,live=1,REF_SHA=pin('toy-ref'))
    f=dict(model='NDPNet',scope='T1',review_only=False,binding=pin('toy-bind'),ledgers={},**inputs)
    a=[]
    for j,k in enumerate(('20261006','20261007','20261008')):
        cp=pin(('toy',j))
        ref['CP'].append(cp)
        stream=b''
        rows=[]
        for v,start in zip(native,(0,94,95)):
            n=v['actions']
            arr=np.zeros(n,dtype=m.r9.ROW)
            arr['ordinal']=np.arange(start,start+n)
            arr['scores'][:,0]=.8
            arr['xy'][...,0]=4+j+np.arange(n)[:,None,None]
            b=arr.tobytes()
            stream+=b
            key=m.r9.key_hash(dict(id=v['window_id'],slots=v['roster'],outside=v['outside']),
                              int(k),'NDPNet',cp,start)
            rows.append(dict(window_id=v['window_id'],first=start,rows=n,key_sha256=key,stream_sha256=sha(b)))
        if j==1:
            if case=='span':rows[1]['first']=93
            if case=='physical':rows[0]['key_sha256']=pin('wrong')
            if case=='order':rows=rows[::-1]
        info=dict(file='artificial-'+k,seed=int(k),sha256=sha(stream),bytes=len(stream))
        manifest=dict(**info,status='PASS',source=dict(checkpoint_sha256=cp),model='ndpnet',
                      row_bytes=2933,rows=96,verified_windows=3,windows=rows)
        if case=='width' and not j:manifest['row_bytes']=1
        raw['stream/'+k]=stream
        raw['manifest/'+k]=enc(manifest)
        name='ndpnet_'+k+'.manifest.json'
        h=sha(enc(manifest))
        f['ledgers'][k]=dict(manifest=name,manifest_sha=h,payload=sha(stream),checkpoint=cp,S0_F0_sha=pin(j))
        a.append(dict(**info,manifest=name,manifest_sha256=h))
    e=dict(refs_sha=ref['REF_SHA'],refs=deepcopy(f['ledgers']),deployed_binding=f['binding'],
           support_bound=True,support_sha=pin(list(zip(axis,pins))),
           members={k:dict(isolated_no_label=True,sha256=sha(b)) for k,b in raw.items()})
    if case=='deploy':e['deployed_binding']=pin('x')
    if case=='ref':e['refs']['20261008']['payload']=pin('x')
    if case=='landed':a[1]['sha256']=pin('x')
    if case=='isolation':e['members']['cache']['isolated_no_label']=None
    if case=='missing':e['members'].pop('stream/20261007')
    if case=='support':e['support_bound']=False
    if case=='anchor':e['support_sha']=pin(['wrong'])
    if case=='manifest':raw['manifest/20261006']+=b' '
    if case=='stream':
        b=raw['stream/20261007']
        raw['stream/20261007']=b[:10]+bytes([b[10]^1])+b[11:]
    def fetch(role,h):
        if role in seen or e['members'][role]['sha256']!=h:raise AssertionError('open scope')
        seen.append(role)
        handles.append(Handle(raw[role],trace))
        return handles[-1]
    return f,a,e,view,fetch,ref

def attempt(case,want,zero=False):
    seen,handles,trace=[],[],[]
    args=fixture(case,seen,handles,trace)
    try:
        p=q._assemble(*args)
        got='ok'
    except ValueError as exc:got=str(exc)
    ck(case or 'join',got,want)
    ck('closed',all(h.closed for h in handles),True)
    if zero:ck('opens',len(seen),0)
    if not case:
        ck('members',len(seen),9)
        ck('ranges',trace,[(95,1),(0,94)]*3)
        ck('registered order',(p.cell.keys,p.cell.live),(('Y','X'),(1,)))
        ck('physical',tuple(p.cell.records[0][1].positions),tuple(range(32,63)))
        ck('native',tuple(g[1].native[0,0] for g in p.cell.records),(4000,5000,6000))
        ck('replacement',p.cell.records[0][1].delta[0,0,0],32000)
        s=m.basis(p,args[3])
        groups=m.triplets(s,'AB')
        ck('three-way target',all(g[i][1][2] is groups[0][i][1][2] for g in groups for i in range(2)),True)

attempt('','ok')
for case,want in [('deploy','deployment'),('ref','ledger-ref'),('landed','payload'),
                  ('isolation','member-cache'),('missing','allowlist'),('support','support')]:
    attempt(case,want,True)
for case,want in [('anchor','final-support'),('index','registered-order'),('join','cache-join'),
                  ('slot','history-order'),('fold','fold'),('manifest','member-bytes'),
                  ('width','manifest-size'),('order','physical-windows'),('span','span'),
                  ('physical','physical-order'),('stream','stream-binding')]:
    attempt(case,want)

# Exercise the fixed administrative entry only on deliberate administrative refusals.
seen=[]
f,a,e,v,fetch,_=fixture('deploy',seen,[],[])
reader=q.Reader(f,a,e,v,fetch)
for want in ('deployment','consumed'):
    got='accepted'
    try: reader.read()
    except ValueError as err:got=str(err)
    ck('one-use',got,want)
ck('denied opens',len(seen),0)
cmd=[sys.executable,'-I','-B','-X','utf8',str(D/'admin_only.py')]
r=subprocess.run(cmd,input=enc(dict(first=f,landed=a,evidence=e)),capture_output=True)
ck('admin refusal',(r.returncode,r.stdout.strip(),r.stderr),(1,b'STOP deployment',b''))
print('RESULT: PASS')
