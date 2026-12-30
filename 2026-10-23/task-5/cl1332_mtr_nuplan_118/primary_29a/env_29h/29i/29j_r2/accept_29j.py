"""P06 29J. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C6000": [
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "C6001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt",
  "5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"
 ],
 "C4493": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "C4610": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py",
  "c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"
 ],
 "C4120": [
  "cl1332_mtr_nuplan_118/primary_29a/entry29.py",
  "f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"
 ],
 "C5046": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ],
 "C4231": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "C4606": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
 ],
 "C3322": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
  "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C3207": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/02_s06_score.in",
  "3eaa20fe31f7d8427a13c71bd51a6514def9e57832aebc5e1812ad06d5f3a4a3"
 ],
 "C3208": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/03_s07_f3.in",
  "0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f"
 ],
 "C3209": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/04_s07_score.in",
  "9fef3fea3afaf7ce1befdb73ba51161e55e6b4adf9db93ed7207cf692355dd76"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C6016": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/P06_FIRST_29J.md",
  "6ef9c31d20d6f874342c49438dd2f5c2cdd8b0270f686fa04de323b9fba914b7"
 ],
 "C6017": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_P06_FIRST_29J.txt",
  "c4cd4e050faa59f4a3ac14deb2b5a0a94a19890f0a77031b7b9103d77d9fac94"
 ],
 "C6018": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/sources29j.py",
  "c0b20e2bad7d902b2dbef48e3b698e5060e66c1e5d38f6bcc03c29f30ff56043"
 ],
 "C6019": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py",
  "aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f"
 ],
 "C6020": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/load29j.py",
  "4b6904cefb17ace292db3bffccfb18981b280dabe7b4c392b669e2200bb185fd"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/accept_29j.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    import traceback
    from types import ModuleType
    from copy import deepcopy as dc

    def tested(k, got, want):
        seen.append(k)
        eq(k,got,want)
    def block(k, f, reason):
        try:
            f()
        except Exception as ex:
            if type(ex).__name__ not in ('Missing','Hold','Block','ValueError'):
                raise
            tested(k,str(ex),reason)
        else:
            tested(k,'accepted',reason)
    def local(k):
        n = Path(pins[k][0]).name
        m = ModuleType(n[:-3])
        exec(compile(raw(k),n,'exec',dont_inherit=True),m.__dict__)
        return m

    seen = []
    for k,n,h in (('C6022','PLAN_29J.md',sys.argv[2]),('C6023','CLAIMS_PLAN_29J.txt',sys.argv[3])):
        pins[k] = [str((W/n).relative_to(T)),h]
    me()
    pair('C6022','C6023')
    pair('C6000','C6001')
    pair('C6016','C6017')
    src, vol, load = [local(k) for k in ('C6018','C6019','C6020')]
    files = {Path(pins[k][0]).name:raw(k) for k in 'C4493 C4610 C4120 C5046 C4231 C4606 C3322 C3206 C3207 C3208 C3209 C4607 C3201'.split()}
    eq('frozen source set',set(files)==set(src.PINS),True)
    table = json.loads(files['BINDINGS_0607.in.json'])['sequence']
    roots = {r['step']:json.loads(files[r['step']+'.in'])['spec_template']['control'] for r in table}
    parents = src.module(files,'prepare.py').PARENTS
    meta = dict(dev=11,inode=8,length=19,writable=True,real='/invented/log')
    head = dict(last=7,length=19,prefix='e'*64)
    expenses = [
        dict(obligation='A',dev=11,kind='promise',total=150,reflected=50),
        dict(obligation='B',dev=11,kind='shared',total=80,reflected=10),
        dict(obligation='C',dev=11,kind='log',total=75,reflected=15)]
    admin = src.module(files,'admin_link.py')
    ingress = src.module(files,'receive06.py')
    NS = 10**9

    class FakeIO:
        def __init__(self):
            self.t, self.ctrl = NS, []
        def directory(self,path,parent):
            if not parent:
                self.ctrl.append(path)
                return 11
            i = {parents['home']:11,parents['evo']:12}[path]
            return i,i+100,str(i)+':1',(150 if i==11 else 155)*10**6,1000
        def now(self):
            return self.t
        def pause(self,d):
            self.t += int(d*NS)
        def resolve(self,p):
            if p.startswith('/sys/dev/block/'):
                i,j = p.split('/')[-1].split(':')
                return '/sys/devices/lab/'+i+('/part' if j=='1' else '')
            if p.endswith('/device/subsystem'):
                return '/sys/class/nvme'
            if p.endswith('/device'):
                return p
            raise AssertionError('unknown path')
        def text(self,p):
            i = p.split('/')[4]
            if p.endswith('/dev'):
                return i+(':1' if p.endswith('/part/dev') else ':0')
            if p.endswith('/partition'):
                return '1'
            if p.endswith('/transport'):
                return 'pcie'
            if p.endswith('/wwid'):
                return 'eui.'+format(int(i),'016x')
            if p.endswith('/stat'):
                n = 23 + (0 if self.t==NS else (3 if i=='11' else 9))
                return '0 0 0 0 0 0 '+str(n)+' 0 0 0 0'
            raise AssertionError('unknown attribute')

    def packet(scope,kind,body):
        return dict(scope=scope,origin='fiction/'+kind,kind=kind,body=dc(body),recipient=ingress.RECEIVER)
    def ref(o,mark):
        return dict(group='demo',receipt=sha(mark.encode()),projection=admin.pin(o))
    def inputs(row,body,live=False):
        scope = {k:row[k] for k in ('step','purpose','seed')}
        if live:
            scope.update(issue='fiction',lease='fiction-lease')
        raw_disk = packet(scope,'disks',body)
        keeper = dict(scope=scope,charges_complete=True,charges=dc(expenses),station_log=dc(meta))
        if live:
            keeper.update(pc_head=dc(head),station_head=dc(head),pc_log_id='demo-log',custodian='demo',
                          exclusive=True,womd_clear=True,unused=True,in_flight=False)
        estimate = dict(scope=scope,origin='fiction/costs',duration_ns=36000*NS+1,
                        cost=dict(primary=2000,backup=1000,control=300))
        reviewed = dict(scope=scope,group='demo',disjoint=True,window_ns=[NS,5*NS],fresh_at_handoff=True,
                        refs=dict(disks=ref(raw_disk,'disks'),keeper=ref(keeper,'keeper'),
                                  estimate=ref(estimate,'estimate')))
        return [raw_disk,keeper,estimate,reviewed,4*NS]

    def volume_cases():
        rows = []
        for i,row in enumerate(table):
            step = row['step']
            svc = vol.Volumes(src,files,step)
            io = FakeIO()
            sample = vol.collect(src,files,step,roots[step],io=io,interval_s=2)
            tested('R1.control.'+step,(io.ctrl,sample['control']),([roots[step]]*2,roots[step]))
            wrong = roots[table[0 if i else 1]['step']]
            block('R1.wrong.'+step,lambda:vol.collect(src,files,step,wrong,io=FakeIO(),interval_s=2),'wrong_control')
            args = inputs(row,sample)
            rows.append((svc,args))
            choice = svc.layout(*args)
            tested('R2.duration.'+step,choice['required'],{'primary':100002779778,'backup':100002778778})
            tested('R3.net.'+step,(choice['primary'],choice['net']),('home',dict(home=149999999470,evo=155000000000)))
            for k,j,path in [('estimate',2,('cost','primary')),('keeper',1,('charges',0,'reflected')),
                              ('disks',0,('body','rounds',1,'parents','home','write_sectors'))]:
                alt = dc(args)
                t = alt[j]
                for part in path[:-1]:
                    t=t[part]
                t[path[-1]] += 1
                block('R2.pin.'+k+'.'+step,lambda:svc.layout(*alt),'binding.'+k)
            alt = dc(args)
            alt[4]=5*NS
            block('R4.expire.'+step,lambda:svc.layout(*alt),'fresh_window')
        svc,args = rows[0]
        def change(name,j,mutate,reason):
            alt=dc(args)
            mutate(alt[j])
            if j<3:
                alt[3]['refs'][('disks','keeper','estimate')[j]]['projection']=admin.pin(alt[j])
            block(name,lambda:svc.layout(*alt),reason)
        change('R2.unknown',2,lambda v:v.update(duration_ns=None),'duration')
        change('R2.cross',2,lambda v:v.update(scope=rows[1][1][2]['scope']),'scope')
        change('R3.partial',1,lambda v:v.update(charges_complete=False),'incomplete')
        change('R3.no_log',1,lambda v:v.update(charges=v['charges'][:2]),'log_estimate')
        change('R3.moved_log',1,lambda v:v['charges'][2].update(dev=12),'log_volume')
        change('R3.overlap',3,lambda v:v.update(disjoint=False),'fresh_review')
        change('R3.conflict',1,lambda v:v['charges'][2].update(obligation='A'),'conflict')
        change('R4.group',3,lambda v:v['refs']['keeper'].update(group='other'),'binding.keeper')
        change('R4.stale',3,lambda v:v.update(fresh_at_handoff=False),'fresh_review')
        dup=dc(args)
        dup[1]['charges'].append(dc(expenses[0]))
        dup[3]['refs']['keeper']=ref(dup[1],'keeper')
        tested('R3.same_obligation',svc.layout(*dup)['net']['home'],149999999470)
        return rows

    def preview_cases(svc,args):
        raw_disk, costs, est, proof, now = args
        initial = dict(pc_head=head,station_head=head,pc_log_id='demo-log',custodian='demo',station_log=meta)
        packets = dict(disks=raw_disk,initial=packet(ingress.SCOPE,'initial',initial),
           costs=packet(ingress.SCOPE,'costs',dict(charges=expenses,charges_complete=True)),
           log_meta=packet(ingress.SCOPE,'log_meta',dict(meta,regular=True)))
        independent = {k:dict(ref(p,k),origin=p['origin']) for k,p in packets.items()}
        authority = dict(recipient=ingress.RECEIVER,custodian='demo',pc_log_id='demo-log',group='demo',
                         evidence='a'*64,origin=packets['initial']['origin'])
        def invoke(s,refs):
            return s.receive_first(packets,refs,authority,est,proof,now)['review']['layout']
        tested('R5.receive',invoke(svc,independent),dict(kind='PC_LAYOUT_ONLY',primary='home',backup='evo'))
        bad=dc(independent)
        bad['disks']['receipt']='0'*64
        block('R5.different_disk_receipt',lambda:invoke(svc,bad),'disk_source')
        block('R5.other_step',lambda:invoke(vol.Volumes(src,files,table[2]['step']),independent),'first_only')
        state,_=svc._bind(*args)
        legacy = vol._old_view(state['volumes'])
        tested('R5.units',(legacy['home']['writes'],legacy['home']['extra']),(1536,130))
        legacy['home']['writes']=3
        block('R5.sector_byte',lambda:vol._FirstDesk(svc.desk,state).volumes(dict(fresh=True,volumes=legacy),'f3'),
              'different_projection')

    runtime = src.module(files,'runtime06.py')
    def record(path):
        return dict(path=path,real=path,sha256=sha(('invented/'+path).encode()))
    def environment():
        q = json.loads(files['01_s06_f3.in'])['spec_template']
        mods = {name:record('/fiction/'+name+'/__init__.py') for name in ('numpy','h5py')}
        for name in runtime.INNER:
            rel = runtime._member(name)
            mods[name]=dict(record(runtime.BUNDLE+'/'+rel),sha256=q['members'][rel])
        mods.update(cl149_gate=record(runtime.ROOTS[1]+'/cl149_gate.py'),
                    cl131=record(runtime.ROOTS[2]+'/cl131/__init__.py'))
        for part in ('common','scoring'):
            mods['cl131.'+part]=record(runtime.ROOTS[2]+'/cl131/'+part+'.py')
        return dict(host='fiction-host',python=record(runtime.PYTHON),modules=mods,
                    versions=dict(python='fake-python',numpy='fake-numpy',h5py='fake-h5py'))

    def final_cases(svc,args):
        disk,keeper,est,proof,now = inputs(svc.row,args[0]['body'],True)
        sc=proof['scope']
        env = dict(scope=sc,origin='independent',runtime=environment())
        stack = dict(scope=sc,row_pin=admin.pin(svc.row),owner_pin='c'*64,request='a'*64,
                     env_pin=admin.pin(env),host=env['runtime']['host'],python=runtime.PYTHON,
                     previous='custodian_initial',previous_pin='b'*64,parents=parents,log=meta['real'],
                     keeper_pin=admin.pin(keeper),fresh_at_handoff=True)
        compact = ingress._disks(admin,dict(control=roots[sc['step']],parents=parents),disk['body'])
        sample=dict(compact,origin=disk['origin'],scope=sc,log_meta=dict(meta,regular=True),
                    request='a'*64,runtime=dc(env['runtime']))
        initial=dict(scope=sc,sha256='b'*64,head=head,pc_log_id='demo-log',custodian='demo')
        pins6=dict.fromkeys(svc.entry.ROLES,'a'*64)
        pins6['probe']=svc.row['probe_bytes_sha256']
        targets=dict(destination=parents['home']+'/'+sc['step'],backup=parents['evo']+'/'+sc['step'],log=meta['real'])
        approval=dict(scope=sc,recipient='demo',pins=pins6,targets=targets,runtime=env['runtime'],owner_pin='c'*64)
        checks=dict(scope=sc,recipient='demo',detached=True,external_witness=True,log_reconciled=True,
                    owner_scope=(sc['step'],sc['seed'],sc['purpose']),owner_checked=True,
                    all_dependencies_verified=True,pending=[])
        old=dict(path='/fiction/history',size=19,mtime_s=300)
        data=dict(reviewed=stack,environment=env,keeper=keeper,sample=sample,initial=initial,
                  approved=approval,received=dc(approval),checks=checks,historical=old,current=dc(old))
        def run(kw):
            return svc.review_first(disk,est,proof,now,**kw)
        tested('R6.full',run(data),'PC_REVIEW_ONLY')
        alt=dc(data)
        alt['received']['pins']['worker']='f'*64
        block('R6.readback',lambda:run(alt),'readback')
        alt=dc(data)
        alt['sample']['rounds'][1]['parents']['home']['sectors']+=1
        block('R6.other_frame',lambda:run(alt),'sample')
        alt=dc(data)
        alt['current']['mtime_s']+=1
        block('R6.history',lambda:run(alt),'history.mtime_s')
        later=vol.Volumes(src,files,table[1]['step'])
        block('R6.no_parent',lambda:later.review_later(*inputs(later.row,other_body,True),
              dict(fresh=True),[],[{},dict(seed=later.row['seed'])]),'order')

    class FakeRuntime:
        synthetic = True
        def __init__(self,env):
            self.context=self.witness=self
            self.env=dc(env)
            self.report=dc(env)
            self.missing=False
            self.hit=0
            self.wrong_uid=False
            self.roots=[]
            self.parents=[]
            self.drift=False
            self.loaded_paths={name:r['path'] for name,r in env['modules'].items()}
        def compatible(self):return True
        def clear(self):return not (self.hit and self.drift)
        def present(self,path,directory):return True
        def actual_search(self,bundle):return bundle==runtime.BUNDLE
        def top(self,bundle):return [bundle,*runtime.ROOTS]
        def clean_start(self):return not self.missing
        def identity(self):return self.env['host'],runtime.PYTHON,self.env['versions']['python']
        def location(self,path):
            return '/fiction/not-python' if path==runtime.PYTHON and self.wrong_uid else path
        def resolve(self,name,search):
            if name.startswith('cl131.'):
                self.parents.append(search)
            self.roots.append(name)
            return self.env['modules'][name]['path']
        def measure(self,bundle):
            self.hit+=1
            return dc(self.report)
        def loaded(self,name):
            return name,self.loaded_paths[name],self.env['modules'][name]['path'],self.env['versions'][name]

    def runtime_cases():
        expect=dict(scope=dc(ingress.SCOPE),origin='independent',runtime=environment())
        review=dict(scope=dc(ingress.SCOPE),env_pin=admin.pin(expect),host='fiction-host',python=runtime.PYTHON)
        def trial(backend,exp=expect,orig='observed',deploy=True,programs=files):
            return load.simulate(src,programs,exp,review,orig,deployed=deploy,fake=backend)
        fake=FakeRuntime(environment())
        audit=trial(fake)
        tested('R7.distinction',(audit['kind'],audit['loaded'],len(audit['resolved_only']),
               audit['scoring_process_attested'],fake.hit,len(set(fake.roots))),
               ('SYNTHETIC_ONLY',('numpy','h5py'),19,False,1,21))
        tested('R7.parent',fake.parents,[[runtime.ROOTS[2]+'/cl131']]*2)
        blank=FakeRuntime(environment())
        block('R7.no_reference',lambda:trial(blank,None),'reference')
        block('R7.same_origin',lambda:trial(blank,orig='independent'),'independence')
        block('R7.no_deploy',lambda:trial(blank,deploy=None),'deployment')
        block('R7.witness_pin',lambda:trial(blank,programs={**files,'witness.py':files['witness.py']+b' '}),'source.witness.py')
        tested('R7.no_measure',blank.hit,0)
        for key,mutate,reason in [
             ('host',lambda f:f.env.update(host='other'),'identity'),
             ('version',lambda f:f.env['versions'].update(python='other'),'identity'),
             ('python_real',lambda f:setattr(f,'wrong_uid',True),'interpreter_real'),
             ('python_sha',lambda f:f.report['python'].update(sha256='0'*64),'runtime_difference'),
             ('preloaded',lambda f:setattr(f,'missing',True),'library_preloaded'),
             ('business',lambda f:setattr(f,'drift',True),'business_imported')]:
            fake=FakeRuntime(environment())
            mutate(fake)
            block('R8.'+key,lambda:trial(fake),reason)
        for name in (*runtime.OUTER,'numpy','h5py'):
            fake=FakeRuntime(environment())
            fake.env['modules'][name]['path']='/foreign/file.py'
            block('R9.path.'+name,lambda:trial(fake),'resolution')
            fake=FakeRuntime(environment())
            fake.report['modules'][name]['sha256']='0'*64
            block('R9.bytes.'+name,lambda:trial(fake),'runtime_difference')
        for name in ('numpy','h5py'):
            fake=FakeRuntime(environment())
            fake.loaded_paths[name]='/shadow/source.py'
            block('R9.object.'+name,lambda:trial(fake),'load_origin')
            fake=FakeRuntime(environment())
            fake.report['versions'][name]='other'
            block('R9.version.'+name,lambda:trial(fake),'load_origin')

    try:
        rows=volume_cases()
        other_body=rows[1][1][0][0]['body']
        preview_cases(*rows[0])
        final_cases(*rows[0])
        runtime_cases()
        eq('unique cases',len(set(seen)),len(seen))
        eq('planned',len(seen),81)
        log('case counts',[(k,sum(t.startswith(k+'.') for t in seen)) for k in ('R'+str(j) for j in range(1,10))])
        for k in ('C6018','C6019','C6020'):raw(k)
        me()
        log('RESULT: PASS')
    except BaseException:
        traceback.print_exc(file=out)
        raise
print('29J synthetic only',len(seen))
