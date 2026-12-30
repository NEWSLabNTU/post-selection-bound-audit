"""P06 29H, only assigned PC sources. No references followed."""
from pathlib import Path
import sys,hashlib,json,re
W=Path(__file__).resolve().parent
T=W.parents[2]
P=T/'cl1332_mtr_nuplan_118'
D=P/'exec/dev0607_gate26_pc01'
pins={
 "C4406": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json",
  "0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"
 ],
 "C4407": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C3323": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
  "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C4606": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C4807": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json",
  "0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd"
 ],
 "C4810": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/request_h_r2.py",
  "453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1"
 ],
 "C4811": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/parse_h.py",
  "a59483fb93a49cd89baad4aea0825158c3101b0cd84cb755a8030d0f6af59343"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/accept_h.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def read(k):
        path,pin=pins[k]
        f=T/path
        eq(k+' exists',f.is_file(),True)
        b=f.read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b.decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=read(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return read(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    from types import SimpleNamespace as Obj,ModuleType
    from copy import deepcopy
    import traceback
    pins.update(C4813=(str(W/'PLAN_P06_29H.md'),sys.argv[2]),C4814=(str(W/'CLAIMS_PLAN_P06_29H.txt'),sys.argv[3]))
    def raw(k):
        path,value=pins[k]
        b=(T/path).read_bytes()
        eq('bytes '+k,sha(b),value)
        return b
    def program(k):
        if k not in ('C4810','C4811'):raise AssertionError('29H only')
        module=ModuleType(k)
        exec(compile(data[k],k,'exec'),module.__dict__)
        return module
    def fixed(value):
        return json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()+b'\n'
    def tag(word):return sha(('fixture/'+word).encode())
    def origin(kind):return 'test-source-'+kind
    def example(kind,body=None,state='OBSERVED',code=None):
        packet=None if body is None else dict(scope=scope,recipient='MTR nuPlan 118 原岗',
                                              kind=kind,origin=origin(kind),body=body)
        return dict(template=pins['C4807'][1],kind=kind,origin=origin(kind),synthetic=True,
                    state=state,code=code,packet=packet)
    def receipt(kind,example,framing=None):
        # Hand-constructed reference, never derived from the observed callback output.
        wanted=example['packet']
        ref=dict(origin=origin(kind),group='test-group',receipt=tag(kind+'-wrapper'),
                 projection=None if wanted is None else sha(fixed(wanted)))
        return dict(target='241',kind=kind,template=pins['C4807'][1],source=pins['C4810'][1],
                    exit_code=0,observed_ns=3000,synthetic=True,reference=ref,
                    frame_sha256=sha(fixed(example) if framing is None else framing))
    def parse(k,frame,proof,**changes):
        args=dict(template=data['C4807'],request_source=data['C4810'],receiver_source=data['C4407'],
                  route=route,admin=admin,desk=desk,synthetic=True)
        args.update(changes)
        return pc.parse_one(k,frame,proof,**args)
    def status(k,state,code=None):return dict(kind=k,state=state,code=code)
    class IO:
        def __init__(self,fault):
            self.fault=fault
            self.round=0
            self.n=0
        def directory(self,p,parent):
            self.n+=1
            if self.fault=='error':raise ArithmeticError('private_marker')
            if not parent:
                if p!=control:raise AssertionError('control')
                if self.fault=='control':raise FileNotFoundError
                return 71
            j=[parents['home'],parents['evo']].index(p)
            return 71+j,901+j,'259:'+str(j),50+j-self.round,4096
        def resolve(self,p):
            for j in [0,1]:
                base='/sys/devices/test'+str(j)
                if p=='/sys/dev/block/259:'+str(j):return base+'/ns'
                if p==base+'/ns/device':return base
                if p==base+'/ns/device/subsystem':return '/sys/class/nvme'
            raise AssertionError('unknown device')
        def text(self,p):
            for j in [0,1]:
                root='/sys/devices/test'+str(j)+'/ns/'
                if p==root+'partition':raise FileNotFoundError
                if p==root+'dev':return '259:'+str(j)
                if p==root+'device/transport':return 'pcie'
                if p==root+'wwid':return 'eui.'+'ab'[j]*16
                if p==root+'stat':return '0 0 0 0 0 0 '+str(11+j+3*self.round)+' 0 0 0 0'
            raise AssertionError('unknown attribute')
        def now(self):return (1000,2000)[self.round]
        def pause(self,n):
            if n!=0.000001:raise AssertionError('wrong gap')
            self.round+=1
    def disk(fault=''):
        io=IO(fault)
        files={'receive06.py':data['C4407'],'disks06.py':data['C4606']+(b' ' if fault=='source' else b'')}
        result=req.collect_disks(template,files,origin(dk),interval_s=None if fault=='gap' else 0.000001,io=io)
        return result,io.n
    def software(fault=''):
        measured=[]
        visited=[]
        def present(path,directory):
            visited.append(path)
            if directory:return path==bundle and fault!='directory'
            return path in allowed and not (fault=='member' and path.endswith('/order_gate.py'))
        def measure(path):
            measured.append(path)
            return deepcopy(runtime)
        ctx=Obj(compatible=lambda:True,clear=lambda:True,present=present)
        stub=Obj(measure=measure) if fault!='mixed' else None
        files={name:data[k] for name,k in [('receive06.py','C4407'),('runtime06.py','C4607'),
                                            ('01_s06_f3.in','C3206'),('witness.py','C3201')]}
        deployed={'unknown':None,'undeployed':False}.get(fault,True)
        result=req.collect_runtime(template,files,origin(sw),deployed=deployed,context=ctx,stub=stub)
        return result,(len(visited),len(measured))
    try:
        pair('C4813','C4814')
        data={k:raw(k) for k in pins if k not in ('C4813','C4814')}
        req,pc=program('C4810'),program('C4811')
        template=data['C4807']
        cfg=req.review(template)
        first=json.loads(data['C3206'])['spec_template']
        pre=json.loads(data['C3323'])['scope_only']
        base=json.loads(data['C4406'])
        scope=dict(step='01_s06_f3',seed=20261006,purpose='minimum_usability_gate')
        dk,sw='disks','runtime_observed'
        parents,control,bundle,python=pre['parents'],first['control'],first['bundle'],pre['interpreter']
        route=dict(parents=parents,control=control,bundle=bundle,interpreter=python)
        desk=Obj(PARENTS=parents)
        eq('H1 step',(cfg['scope'],first['step'],first['mode'],first['seed'],first['split']),
           (scope,'01_s06_f3','f3',20261006,'dev'))
        eq('H1 fixed roles',(cfg['target'],cfg['collector'],cfg['independent_reviewer']),
           ('241',base['recipient'],'统筹'))
        eq('H1 unissued',[cfg[k] for k in ('state','transport','approval','slot','request_bytes')],
           ['PC_REVIEW_ONLY',None,None,None,None])
        eq('H1 bindings',cfg['bindings']=={Path(pins[k][0]).name:pins[k][1] for k in
           ('C4406','C4407','C3201','C3323','C3206','C4606','C4607')},True)
        eq('H1 original route',cfg['branches']=={
           dk:dict(parents=parents,control=control,callback='disks06.disks',interval_s=None,rounds=2),
           sw:dict(interpreter=python,bundle=bundle,worker_environment='01_s06_f3.in#worker_template',
                   callback='runtime06.runtime_observed',measurement='witness.measure',deployment=None)},True)
        try:req.original(template.replace(b'01_s06_f3',b'02_s06_f3',1),{'receive06.py':data['C4407']},'receive06.py')
        except req.Invalid as exc:why=str(exc)
        else:why='accepted'
        eq('H1 changed step',why,'template')

        def volume(k,dev,symbol,free,written):
            return dict(resolved=parents[k],directory=True,writable=True,searchable=True,
                        st_dev=dev,underlying=[sha(symbol*16)],f_bavail=free,f_frsize=4096,write_sectors=written)
        before=dict(at_ns=1000,parents=dict(home=volume('home',71,b'a',50,11),evo=volume('evo',72,b'b',51,12)))
        after=dict(at_ns=2000,parents=dict(home=volume('home',71,b'a',49,14),evo=volume('evo',72,b'b',50,15)))
        dv=example(dk,dict(rounds=[before,after],control=control,control_dev=71))
        src='scoring_entries access_io f3_inputs mtr_binding preconditions order_gate packing_gate registered_scores'
        members={name:name+'.py' for name in src.split()}
        members['wfledger']='wfledger/__init__.py'
        for name in 'scoring storage history ledger radii packing'.split():
            members['wfledger.'+name]='wfledger/'+name+'.py'
        def rec(p,h):return dict(path=p,real=p,sha256=h)
        allowed={bundle+'/'+rel for rel in members.values()}
        modules={name:rec(bundle+'/'+path,first['members'][path]) for name,path in members.items()}
        for name in 'numpy h5py cl149_gate cl131 cl131.common cl131.scoring'.split():
            modules[name]=rec('/virtual/'+name,tag(name))
        runtime=dict(host='virtual',versions=dict(python='fake-3',numpy='fake-n',h5py='fake-h'),
                     modules=modules,python=rec(python,tag('python')))
        rv=example(sw,runtime)
        admin=Obj(MODULES=tuple(modules),amount=lambda v:type(v) is int and v>=0,
                  digest=lambda v:type(v) is str and re.fullmatch('[0-9a-f]{64}',v) is not None,
                  pin=lambda obj:sha(fixed(obj)),text=lambda v:type(v) is str and bool(v.strip()))
        db,dn=disk()
        rb,rn=software()
        dp,rp=receipt(dk,dv),receipt(sw,rv)
        eq('H2 disk frame and target count',(db==fixed(dv),dn),(True,6))
        eq('H2 disk handoff',parse(dk,db,dp),status(dk,'STRUCTURE_ONLY'))
        eq('H3 software frame and stub counts',(rb==fixed(rv),rn),(True,(16,1)))
        eq('H3 software handoff',parse(sw,rb,rp),status(sw,'STRUCTURE_ONLY'))
        disk_cases=[('source','HOLD','source_binding',0),('gap','MISSING','interval_absent',0),
                    ('control','MISSING','control_missing',3),('error','HOLD','callback_fault',1)]
        for fault,state,reason,calls in disk_cases:
            b,n=disk(fault)
            e=example(dk,state=state,code=reason)
            eq('H2 '+fault+' frame and calls',(b==fixed(e),n),(True,calls))
            eq('H2 '+fault+' parsed',parse(dk,b,receipt(dk,e)),status(dk,state,reason))
        eq('H2 independent software after disk fault',parse(sw,rb,rp),status(sw,'STRUCTURE_ONLY'))
        software_cases=[('unknown','MISSING','deployment_unconfirmed'),('undeployed','MISSING','bundle_not_deployed'),
                        ('directory','MISSING','bundle_missing'),('member','MISSING','package_incomplete'),
                        ('mixed','HOLD','dependency_mode')]
        for fault,state,reason in software_cases:
            b,(visits,n)=software(fault)
            e=example(sw,state=state,code=reason)
            eq('H3 '+fault+' frame and fake measures',(b==fixed(e),n),(True,0))
            eq('H3 '+fault+' parsed',parse(sw,b,receipt(sw,e)),status(sw,state,reason))
            if fault in ('unknown','undeployed','mixed'):eq('H3 '+fault+' visits',visits,0)
        eq('H3 independent disks after software fault',parse(dk,db,dp),status(dk,'STRUCTURE_ONLY'))

        variants=[('exit_code',None,'exit_unconfirmed'),('kind',dk,'receipt_binding'),
                  ('target','118','receipt_binding'),('source',tag('source'),'receipt_binding'),
                  ('frame_sha256',tag('frame'),'frame_bytes'),('observed_ns',0,'timestamp')]
        for field,value,reason in variants:
            eq('H4 wrong '+field,parse(sw,rb,{**rp,field:value}),status(sw,'HOLD',reason))
        eq('H4 missing receipt',parse(sw,rb,None),status(sw,'HOLD','no_receipt'))
        eq('H4 mode',parse(sw,rb,rp,synthetic=False),status(sw,'HOLD','mode'))
        forged=deepcopy(dp)
        forged['reference']['projection']=tag('wrong-projection')
        eq('H4 projection',parse(dk,db,forged),status(dk,'HOLD','projection'))
        eq('H4 no expected input',parse('runtime_expected',rb,rp),status(None,'HOLD','kind'))

        bad=deepcopy(rv)
        bad['packet']['kind']='runtime_expected'
        eq('H5 altered 29D kind',parse(sw,fixed(bad),receipt(sw,bad)),status(sw,'HOLD','invalid'))
        odd=example(dk,state='MISSING',code='control_missing')
        odd['packet']=dv['packet']
        eq('H5 missing with payload',parse(dk,fixed(odd),receipt(dk,odd)),status(dk,'HOLD','fault_shape'))
        duplicate=fixed(dv).replace(b'{"code":null,',b'{"code":null,"code":null,',1)
        eq('H5 duplicate',parse(dk,duplicate,receipt(dk,dv,duplicate)),status(dk,'HOLD','encoding'))
        eq('H5 truncated',parse(sw,b'{',receipt(sw,rv,b'{')),status(sw,'HOLD','malformed'))
        eq('H5 source isolation',parse(dk,db,dp,receiver_source=data['C4407']+b' '),status(dk,'HOLD','invalid'))
        eq('H5 retained software',parse(sw,rb,rp),status(sw,'STRUCTURE_ONLY'))
        log('Original source_part, both original callbacks and single-source receive. Virtual systems and independent hand examples only.')
        log('No real witness import, actual device, operational receipt, business input or prior test used.')
        for k in pins:raw(k)
        me()
        log('RESULT: PASS')
    except BaseException:
        traceback.print_exc(file=out)
        raise
print('P06 29H in-memory only')
