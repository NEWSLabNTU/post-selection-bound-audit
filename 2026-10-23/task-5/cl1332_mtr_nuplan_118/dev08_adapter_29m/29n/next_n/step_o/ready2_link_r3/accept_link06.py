"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[5]
pins={
 "C8700": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_PREP_LIVE_LINKS_29O.md",
  "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
 ],
 "C8701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt",
  "3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637"
 ],
 "C8820": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/link06.py",
  "49f77acc8e01a0c559e1da3690b85dbc311c5989fcb9e987b42fcfd938977431"
 ],
 "C8821": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/WORKER_LINK_06.in.json",
  "ba4550f1e8399abd12d54be19f78e06a620712e1cbd0fee11a44701adc7bdad2"
 ],
 "C8822": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/MAP_08_ADMIN.json",
  "a2de390f40bf2bbd91f56ad162087f01b284ce7af157233f5d553013be41a402"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C8514": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/current_o.py",
  "99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"
 ],
 "C6515": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py",
  "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
 ],
 "C8462": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "C8804": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/basis_live.txt",
  "06b0c635b8b632f0c588dc4ffd90dc689372df361e77f0155556e4c9c510a0bb"
 ],
 "C7686": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.worker.in",
  "ce11cf87c0985ef77e439088229acdad4399fd583d358c15cfe54115d2de1675"
 ],
 "C7687": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/02_s06_score.worker.in",
  "78410a407a47b889dfe518be60588171e27e6ec1dfcae5d0630354f0ab3735a6"
 ],
 "C7688": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.worker.in",
  "efc137a256eaeb52a48709c5b3c2bcb09270a46fcf72e15104df056a76383ec4"
 ],
 "C7689": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.worker.in",
  "c10039e286ab34a68fef4442040a24f4295b19d013226ad550c86eedfe378a77"
 ],
 "C8400": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "C8401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
  "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/accept_link06.txt').open('x',encoding='utf-8') as out:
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
    me()
    for k,n,h in (('C8824','PLAN_LINK06.md',sys.argv[2]),('C8825','CLAIMS_PLAN_LINK06.txt',sys.argv[3])):pins[k]=[str((W/n).relative_to(T)),h]
    pair('C8824','C8825')
    pair('C8700','C8701')
    pair('C8400','C8401')
    import ast,types,traceback
    from copy import deepcopy
    from types import SimpleNamespace as NS
    data={k:raw(k) for k in pins if k not in ('C8400','C8401') and not pins[k][0].split('/')[-1].startswith(('PLAN_','CLAIMS_PLAN_'))}
    def mod(k):
        m=types.ModuleType(k)
        exec(compile(data[k],k+'.py','exec',dont_inherit=True),m.__dict__)
        return m
    counts={}
    def yes(tag,value,want):
        eq(tag,value,want)
        key=tag.split('.')[0]
        counts[key]=counts.get(key,0)+1
    def no(tag,why,fn):
        try:fn()
        except ValueError as exc:observed=str(exc)
        else:observed='ACCEPT'
        yes(tag,observed,why)
    def finish():
        for k,b in data.items():eq('post '+k,sha((T/pins[k][0]).read_bytes()),pins[k][1])
        me()
        log('RESULT: PASS')
    def cases():
        import difflib,inspect
        old=json.loads(data['C3206'])
        new=json.loads(data['C8821'])
        a=old['worker_template'].splitlines(True)
        z=new['worker_template'].splitlines(True)
        diff=''.join(difflib.unified_diff(a,z,fromfile='01_s06_f3.in worker',tofile='WORKER_LINK_06.in.json worker'))
        with (W/'records/worker_link.diff').open('xb') as output:output.write(diff.encode())
        eq('worker diff readback',(W/'records/worker_link.diff').read_bytes()==diff.encode(),True)
        def compare(lines):
            if len(lines)!=17 or lines[:11]+lines[12:]!=a[:11]+a[12:]:raise ValueError('other lines')
            expected=("printf '%s  link06.py\\n' '"+sha(data['C8820'])+"' | sha256sum -c --quiet && "+
                a[11].split(' -B ')[0]+' -B ./link06.py "$seen" "$$" \x27@KEEPER_SHA@\x27 > attempt/private.out 2> attempt/private.err\n')
            if lines[11]!=expected:raise ValueError('invocation')
            return True
        yes('A.link',compare(z),True)
        no('A.rc','other lines',lambda:compare(z[:12]+['rc=0\n']+z[13:]))
        no('A.pin','invocation',lambda:compare([l.replace(sha(data['C8820']),'0'*64) for l in z]))
        yes('A.unissued',[new['status'],new['worker_sha256'],new['keeper_pin'],new['base_sha256'],new['step']],
            ['PC_UNISSUED',None,None,sha(data['C3206']),'01_s06_f3'])
        lk=mod('C8820')
        yes('A.locks',lk.LOCKS,{p:sha(data[k]) for p,k in [('current_o.py','C8514'),('entry_current_o.py','C6515'),('witness.py','C3201')]})
        yes('A.original',[lk.MANIFEST,lk.ENTRY_PIN],[old['spec_template']['manifest'],sha(data['C8462'])])
        yes('A.arm',list(inspect.signature(mod('C6515').arm).parameters),
            ['checked','issued','admin','write_once','original_args','platform'])
        yes('A.stages',[re.search(r'scoring_entries[.]py (f3|score) ',json.loads(data['C'+str(i)])['UNISSUED_SCRIPT'])[1]
                        for i in range(7686,7690)],['f3','score','f3','score'])
        # Inject only the synthetic process, control store, and collaborator implementations.
        # The actual link06 bytes are loaded unedited. No module in the application bundle executes.
        def sample(fault=''):
            link=mod('C8820')
            logbook=[]
            observations.append(logbook)
            enc=mod('C3201').encode
            mem={}
            worker=b'fictional worker'
            mark=sha(b'keeper')
            ent=link.ENTRY
            req=link.REQUEST
            h=sha(b'request')
            runtime=dict(modules={'scoring_entries':dict(path=ent,sha256=link.ENTRY_PIN)})
            checked=dict(environment=dict(scope=deepcopy(link.SCOPE),runtime=runtime),reference=sha(b'ref'))
            members={'scoring_entries.py':link.ENTRY_PIN,**{'file'+str(i):sha(str(i).encode()) for i in range(23)}}
            spec=dict(control=str(link.CONTROL),bundle=str(link.BUNDLE),mode='f3',step='01_s06_f3',seed=20261006,
                split='dev',issue='FAKE_ONLY',request=h,manifest=link.MANIFEST,formal={'sha256':sha(b'toy')},
                expected_runtime=deepcopy(runtime),members=members)
            if fault=='spec':spec['mode']='score'
            if fault=='runtime':spec['expected_runtime']['host']='other'
            specpin=sha(enc(spec))
            proof=dict(schema='launcher-pre-entry-v1',issue='FAKE_ONLY',step='01_s06_f3',seed=20261006,mode='f3',
                request=h,worker=sha(worker),spec=specpin,formal=sha(b'toy'),bundle=str(link.BUNDLE),
                manifest=link.MANIFEST,members=[dict(relative=k,expected=v,actual=v) for k,v in sorted(members.items())],
                runtime=runtime,launcher_pid=21,probe_pid=31,time_ns=99)
            if fault=='member':proof['members'][1]['actual']=sha(b'other')
            if fault=='probe':proof['probe_pid']=41
            if fault=='launch':proof['launcher_pid']=24
            if fault=='ns':proof['time_ns']=0
            observed=sha(enc(proof))
            mem.update({'worker.sh':worker,'start.spec.json':enc(spec),'attempt/START.json':enc(proof)})
            if fault in mem:mem[fault]+=b'!'
            issued=dict(scope=deepcopy(link.SCOPE),reference=checked['reference'],parent=21,request_path=req,request=h,
                worker=sha(worker),start=observed,issue_pin=sha(b'synthetic'))
            if fault=='seed':issued['scope']['seed']=20261007
            if fault=='path':issued['request_path']+='-alt'
            if fault=='ref':issued['reference']=sha(b'other')
            if fault=='pin':issued['issue_pin']='0'*64
            if fault=='auth':issued['authorization']=True
            if fault=='request':issued['request']=sha(b'wrong')
            grant=dict(issue='FAKE_ONLY',issued=issued,spec=specpin,keeper_pin=mark,inputs={},payload=b'TOY',documents={})
            if fault=='issuer':grant['keeper_pin']=sha(b'other')
            if fault=='extra':grant['new']=False
            argv=['./link06.py',observed,'21',mark]
            if fault=='argv':argv.append(h)
            if fault=='shell':argv[2]='51'
            if fault=='empty':argv[3]='@KEEPER_SHA@'
            if fault=='seen':argv[1]=sha(b'new')
            if fault=='seen_format':argv[1]='X'
            api=NS(argv=argv,path=[str(link.CONTROL),'unchanged'],platform='linux',
                flags=NS(dont_write_bytecode=True),modules={},gettrace=lambda:None)
            if fault=='pyc':api.flags.dont_write_bytecode=False
            ident=[41,21]
            platform=NS(interpreter=api,identity=lambda:tuple(ident))
            link.sys=api
            link.__file__ = argv[0]
            link.os=NS(getpid=lambda:41,getppid=lambda:21)
            class Paths:
                def __init__(self,name):self.name=name
                def resolve(self,strict):return link.CONTROL/'link06.py'
                @staticmethod
                def cwd():return link.CONTROL
            link.Path=Paths
            # The candidate's default raw points to the real read function. A virtual file
            # system supplies its path operations, never the host filesystem.
            class File:
                def __init__(self,name=''):self.name=name
                def __truediv__(self,name):return File(name)
                def __str__(self):return spec['control']
                def resolve(self,strict):return self
                def is_file(self):return True
                def read_bytes(self):return mem[self.name]
                def __eq__(self,other):return isinstance(other,File) and self.name==other.name
            link.CONTROL=File()
            def checkout(t):
                logbook.append(('checkout',list(api.argv),t['parent'],t['pid']))
                if fault=='checkout':raise ValueError('not issued')
                return grant
            def review(*args):
                logbook.append(('review',list(api.argv)))
                if fault=='interpreter':ident[0]=88
                if fault=='early':api.argv.append(h)
                return checked
            def publish(p,b):
                logbook.append(('publish',p.name,list(api.argv)))
                if fault=='occupied':raise FileExistsError('occupied')
                return b+b'X' if fault=='echo' else b
            def confirm(t,ip,ep):
                logbook.append(('confirm',ip,ep,list(api.argv)))
                if fault=='postpid':ident[1]+=1
                if fault=='late':grant['issued']['worker']=sha(b'late')
                return (ip,sha(b'else') if fault=='ack' else ep)
            def arm(c,i,*,admin,write_once,original_args,platform):
                main=api.modules['__main__']
                logbook.append(('arm',main.__name__,main.__file__,list(api.argv),list(api.path)))
                def emit():
                    logbook.append(('exec',list(api.argv)))
                    if fault=='skip':return
                    if fault=='args_first':original_args()
                    write_once(b'fictional entry receipt')
                    if fault=='twice':write_once(b'fictional entry receipt')
                    args=original_args()
                    api.argv[:]=[ent,*args]
                    logbook.append(('entered',list(api.argv)))
                    if fault=='exit':raise SystemExit(17)
                main.emit=emit
                return compile('emit()\n','wrong.py' if fault=='code' else ent,'exec')
            supplied={'current_o.py':NS(fixed=lambda x:('admin','anchor'),review=review),
                'entry_current_o.py':NS(arm=arm,LocalSoftware=platform),
                'witness.py':NS(encode=enc,publish=publish),'keeper06.py':NS(checkout=checkout,confirm=confirm)}
            link.load=lambda name,pin:supplied[name]
            link.main()
            return logbook
        observations=[]
        ent,req,h=lk.ENTRY,lk.REQUEST,sha(b'request')
        records=sample()
        yes('B.checkout',records[:2],[('checkout',[ent],21,41),('review',[ent])])
        yes('B.arm',records[2],('arm','__main__',ent,[ent],[str(lk.BUNDLE),'unchanged']))
        yes('B.exact',records[3:],[('exec',[ent]),('publish','attempt/ENTRY.json',[ent]),
            ('confirm',sha(b'synthetic'),sha(b'fictional entry receipt'),[ent]),('entered',[ent,'f3',req,h])])
        for f,msg in [('pyc','entry context'),('argv','invocation'),('shell','launcher'),('empty','pins'),
            ('seen_format','pins'),('checkout','not issued'),('seed','link'),('path','link'),('ref','link'),
            ('pin','attestation'),('auth','attestation'),('issuer','attestation'),('extra','grant'),('seen','link'),
            ('worker.sh','observed pins'),('start.spec.json','observed pins'),('attempt/START.json','observed pins'),
            ('request','spec'),('spec','spec'),('runtime','spec'),('member','start receipt'),('probe','probe'),
            ('launch','start receipt'),('ns','probe'),('interpreter','worker identity'),('early','before arm'),
            ('code','armed'),('args_first','before confirmation'),('echo','entry readback'),('twice','publication'),
            ('postpid','keeper confirmation'),('ack','keeper confirmation'),('late','keeper confirmation'),
            ('skip','entry boundary')]:
            no('C.'+f,msg,lambda:sample(f))
        try:sample('occupied')
        except FileExistsError as exc:failure=str(exc)
        else:failure='ACCEPT'
        yes('C.occupied',failure,'occupied')
        yes('C.no_release',[i for i,r in enumerate(observations[1:]) if any(x[0]=='entered' for x in r)],[])
        try:sample('exit')
        except SystemExit as exc:rc=exc.code
        else:rc=0
        yes('C.exit',(rc,[x[0] for x in observations[-1]].count('entered')),(17,1))
        def support(b):
            m=mod('C8820')
            m.read=lambda name:b
            return m.load('keeper06.py',sha(b'X=1\n')).X
        yes('D.support',support(b'X=1\n'),1)
        no('D.support_changed','support keeper06.py',lambda:support(b'X=2\n'))
        def mapping(m):
            a,b=m['C1'],m['C2']
            if a['FORMAL']!=b['formal_sha256'] or b['formal_sha256']!='C7837:132.indices.formal':raise ValueError('role')
            if b['cache_sha256']!='C7837:132.cache' or b['source_window_reference_only']!='C7837:132.windows':raise ValueError('purpose')
            if any(v is not None for v in [m['registration'],a['PLAN_SHA'],a['registration_sha256'],
                a['installed_match'],a['entry_match'],b['controlled_mapping'],b['independent_reference'],
                b['input_window_set_sha256'],b['coverage'],b['duplicates'],b['missing'],b['differences']]):raise ValueError('missing')
            return m['kind']
        m=json.loads(data['C8822'])
        yes('D.locators',mapping(m),'118_29O_ADMIN_LOCATORS_ONLY')
        for g,k,v,why in [('C1','FORMAL',m['C2']['certificate_only'],'role'),('C2','cache_sha256',m['C2']['formal_sha256'],'purpose'),
            ('C2','input_window_set_sha256',m['C2']['source_window_reference_only'],'missing'),('C1','PLAN_SHA','candidate','missing')]:
            bad=deepcopy(m)
            bad[g][k]=v
            no('D.'+k,why,lambda:mapping(bad))
        eq('counts',counts,dict(A=8,B=3,C=37,D=7))
        eq('total',sum(counts.values()),55)
    try:cases()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finish()
print('PC-only synthetic. Original output under records.')
