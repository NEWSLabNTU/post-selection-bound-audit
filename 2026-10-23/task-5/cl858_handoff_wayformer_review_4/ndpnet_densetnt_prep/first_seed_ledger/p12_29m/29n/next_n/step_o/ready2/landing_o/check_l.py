from pathlib import Path
from hashlib import sha256
from types import SimpleNamespace as NS
from copy import deepcopy
from functools import partial
import stat
D=Path(__file__).resolve().parent
def eq(k,x,y):
    print(k,'observed',x,'expected',y)
    if x!=y:raise AssertionError(k)
def bytepin(path,pin):
    b=path.read_bytes()
    eq(path.name,sha256(b).hexdigest(),pin)
    return b
def load(path,pin):
    data=bytepin(path,pin)
    scope={'__name__':'fixture'}
    exec(compile(data,path.name,'exec'),scope)
    return NS(**scope)
def reject(k,f,r):
    try:f()
    except ValueError as e:eq(k,str(e),r)
    else:raise AssertionError(k)
def h(x):return sha256(str(x).encode()).hexdigest()
bytepin(D/'PLAN_L.txt','a0b1ec31a37cae033debf6bb802ab1c739c4d2559d085baaf0115de205e3e2f9')
J=load(D.parent/'join2.py','4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b')
F=load(D/'first_use.py','f48a49d26ff641c05a88c7fa40639ce6952bb8d57ac0283e82d6ecbaf848df93')
ref=dict(REF_SHA=h(0),INPUTS=dict(roster=h('native'),cache_sha=h('cache'),features_sha=h('features')))
locks=dict(landing=h(1),scripts={'FACTS.tsv':h(2)})
refs={}
items=[]
for seed in F.SEEDS:
    m,s=h('manifest/'+seed),h('stream/'+seed)
    locks[seed]=dict(manifest=m,receipt=h('r'+seed),readback=h('b'+seed))
    refs[seed]=dict(manifest_sha=m,payload=s)
    items.append(dict(seed=int(seed),manifest_sha256=m,sha256=s,manifest_bytes=20,bytes=20))
L=dict(request_sha=J.REQUEST,epoch='sample',observer='/x/o',reference='/x/r',landing='/x/l',
       reference_sha=h(0),landing_sha=h(1),files={},proofs={})
for i,r in enumerate(J.ROLES):
    L['files'][r]=dict(path='/x/f'+str(i),sha256=h(r))
    e={}
    if r.startswith('manifest/'):
        v=r.split('/')[1]
        e={k:dict(sha256=z,isolated_no_label=True) for k,z in
           [('source',h(2)),('receipt',h('r'+v)),('readback',h('b'+v))]}
    L['proofs'][r]=dict(sha256=h(r),epoch='sample',isolated_no_label=True,embedded=e)
calls=[]
def metadata(r,path,change=None):
    i=J.ROLES.index(r)
    calls.append(r)
    return NS(st_mode=stat.S_IFLNK if change=='link' else stat.S_IFREG,st_dev=3,
              st_ino=1 if change=='alias' else 1+i,st_size=21 if change=='length' else 20,st_mtime_ns=7)
def project(z=L,ref0=ref,change=None):
    return F.project(J,paired=(refs,items),reference=ref0,landing_pin=h(1),locks=locks,
                     listed=z,epoch='sample',metadata=partial(metadata,change=change))
bad=deepcopy(ref);bad['INPUTS']['roster']=h('changed')
reject('baseline',lambda:project(ref0=bad),'whole')
def modified(k,r,alter):
    z=deepcopy(L)
    alter(z)
    reject(k,lambda:project(z),r)
modified('mix','whole',lambda z:z['files']['stream/20261008'].update(sha256=h('stream/20261007')))
modified('unknown','whole',lambda z:z['proofs']['stream/20261008'].update(isolated_no_label=None))
modified('nested','embedded',lambda z:z['proofs']['manifest/20261008']['embedded']['receipt'].update(sha256=h('bad')))
modified('extra','scope',lambda z:z['files'].update(extra={}))
eq('metadata before coverage',len(calls),0)
w=project()
eq('ordered metadata',tuple(calls),J.ROLES)
eq('no historical ID',any('id' in v for v in L['files'].values()),False)
terms=dict(confirmed_row=('NDPNet',86400,34359738368,20,30))
z=deepcopy(L)
for i,r in enumerate(J.ROLES):z['files'][r]['id']=[3,1+i,20,7]
z.update(purpose='P12-NDPNet-F0-29',confirmed_row=list(terms['confirmed_row']),valid_from_ns=19,
         admitted_ns=20,valid_until_ns=25+J.WALL)
def check():return F.compare(J,z,w,terms,'sample',25)
eq('C6714 current',check(),J.ROLES)
z['files']['features']['id'][3]=6
reject('stale',check,'independent')
for change,reason in [('link','identity'),('alias','identity'),('length','length')]:
    reject(change,lambda:project(change=change),reason)
bytepin(D/'first_use.py','f48a49d26ff641c05a88c7fa40639ce6952bb8d57ac0283e82d6ecbaf848df93')
print('RESULT: PASS')
