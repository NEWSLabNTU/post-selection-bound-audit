"""PC-only tests of new P09 admission and evidence boundaries. No scoring or reader."""
from contextlib import redirect_stdout, redirect_stderr
from dataclasses import asdict, replace
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace as NS, ModuleType
import json
import sys
import traceback


D=Path(__file__).resolve().parent
T=D.parents[3]
R=D/'records'
PINS={
  "C884": [
    "cl1331_wf_nuplan_142/primary_29a/file29.py",
    "a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205"
  ],
  "C885": [
    "cl1331_wf_nuplan_142/primary_29a/connect29.py",
    "60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623"
  ],
  "C886": [
    "cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py",
    "054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b"
  ],
  "C887": [
    "cl1331_wf_nuplan_142/evidence_link_pc_1228/VERSIONS.json",
    "4bd34c2bff0507e7db8269e95d2fd37143c29796345fc0769465a900887969b8"
  ],
  "C888": [
    "cl1331_wf_nuplan_142/pc_parent_1228/parent.py",
    "0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd"
  ],
  "C890": [
    "cl1331_wf_nuplan_142/primary_29a/writer_29d/writer29d_py39.py",
    "e6b345e1fb1efdd564a9cc0429123964cf693f930b5e9031082eae24eefbc300"
  ],
  "C891": [
    "cl1331_wf_nuplan_142/primary_29a/writer_29d/budget29d_py39.py",
    "6d1ecf5474cf1f77145e2670c9839ace08a583064b5101cf7a390f7b2ce6d4fa"
  ],
  "C892": [
    "cl1331_wf_nuplan_142/primary_29a/resource_29g/resource29g.py",
    "5a200bfd044055cb382b8ca0497634c81e1d0b4a62ba526a903f37efa67d37f5"
  ],
  "C900": [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/host29h.py",
    "6478df60a0acfb63f4cdda2688b15fa3dc74280b6646a1ad959599873016dc65"
  ]
}
SEEDS=(20261006,20261007,20261008)
USES=('primary','prior','forced','bilateral')


def check(key,x,y):
    print(key,'observed=',repr(x),'expected=',repr(y),flush=True)
    if x!=y:
        raise AssertionError(key)


def sha(x):
    return sha256(x).hexdigest()


def enc(x):
    return json.dumps(x,ensure_ascii=True,sort_keys=True,allow_nan=False,
                      separators=(',',':')).encode('ascii')


def source(key,name=None):
    rel,h=PINS[key]
    x=(T/rel).read_bytes()
    check(key,sha(x),h)
    if name is None:
        return x
    mod=sys.modules[name]=ModuleType(name)
    mod.__file__=str(T/rel)
    exec(compile(x,mod.__file__,'exec'),mod.__dict__)
    return mod


class Interrupt(Exception):
    pass


