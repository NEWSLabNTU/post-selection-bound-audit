from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent.parent
T=D.parents[14]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "1227": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/issuer_candidate.py",
  "4b219499e111cf62e043918208f0f68441683cef0d4bf4a33d503b6a8e2f1d23"
 ],
 "1321": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/install_ready/observer.py",
  "68a366336a44d47c74c0bed6ad95b591e508f6bee6ff93488256895945655d7b"
 ],
 "4708": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/events_p.py",
  "bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46"
 ],
 "4719": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/records/audit_p.txt",
  "dd09b20fa70a9f683913b79c02fcb4b969b20b7f97102426fe195a929e0fd892"
 ],
 "4724": [
  "cl_mainline_coord_resume_20261226/takeover/P12_OWNER_BRIDGES_29P.md",
  "15d6a2cce79f856bc4a62ce01a7e1d46edc5a45141c2f851db9a09cce0cd4fa6"
 ],
 "4730": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/bridge_p.py",
  "97c952ffd1d303495207507ab034809926de0112a5cd6a5f0f73bdf21ff91052"
 ],
 "6363": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/keeper_n.py",
  "a6db6c096278135490d5f0cc44ba473e92680b0c5163aa355442c65d0d79b626"
 ],
 "7104": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/OBSERVER_PORT_P.txt",
  "6863a6f68fcd58e937277eee7f51d65d626a14c99d216d2f729a0e77fa573c89"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import importlib.util, os, time, inspect
from contextlib import contextmanager
def load(i):
    spec=importlib.util.spec_from_file_location('pc_bridge_'+str(i),T/ref[str(i)][0])
    x=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(x)
    return x

def reject(k,expected,f,*args,**kwargs):
    try:f(*args,**kwargs)
    except ValueError as exc:ck(k,str(exc),expected)
    else:ck(k,'unexpected acceptance',expected)

for k in ref:raw(k)
E=load(4708)
B=load(4730)
O=load(1321)
root=(os.getpid(),time.monotonic_ns())
toy=D.parent/'records'/'toy'
paths={role:toy/('toy-%d.dat'%i) for i,role in enumerate(E.ROLES)}
ids={}
for role,path in paths.items():
    s=path.stat()
    ids[role]=(s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns)
# This is a format test only. No valid time range, request pin or approval.
print('Q1')
view=dict(files=tuple(E.ROLES),epoch='shape',request_sha='unissued',
          admitted_ns=0,valid_until_ns=0)
inv=dict(epoch='shape',request_sha='unissued',root=root,identities=ids)
minimal=B.private_view(E,view,inv,root)
ck('independent mapping only',minimal['files'],{k:dict(id=v) for k,v in ids.items()})
ck('original names only',view['files'],E.ROLES)
reject('mixed root','inventory-binding',B.private_view,E,view,dict(inv,root=(root[0],root[1]+1)),root)
reject('raw field at boundary','view',B.private_view,E,dict(view,path='not-a-path'),inv,root)
ck('controller consumed at original signature',tuple(inspect.signature(E.Source).parameters),
   ('observer','grant','root','verify','publish_atomic'))
print('Q1 PASS')
print('Q2')
# Only inert cumulative key sets for the local ordering proof.
# There is no Projection success, authenticator, counter source or approval here.
def test_boundary():
    data=dict(journal=[],steps=[],seen=[],invalid=0,slot=None)
    led=E.Ledger(root,minimal['files'])
    def append(op):
        data['journal'].append(op)
        return True
    def commit(kind,serial,events):
        for op in events:led.apply(op)
        assert led.serial==serial==len(data['journal'])
        data['slot']=(tuple(led.members),tuple(led.closed))
        data['steps'].append((kind,serial))
        return True
    def take():
        data['seen'].append(data['slot'])
        data['steps'].append(('capture',led.serial))
        return True
    def hold():
        data['invalid']+=1
        return True
    x=B.Boundary(E,root,append,commit,B.Interlock(hold))
    return x,data,take

@contextmanager
def held(port,role):
    mode=os.O_RDONLY|getattr(os,'O_BINARY',0)|getattr(os,'O_NOFOLLOW',0)
    fd=os.open(paths[role],mode)
    try:
        port.recorder.local_opened(root,role,fd,mode)
        yield fd
    finally:
        os.close(fd)
        port.recorder.closed(root,role,fd)

x,d,take=test_boundary()
x.recorder.birth(root)
ck('before first read',d['slot'],((),()))
x.before_snapshot(take)
a,b=E.ROLES[:2]
with held(x,b) as outer:
    x.before_snapshot(take)
    with held(x,a) as inner:
        ck('distinct simultaneous handles',outer!=inner,True)
        os.lseek(inner,0,os.SEEK_SET)
        x.before_snapshot(take)
    x.before_snapshot(take)
x.before_snapshot(take)
ck('actual nested order',d['seen'],[((),()),((b,),()),((b,a),()),((b,a),(a,)),((b,a),(a,b))])
ck('no extra event for rewind',x.recorder.through,5)
expected=[('baseline',1),('read',1),('capture',1)]
for i in range(2,6):expected.extend((('change',i),('read',i),('capture',i)))
ck('per operation commit then capture',d['steps'],expected)
ck('no hold on clean order',d['invalid'],0)
z,initial,cb=test_boundary()
reject('read before baseline','not-live',z.before_snapshot,cb)
ck('no initial capture',initial['seen'],[])
print('Q2 PASS')

print('Q3')
# Failed acknowledgement must not fall back to the still present prior slot.
def good():return True
def fail():return False
def nohold():return True
old=d['slot']
before=len(d['seen'])
reject('failed commit','commit',x.lock.step,'read',fail,take)
ck('prior bytes still present',d['slot'],old)
ck('capture count unchanged',len(d['seen']),before)
reject('no reuse of prior slot','stopped',x.before_snapshot,take)
ck('sticky once',(x.lock.state,d['invalid'],len(d['seen'])),('failed',1,before))
y,other,unused_capture=test_boundary()
y.recorder.birth(root)
reject('capture failed','capture',y.before_snapshot,fail)
ck('capture failure holds',(y.lock.state,other['invalid']),('failed',1))
y,other,unused_capture=test_boundary()
y.recorder.birth(root)
reject('failure retained first','event-failed',y.recorder.failure,root,'open',a,-1,2)
ck('failure not projected',(other['journal'][-1].error,other['steps'],other['invalid']),
   (2,[('baseline',1)],1))
# Control transitions only, no final attestation or simulated tree exit.
w=B.Interlock(nohold)
w.step('baseline',good)
reject('early drain','terminal',w.step,'drain',good)
w=B.Interlock(nohold)
w.step('baseline',good)
w.step('last',good,good)
ck('last is not exit',w.state,'closing')
w.step('drain',good)
ck('one completion',w.state,'done')
reject('no second completion','stopped',w.step,'drain',good)
print('Q3 PASS')

print('Q4')
# Explicit absence of the authentication callback, no simulated positive source.
missing=[]
def hold():
    missing.append('hold')
    return True
reject('missing source','provider',B.Bridge,E,O,view=view,inventory=inv,root=root,
       append=list().append,cut=bytes,verify=None,publish_atomic=bytes,invalidate=hold)
ck('denied before publication',missing,['hold'])
ck('unmodified projection signature',tuple(inspect.signature(O.Projection.push).parameters),
   ('self','record','now','final'))
print('Q4 PASS')
for k in ref:raw(k)
print('RESULT: PASS')
