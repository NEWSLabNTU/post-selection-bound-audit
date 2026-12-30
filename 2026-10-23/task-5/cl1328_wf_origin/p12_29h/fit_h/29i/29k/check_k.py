"""Only 29K additions. A toy in process. No OS listener, subprocess, grant, real object or fit."""
import io,sys,os,importlib,hashlib
from types import ModuleType
from pathlib import Path,PurePosixPath
import numpy as np

D=Path(__file__).resolve().parent
T=D.parents[4]
sha=lambda x:hashlib.sha256(x).hexdigest()
STAGE='91d6144546573582bc5edbd9e3b80b4b0f60d1f78f42206e7792e98e4b384299'
MANIFEST='e7c04c383dfe1503ca6dfeb24529d1290af8b709107ea5b17d00416343579a3e'
def ck(key,want,got):
    print(key,'expected',want,'observed',got,'MATCH' if want==got else 'HOLD',file=out,flush=True)
    if want!=got:raise SystemExit(2)
def fail(key,want,f):
    code='accepted'
    try:f()
    except (ValueError,RuntimeError) as exc:code=str(exc)
    ck(key,want,code)
def loadas(name,path,b):
    obj=ModuleType(name)
    sys.modules[name]=obj
    obj.__file__=str(path)
    exec(compile(b,str(path),'exec'),obj.__dict__)
    return obj

def load():
    raw=(D/'WF_29K_STAGE.tsv').read_bytes()
    ck('new stage map',STAGE,sha(raw))
    data={}
    for n,row in enumerate(raw.decode().splitlines()[1:],1):
        f,g,h=row.split('\t')
        b=(T/f).read_bytes()
        ck('declared software member '+str(n),True,sha(b)==h and g not in data)
        data[g]=b
    ck('software only',32,len(data))
    module=loadas('entry_k_test',D/'worker_wf_k.py',(D/'worker_wf_k.py').read_bytes())
    # Exercise the exact package function against an in-memory POSIX tree with these source bytes.
    class Pc(PurePosixPath):
        def resolve(self,strict=True):return self
        def is_file(self):return str(self.relative_to('/stage')) in data
        def read_bytes(self):return data[str(self.relative_to('/stage'))]
    root,new,path,argv=module.ROOT,module.HERE,module.Path,sys.argv
    module.ROOT=Pc('/stage')
    module.HERE=module.ROOT/module.NEW
    module.Path=Pc
    sys.argv=[str(module.HERE/'worker_wf_k.py')]
    codes=module.package(MANIFEST)
    ck('runtime',31,len(codes))
    fail('external release mismatch','WF_METER',lambda:module.package('f'*64))
    data[module.METER]+=b' '
    fail('one changed byte','WF_METER',lambda:module.package(MANIFEST))
    data[module.METER]=data[module.METER][:-1]
    module.ROOT,module.HERE,module.Path,sys.argv=root,new,path,argv
    # The original meter path is the virtual install name. Never write into the common tree.
    loadas('measured_next',T/module.METER,data[module.METER])
    s=module.modules(codes)
    k=importlib.import_module('p12_29h.fit_h.29i.29k.sealed_k')
    ck('reader and common WF identity',True,k.wf is s.meter.w.wf_modules()[0])
    ck('reader binding',True,s.meter.CUSTODY==[module.NEW+'sealed_k.py',sha((D/'sealed_k.py').read_bytes())])
    return module,s,codes,k


def arr(values):
    b=io.BytesIO()
    np.savez(b,**values)
    return b.getvalue()