def main():
    import numpy as np
    bt=source('C891','budget29d_py39')
    source('C892','resource29g')
    source('C890','writer29d_py39')
    source('C884','file29')
    source('C885','connect29')
    svc=source('C886','service_link')
    ver=source('C887')
    parent=source('C888','parent')
    api=source('C900','host29h')
    soft=tuple(sorted((k,v['sha256']) for k,v in json.loads(ver).items()))
    day=b'fiction'
    def binding():
        return svc.Binding('Wayformer/nuPlan/7b','edge-pc',1,'pack','keys',sha(day),
            tuple((s,'version-'+str(s)) for s in SEEDS),soft,
            tuple((k,'mock-'+k) for k in svc.EXTERNAL),'pc-writer','pc-reader')

    base=binding()
    scope=parent.Scope('edge-pc',1,'pack','keys',sha(day),(('f',),))
    shape=bt.Shape(1,1,0,30,1,0)
    zeros=dict.fromkeys(bt.STAGES,0)
    wb=dict(scope='t',operator='pc-writer',ram='ram',disk='disk',reuse=[],ptr=8,unit=512,
            pools={k:dict(base=0,free=10**8,charged=[],promises=[]) for k in ('ram','disk')},
            days=dict(D0=1,D1=1,D2=0),lengths=dict.fromkeys(USES,32),
            workspace=zeros,ram_extra=zeros,disk_extra=zeros)
    rb=dict(scope='t',operator='pc-reader',ram='ram',disk='disk',ram_extra=zeros,disk_extra=zeros)

    # Minimal inert host for control flow only. Never call a production score or a reader.
    class Host:
        def __init__(self,day,day_sha,packages,**kw):
            self.main=NS(packages=packages,next=0,keys=('f',))

    class Capture:
        def __init__(self,module):
            self.rows=[]
            self.metrics=[]
            self.spent=False
            self.errors={}
        def push(self,h,key,by_seed,xy,ok,*,mask30,reason):
            self.rows.append(dict(key=key,mask30=mask30,target_xy=xy,predictions_by_seed=by_seed))
            self.metrics.extend((s,0,key,xy) for s in SEEDS)
            h.main.next+=1
        def complete(self,h,*,operations,commit,predictions):
            self.spent=True
            try:
                primary=commit('opaque')
                predictions.check(None)
                return (((primary,None),None),None)
            finally:
                self.rows.clear()
                self.metrics.clear()

    class Batch:
        def __init__(self,*a):
            self.fatal=None
        def run(self,proxy,h,**kw):
            prior=proxy.complete(h,operations=(),commit=kw['commit'],predictions=kw['predictions'])
            return prior,dict(label='hand',forced=None,bilateral=None)

    def emit(push):
        x=np.zeros(1,dtype=np.uint8)
        x.flags.writeable=False
        push('f',{s:(x,x,x) for s in SEEDS},x,True,mask30=x)

    modules=dict(host=NS(Host=Host),p7=NS(P7=object))
    installed={'host':(modules['host'],api.HOST),'p7':(modules['p7'],api.P7)}
    args=NS(**dict.fromkeys(('comparison','actual','roster','exposure_bytes','exposure_sha',
                           'exposure','same_pass','isolation','core','report')))
    wire=NS(header=lambda m,w:(m,),check_order=lambda a,b:check('fake header',a,b),
            SEEDS=SEEDS,Batch=Batch)
    lib=NS(wire=wire,parent=parent,flow=NS(keys=lambda p:'keys'),post=NS(Capture=Capture),
           bands=NS(v2=None),joint=None,daily3=None,link=None,sections=None,six=None,
           core=None,join=None,choice=None)
    def packs():
        return {s:dict(system=s,ledger_sha='version-'+str(s),metadata=dict(rows=('f',)),
                       windows=[{'actions':[0]}]) for s in SEEDS}

    def drive(label,*,auth=base,seen=None,sc=scope,packets=None,reject=None,cut=None,
              evidence=(None,None,None),rpc=()):
        print('CASE',label,flush=True)
        # Every case has its own imaginary namespace. No writer artifact is opened for read.
        path=R/('unit_'+label)
        path.mkdir()
        order=api.Assignment(auth,str(path),'t',shape)
        trace=[]
        calls=[]
        preset=binding()
        ident=sha(enc(asdict(preset)))
        replies={}
        for k in USES:
            raw=('fake-'+k).encode()
            marker=enc([ident,k,sha(raw),len(raw)])
            replies[k]=(preset,k,sha(marker),sha(raw),raw)

        def lookup(auth,kind):
            calls.append(kind)
            if cut=='rpc.'+kind:
                raise Interrupt(cut)
            return replies[kind]

        def guard(o,stage,bill):
            trace.append(stage)
            if stage==cut:
                raise Interrupt(stage)
            return True

        def release():
            trace.append('release')
            if cut=='release':
                raise Interrupt('release')

        reader=NS(identity='pc-reader',lookup=lookup)
        site=NS(identity='pc-writer',**modules,inputs=args,
            enter=lambda sc:NS(binding=auth,valid=lambda b,k:True,release=release),
            encode=lambda k,v:('fake-'+k).encode(),ret=NS(save=None),means=NS(MENUS=(),save=None),
            open_new=None,open_means=None,check_saved=None,predictions=NS(check=lambda r:None),scale=None)
        lane=api.Host241()
        got=None
        try:
            lane.use(lib,sc,packs() if packets is None else packets,day,ver,
                     binding() if seen is None else seen,site,emit,
                     order=order,current=guard,installed=installed,reader=reader,
                     host_budget=wb,read_budget=rb)
        except (api.Stop,Interrupt) as e:
            got=(type(e).__name__,str(e))
        want=('Stop',reject) if reject else (('Interrupt',cut) if cut else None)
        check('outcome',got,want)
        check('confirmed,pending,witness',(lane.last_confirmed,lane.pending,lane.last_witness),
              evidence)
        check('lookup sequence',tuple(calls),rpc)
        check('enter/release',(trace.count('enter'),trace.count('release')),
              (0,0) if reject else (1,1))
        check('attempt exists',(path/'attempt').exists(),not reject)
        if reject:
            check('no issue entries',tuple(path.iterdir()),())
        else:
            print('guard evidence',trace)
        print('OK',label)

    # These limits come from the dispatch and the frozen order of the four stores.
    check('exact original encoding',api._encoded(base)==enc(asdict(binding())),True)
    drive('ok',evidence=('bilateral',None,'meter.returned'),rpc=USES)
    drive('auth_true',auth=replace(base,generation=True),reject='generation type')
    drive('seen_true',seen=replace(base,generation=True),reject='generation type')
    drive('scope_true',sc=replace(scope,generation=True),reject='scope generation type')
    drive('blank_principal',auth=replace(base,reader_id=' '),reject='identity')
    drive('empty_batch',seen=replace(base,batch=''),reject='identity')
    drive('empty_scope_key',sc=replace(scope,key_sha=''),reject='scope identity')
    drive('diff_bytes',seen=replace(base,external=base.external[:-1]+(
        (base.external[-1][0],'other'),)),reject='binding')
    for i,s in enumerate(SEEDS):
        def changed(pair):
            return replace(base,systems=base.systems[:i]+(pair,)+base.systems[i+1:])
        v=base.systems[i][1]
        drive('system_'+str(i),auth=changed((float(s),v)),reject='system identity')
        drive('empty_'+str(i),seen=changed((s,'')),reject='versions')
        drive('type_'+str(i),auth=changed((s,1)),reject='versions')
        pack=packs()
        pack[s]['system']=float(s)
        drive('pack_'+str(i),packets=pack,reject='members')

    # Keep the original parent, Writer.confirmed ordering and meter. Interrupt only one
    # checkpoint each. A successful lookup or a seen compare callback is NOT acceptance.
    drive('compare_entry',cut='confirmed.primary',
          evidence=(None,'primary','confirmed.primary'),rpc=USES[:1])
    drive('post_primary',cut='predictions',
          evidence=('primary',None,'predictions'),rpc=USES[:1])
    drive('after_prior_put',cut='read.prior',
          evidence=('primary','prior','read.prior'),rpc=USES[:1])
    drive('before_forced',cut='prepare.forced',
          evidence=('prior',None,'prepare.forced'),rpc=USES[:2])
    drive('forced_guard',cut='confirmed.forced',
          evidence=('prior','forced','confirmed.forced'),rpc=USES[:3])
    drive('last_rpc',cut='rpc.bilateral',
          evidence=('forced','bilateral','lookup.bilateral'),rpc=USES)
    drive('final_uncertain',cut='release',
          evidence=('forced','bilateral','confirmed.bilateral'),rpc=USES)
    print('P09 EDGE WRITER ONLY SYNTHETIC PASS')


if __name__=='__main__':
    with (R/'cases_edge.txt').open('x',encoding='utf-8') as out, redirect_stdout(out), redirect_stderr(out):
        try:
            main()
        except BaseException:
            traceback.print_exc()
            raise
