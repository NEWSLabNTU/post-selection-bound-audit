"""P09 29H writer-only hand fixtures. No reader, observation RPC, restart or real input."""
from contextlib import redirect_stdout, redirect_stderr
from dataclasses import asdict, replace
from hashlib import sha256
from pathlib import Path
from types import ModuleType, SimpleNamespace as NS
import json
import sys
import traceback

D=Path(__file__).resolve().parent
T=D.parents[2]
R=D/'records'
PINS={
  "C807": [
    "cl1331_wf_nuplan_142/primary_29a/file29.py",
    "a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205"
  ],
  "C808": [
    "cl1331_wf_nuplan_142/primary_29a/connect29.py",
    "60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623"
  ],
  "C809": [
    "cl1331_wf_nuplan_142/primary_29a/resource_29g/resource29g.py",
    "5a200bfd044055cb382b8ca0497634c81e1d0b4a62ba526a903f37efa67d37f5"
  ],
  "C815": [
    "cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py",
    "054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b"
  ],
  "C816": [
    "cl1331_wf_nuplan_142/evidence_link_pc_1228/VERSIONS.json",
    "4bd34c2bff0507e7db8269e95d2fd37143c29796345fc0769465a900887969b8"
  ],
  "C817": [
    "cl1331_wf_nuplan_142/pc_parent_1228/parent.py",
    "0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd"
  ],
  "C822": [
    "cl1330_keyan10/wf/approval22/supplement_pc01/post.py",
    "be57e17ac04a14159acb7268e653cbe0b0663753a2eb3ddb0bde07fcc717d9d7"
  ],
  "C825": [
    "cl1331_wf_nuplan_142/pc_join_fault_1226/join_pc.py",
    "3b8c06247ea918a4b2a39b55e54b4b22c2739f0912bd53708180c83e2c805f38"
  ],
  "C828": [
    "wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/a13_22/host13.py",
    "a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38"
  ],
  "C829": [
    "cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/p7_pc/p7.py",
    "5fd547dccac625fa5c3438f5344d56f69feed6237f68becced18f604930d6499"
  ],
  "C832": [
    "cl1330_keyan10/wf/approval22/calibration_pc01/flow.py",
    "d7365fccccea4d741cf5b2819d4c31854a0ab9ca359eae989fc3ec3028e00cee"
  ],
  "C833": [
    "cl1331_wf_nuplan_142/primary_29a/writer_29d/writer29d_py39.py",
    "e6b345e1fb1efdd564a9cc0429123964cf693f930b5e9031082eae24eefbc300"
  ],
  "C834": [
    "cl1331_wf_nuplan_142/primary_29a/writer_29d/budget29d_py39.py",
    "6d1ecf5474cf1f77145e2670c9839ace08a583064b5101cf7a390f7b2ce6d4fa"
  ],
  "C840": [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/host29h.py",
    "0bf6f698d1a90ae9a98bcbaabf81fba9d3c8b8a84b5b97fbf747204305c82525"
  ]
}
KINDS=('primary','prior','forced','bilateral')
BODIES=dict(primary=b'PC29H-A',prior=b'pc-prior',forced=b'pc-forced',bilateral=b'pc-bilateral')
SEEDS=(20261006,20261007,20261008)


def check(label,observed,expected):
    print(label,'observed=',repr(observed),'expected=',repr(expected),flush=True)
    if observed!=expected:
        raise AssertionError(label)


def sha(x):
    return sha256(x).hexdigest()


def canon(x):
    return json.dumps(x,sort_keys=True,ensure_ascii=True,allow_nan=False,
                      separators=(',',':')).encode('ascii')


def raw(key):
    path,pin=PINS[key]
    data=(T/path).read_bytes()
    check(key,sha(data),pin)
    return data


def load(key,name):
    code=raw(key)
    m=sys.modules[name]=ModuleType(name)
    m.__file__=str(T/PINS[key][0])
    m.__package__=name.rpartition('.')[0]
    exec(compile(code,m.__file__,'exec'),m.__dict__)
    return m