def toy(k,case):
    w=k.w
    key='toy-X'
    ac=w.canon
    sid=dict(recording_id=key,anchor_us=42,center_id='ego')
    wid=sha(ac(sid))
    leaf=wid+'.npz'
    sl=['ego']+[None]*31
    def agents(n):
        return {a:np.zeros((n,)+tail,dtype=dt) for a,tail,dt in zip(w.AGENT,
               ((21,39),(21,),(21,3),(3,)),(np.float32,np.bool_,np.float32,np.float32))}
    s0,cand=agents(32),agents(0)
    s0[w.AGENT[1]][0,20]=True
    maps=dict(zip(w.MAP,(np.zeros((384,30,29),np.float32),np.zeros((384,30),bool),np.array(0))))
    inputs=sha(ac((sl,w.array_hash(s0),w.array_hash(maps))))
    hist=w.array_hash({f'{pre}/{key}':v for pre,a in [('s0',s0),('candidate',cand),('map',maps)] for key,v in a.items()})
    files={}
    def put(name,raw):
        files[name]=raw
        return sha(raw)
    fixed=dict(F='/test/NEVER',stage='/test/stage',excluded='/test/excluded',cache='/test/history/INDEX.json')
    p=dict(F=sha(b'never opened'),stage=put(fixed['stage'],
            ac(dict(scenario_id=key,superset_index=0,sdc_id='ego'))+b'\n'+
            ac(dict(scenario_id='toy-Y',superset_index=1,sdc_id='ego'))),
            excluded=put(fixed['excluded'],ac(dict(scenario_id='toy-Y',superset_index=1))))
    d=sha(b'toy')
    common=dict(window_id=wid,vehicle_day=key,key=sid,slot_ids=sl,candidate_ids=[])
    hh=put('/test/history/'+leaf,arr({**{'s0_'+t:v for t,v in s0.items()},
         **{'cand_'+t:v for t,v in cand.items()},**maps}))
    cache=dict(schema='cl787-history-v1',slots=32,K=31,bindings={v:d for v in w.ORIGIN.split()},
        windows=[dict(common,coverage='original',history_sha256=hist,shard_sha256=hh)])
    p['cache']=put(fixed['cache'],ac(cache))
    roots={s:'/test/'+s+'/ledger' for s in w.SEEDS}
    r=k.R
    r.clear()
    code={z:put('/soft/wfledger/'+z+'.py',z.encode()) for z in ['ledger','adapter','storage','history']}
    ch=sha(ac(sorted((z+'.py',h) for z,h in code.items())))
    manifest={'F.json':p['F'],**{'wfledger/'+z+'.py':h for z,h in code.items()}}
    ids,meta,origin={},{},{}
    w.CODE_LOCK=sha(ac([p['F'],p['cache'],roots],True))
    for j,(s,root) in enumerate(roots.items()):
        arm=int(s)
        folder=root[:-7]
        origin[arm]=dict(F=folder)
        meta[arm]=dict(header=d,action_cache='/test/history',action_cache_index_sha256=p['cache'])
        ident=dict(checkpoint=d,source=d,config=d)
        model=dict(model='Wayformer',device='toy',torch='toy',precision='float32/highest',epoch=150,
                   deterministic=True,**{key+'_sha256':v for key,v in ident.items()})
        if case=='model' and j==0:model['source_sha256']=sha(b'bad')
        h=ac(dict(schema='cl787-ledger-v1',packing='formal',batch_size=128,model=model,
                  cache_sha256=p['cache'],code_sha256=ch,K=31,slots=32,store='full'))
        action=dict(kind='S0',slot=-1,candidate=-1,object_id=None,candidate_id=None)
        sig=put(root+'/'+leaf,arr(dict(trajectory=np.full((1,6,60,5),j,np.float32),
                 probability=np.array([[1,0,0,0,0,0]],np.float32),top1=np.zeros(1,np.int16))))
        item=dict(common,actions=[action],input_sha256=[inputs],shard_sha256=sig,batches=[[0,1]])
        idx=ac(dict(header_sha256=sha(h),windows=[item]))
        rows={f:dict(bytes=10,sha256=d) for f in k.FIVE[:3]}
        for kind,b in [('HEADER',h),('INDEX',idx)]:
            fixed[s[-2:]+'_'+kind]=root+'/'+kind+'.json'
            rows['ledger/'+kind+'.json']=dict(bytes=len(b),sha256=put(fixed[s[-2:]+'_'+kind],b))
        if j==0:
            if case=='size':rows['ledger/HEADER.json']['bytes']+=1
            if case=='outer':rows['HEADER.json']['sha256']=sha(b'other')
            if case=='index':files[root+'/INDEX.json']+=b'?'
            if case=='extra':rows['UNLISTED']={}
        if case=='shard' and j==2:files[root+'/'+leaf]+=b'?'
        seal=folder+'/SEAL.json'
        ident['F_seal']=put(seal,ac(dict(status='sealed',time='test',shards=1,files=rows)))
        ids[arm]=ident
        if case=='seal' and j==0:files[seal]+=b'?'
    for name,key,tab in [('binding','PINS',ids),('order_origin','SOURCE',meta),('facts','ORIGINS',origin)]:
        file='wayformer/'+name+'.py'
        manifest[file]=put('/soft/'+file,(key+'='+repr(tab)).encode())
    r.update(pins=p,manifest_pin=put('/soft/FILES.json',ac(manifest)),config_pin=p['F'],app='/soft',
             code=code,roots=roots,fixed=fixed,build='fiction')
    viewed=[]
    def access(path):
        if path not in files or path in viewed:raise AssertionError('not a synthetic member')
        viewed.append(path)
        return files[path]
    k.c._bytes=access
    k.process=lambda:(os.getpid(),sys.executable)
    k.wf.COUNTS=(2,1,1,0,0,0)
    return viewed,set(files)