def require(flag):
    if not flag:
        raise AssertionError('hand fixture')


class Lost(Exception):
    pass


def metadata(directory):
    # Names and file identity only, never open the writer's receipts.
    result={}
    for path in directory.iterdir():
        st=path.lstat()
        result[path.name]=(st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns)
    return result


def cases():
    import numpy as np
    budget=load('C834','budget29d_py39')
    load('C809','resource29g')
    load('C833','writer29d_py39')
    load('C807','file29')
    load('C808','connect29')
    service=load('C815','service_link')
    versions=raw('C816')
    parent=load('C817','parent')
    post=load('C822','post')
    flow=load('C832','flow')
    wire=load('C825','wire')
    p7=load('C829','p7')
    # Provide only the Host dependencies needed before and at its first callback.
    pc=sys.modules['pc']=ModuleType('pc')
    pc.__path__=[]
    pc.adapter=sys.modules['pc.adapter']=ModuleType('pc.adapter')
    pc.adapter.day=NS(SYSTEMS=SEEDS,CITIES=('c',))
    pc.adapter.need=require
    pc.adapter.digest=sha
    pc.adapter.DELTA=p7.DELTA
    pc.adapter.menu=lambda win,n:require(n==0 and len(win['actions'])==1)
    pc.a13_r2=NS(validate=lambda roster,rows:require(tuple(roster)==('d',)))
    pc.join22=NS()
    host=load('C828','pc.host13')
    api=load('C840','host29h')
    day=b'pc-day'
    def binding():
        return service.Binding(service.DOMAIN,'pc-p09-29h',29,sha(b'pkg'),
            sha(canon([['w','x']])),sha(day),tuple((s,sha(str(s).encode())) for s in SEEDS),
            service.version_pairs(versions),tuple((k,'toy-'+k) for k in service.EXTERNAL),
            'pc-writer','pc-reader')

    def canned(case):
        # Fixed in advance without access to a directory, put return or writer reference.
        b=binding()
        ident=sha(canon(asdict(b)))
        replies={}
        for k,data in zip(KINDS,(b'PC29H-A',b'pc-prior',b'pc-forced',b'pc-bilateral')):
            if case=='swap' and k=='primary':
                data=b'PC29H-B'
            tag=sha(canon([ident,k,sha(data),len(data)]))
            replies[k]=(b,k,tag,sha(data),data)
        return replies

    def one(case,expected_error):
        print('CASE',case,flush=True)
        replies=canned(case)
        if case=='swap':
            normal=canned('normal')['primary']
            other=replies['primary']
            check('single octet and recomputed marker',
                  (len(other[4]),sum(x!=y for x,y in zip(normal[4],other[4])),
                   other[2]!=normal[2],other[3]!=normal[3]),(7,1,True,True))
        directory=R/('world_'+case)
        directory.mkdir()
        events=[]
        held={}
        auth=binding()
        scope=parent.Scope('pc-p09-29h',29,sha(b'pkg'),sha(canon([['w','x']])),sha(day),
                           (('w','x','r','c','d','v','t',()),))
        order=api.Assignment(auth,str(directory),'cut',budget.Shape(1,1,0,30,1,0))
        z=dict.fromkeys(budget.STAGES,0)
        writer=dict(scope='cut',operator='pc-writer',ram='M',disk='V',reuse=[],ptr=8,unit=256,
            pools={k:dict(base=0,free=10**7,charged=[],promises=[]) for k in ('M','V')},
            days=dict(D0=1,D1=1,D2=0),lengths=dict.fromkeys(KINDS,64),
            workspace=z,ram_extra=z,disk_extra=z)
        rb=dict(scope='cut',operator='pc-reader',ram='M',disk='V',ram_extra=z,disk_extra=z)
        installed={'host':(host,PINS['C828'][1]),'p7':(p7,PINS['C829'][1])}
        if case=='module':
            installed['p7']=(p7,'0'*64)
        if case=='margin':
            writer['pools']['M']['free']=0
        if case=='cap':
            writer['lengths']['primary']=6
        row=dict(key='w',recording='r',city='c',day='d',vehicle='v',date='t',excess=0)
        win=dict(window_id='x',candidate_ids=(),actions=[{}])
        def pack(s):
            refs={k:dict(acted=np.array([False]),score=np.zeros(1),tau=np.zeros(1),
                slot=np.zeros(1,np.int64),T=np.zeros(1),action_index=np.array([-1],np.int64),
                source='mock',source_grid='mock') for k in p7.POL}
            return dict(system=s,ledger_sha=sha(str(s).encode()),metadata={'rows':[row]},
                windows=[win],private=dict(window_id=('x',),v0=np.zeros(1),first_round=refs))
        packs={s:pack(s) for s in SEEDS}
        ex=canon(dict(schema='wf-exposure-22',rows=[dict(key='w',flags={'date_seen_dev':False})]))
        inputs=NS(comparison=None,actual=None,roster={'d':dict(city='c',date_seen_dev=False)},
            exposure_bytes=ex,exposure_sha=sha(ex),exposure=NS(digest=sha,canonical=canon,
            validate=lambda r:require(len(r)==1),FIELDS=('key',)),
            same_pass=NS(make=lambda *a:NS()),isolation=None,core=None,report=None)

        class Registered:
            def __init__(self,d,dh,packages,*,comparison,actual,full_actions,s3):
                require(d==day and dh==sha(day) and packages is packs)
                events.append('registered')
                self.packages=packages
                self.next=0
                self.keys=('w',)
                self.rows={s:packages[s]['metadata']['rows'] for s in SEEDS}
                self.issues={s:[None] for s in SEEDS}
                self.coverage={'cities':{'c':{'requested':1}}}
                self.full_actions=full_actions
            def push(self,key,pred,y,ok,*,mask30,reason):
                for s in SEEDS:
                    m=np.zeros((1,3),np.float64)
                    m.flags.writeable=False
                    self.full_actions(s,0,key,m,None)
                    events.append('callback')
                self.next+=1
        pc.join22.Registered=Registered

        def emit(push):
            events.append('emit')
            pred={s:(np.zeros((1,6,30,2),np.float32),np.ones((1,6),np.float32),
                     np.zeros(1,np.int16)) for s in SEEDS}
            push('w',pred,np.zeros((30,2)),True,mask30=np.ones(30,bool))

        class Batch:
            # No scoring or finish. Exercise the real parent with a minimal opaque return.
            def __init__(self,*args):
                self.fatal=None
            def run(self,proxy,h,**kw):
                check('same callback and borrowed row',
                      (type(h) is host.Host,h.main.full_actions is h.p7,
                       len(proxy.rows),len(proxy.metrics)),(True,True,1,3))
                def short(host,commit,predictions,after_host,adapter):
                    ref=commit('primary')
                    events.append('advanced')
                    return (((ref,'ok'),'ok'),'ok')
                prior,_=proxy.complete(h,operations=(),choice=NS(complete=short),
                    commit=kw['commit'],predictions=None,after_host=None,adapter=None)
                return prior,dict(label='pc',forced=None,bilateral=None)

        lib=NS(parent=parent,flow=flow,post=post,bands=NS(v2=None),
            wire=NS(SEEDS=SEEDS,header=wire.header,check_order=wire.check_order,Batch=Batch),
            joint=None,daily3=None,link=None,sections=None,six=None,core=None,join=None,choice=None)
        def current(a,stage,bill):
            require(a is order and bill['issuance']=='NOT_ISSUED')
            events.append(stage)
            return not ((case=='denied' and stage=='before_attempt') or
                        (case=='expired' and stage=='install'))
        def enter(sc):
            require(sc is scope)
            events.append('occupied')
            return NS(binding=replace(auth),valid=lambda b,stage:b==auth,
                      release=lambda:events.append('release'))
        site=NS(identity='pc-writer',host=host,p7=p7,inputs=inputs,enter=enter,
            encode=lambda kind,obj:BODIES[kind],ret=NS(save=None),means=NS(MENUS=(),save=None),
            open_new=None,open_means=None,check_saved=None,predictions=NS(check=None),scale=None)
        def lookup(b,k):
            require(b==auth and b is not replies[k][0])
            events.append('rpc.'+k)
            if k=='primary':
                held.update(metadata(directory))
                check('already committed names',sorted(held),['attempt','primary.body','primary.commit'])
                check('submitted length',held['primary.body'][2],7)
                if case=='lost':
                    raise Lost('reply lost')
            return replies[k]
        reader=NS(identity='pc-reader' if case!='reader' else 'pc-writer',lookup=lookup)
        observed=replace(auth,generation=30) if case=='generation' else replace(auth)
        lane=api.Host241()
        got=None
        try:
            lane.use(lib,scope,packs,day,versions,observed,site,emit,order=order,
                     current=current,installed=installed,reader=reader,host_budget=writer,
                     read_budget=rb)
        except (api.Stop,parent.Stop,service.Mismatch,Lost) as exc:
            got=(type(exc),str(exc))
        check('decision',got,expected_error)
        print('trace',events)
        check('one-use instance retained',lane._once.locked(),True)
        pending=case in ('swap','lost')
        pre=case in ('denied','module','reader','generation','margin')
        modes=('RETURNED','bilateral',True) if case=='normal' else (
            ('HOLD_AFTER_CREATE','primary',True) if pending else ('HOLD_BEFORE_WRITE',None,False))
        check('terminal state',(lane.state,lane.last_write,lane.create_returned),modes)
        check('accounting',lane.lengths,dict(primary=7,prior=8,forced=9,bilateral=12)
              if case=='normal' else None)
        check('occupation and return',(events.count('occupied'),events.count('release')),
              (0,0) if pre else (1,1))
        if not pre and case!='expired':
            check('before first window',events[:10],
                  ['before_attempt','enter','occupied','install','registered','emit','push',
                   'callback','callback','callback'])
        else:
            check('no push','emit' in events,False)
        expected=[]
        if case=='normal':
            for k in KINDS:
                expected.extend(['write.'+k,'read.'+k,'lookup.'+k,'rpc.'+k,'confirmed.'+k])
                if k=='primary':
                    expected.append('advanced')
        if pending:
            expected=['write.primary','read.primary','lookup.primary','rpc.primary']
        check('sequence',[s for s in events if s=='advanced' or s.startswith(
            ('write.','read.','lookup.','rpc.','confirmed.'))],expected)
        end=metadata(directory)
        names=[] if pre else ['attempt']
        for k in (KINDS if case=='normal' else (('primary',) if pending else ())):
            names.extend([k+'.body',k+'.commit'])
        check('retained set',sorted(end),sorted(names))
        if pending:
            check('pending files unchanged by metadata',end==held,True)
        print('OK',case)

    one('normal',None)
    one('swap',(parent.Stop,'returned identity'))
    one('lost',(Lost,'reply lost'))
    one('generation',(api.Stop,'binding'))
    one('reader',(api.Stop,'principals'))
    one('module',(api.Stop,'loaded p7'))
    one('denied',(api.Stop,'authority'))
    one('margin',(api.Stop,'budget'))
    one('expired',(service.Mismatch,'lease expired'))
    one('cap',(api.Stop,'encoded budget'))
    print('P09 WRITER 29H SYNTHETIC ONLY PASS')


if __name__=='__main__':
    with (R/'cases29h.txt').open('x',encoding='utf-8') as out, redirect_stdout(out), redirect_stderr(out):
        try:
            cases()
        except BaseException:
            traceback.print_exc()
            raise