def run():
    m,s,codes,k=load()
    for case,reason,total in [('seal','WF_DIGEST',12),('outer','WF_SEAL_REF',12),('extra','WF_SEAL_MEMBERS',12),
               ('size','WF_SEALED_SIZE',15),('model','WF_MODEL_REF',15),('index','WF_DIGEST',16),
               ('shard','WF_DIGEST',24),('permission','WF_RELEASE',0)]:
        viewed,_=toy(k,case)
        def authority():
            complete=k.policy()
            if case=='permission':del complete['seal']
            return dict(scope=k.PURPOSE,pid=os.getpid(),executable=sys.executable,manifest=k.R['manifest_pin'],
                     lock=k.w.CODE_LOCK,build=k.R['build'],complete_no_label=complete,
                     journal=lambda *a:None,release=MANIFEST)
        reader=k.Origin(k.Keeper(authority))
        fail('reject '+case,reason,reader.read_cell)
        ck('read frontier '+case,total,len(viewed))
    viewed,allowed=toy(k,'positive')
    # The new worker binds to the existing controller. Replace only PC context, OS boundary, and
    # the science workload after the genuine meter.take. Never create another process here.
    z=importlib.import_module('owner_next_r2')
    z._context=lambda:None
    from types import SimpleNamespace
    m.os=SimpleNamespace(getppid=lambda:37,environ={m.APPROVED:MANIFEST,m.CALLER:'37'})
    journal=io.BytesIO()
    def stub(cell,owner):
        def invoke(reader):
            def payload(take,fit,report):
                data,view,side=take()
                ck('meter and declared view',True,view is reader and side is None and fit is s.meter.fitted)
                ck('retained order',('toy-X',),data['axis'])
                ck('one common key',1,len(view.pins))
                ck('all seed reads and F0 shapes',[(q,1,(36,),j) for j,q in enumerate(('06','07','08'))],
                   [(q,len(rows[0]['actions']),rows[0]['x'].shape,int(rows[0]['top_m'][0,0,0])) for q,rows in data['seeds']])
                from types import SimpleNamespace
                return {q:(None,SimpleNamespace(fixed=None,profiled=None)) for q in z.COUNT}
            s.meter._job=payload
            return s.meter.wayformer(reader,{})
        owner(invoke)
        return 0
    s.worker=stub
    ck('29K callback with original Owner',0,m.worker(s,codes,MANIFEST,m.Journal(journal)))
    ck('unique members once',True,len(viewed)==len(allowed)==24 and set(viewed)==allowed)
    lines=journal.getvalue().decode().splitlines()
    ck('admin journal',50,len(lines))
    ck('in-memory completion',['24\tcomplete\tread','24\tcomplete\tconsume'],lines[-2:])
    ck('no identifier path or content',False,any('toy-' in v or '/' in v for v in lines))
    print('Synthetic only. No live process, site, original objects, credential, supervisor, fit or timing.',file=out)
    print('RESULT: PASS',file=out)
with (D/'records/check_k.txt').open('x',encoding='utf8',newline='\n') as out:run()
