"""P06 29K. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C6018": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/sources29j.py",
  "c0b20e2bad7d902b2dbef48e3b698e5060e66c1e5d38f6bcc03c29f30ff56043"
 ],
 "C6020": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/load29j.py",
  "4b6904cefb17ace292db3bffccfb18981b280dabe7b4c392b669e2200bb185fd"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C5046": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ],
 "C4231": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C4063": [
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "C6409": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh",
  "e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7"
 ],
 "C6410": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_LOAD_29K.sh.in",
  "ad96cf9205f8c56ec23c45ef1260b4afdff12afaafd5d8ff3dd05de5dafcec9d"
 ],
 "C6411": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/bind29k.py",
  "2df5f3238662ef0346817e91a0c9e31c581e05e7a1a246fb9f493a5519037066"
 ],
 "C6400": [
  "cl_mainline_coord_resume_20261226/takeover/P06_P09_ORIGIN_29K.md",
  "1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d"
 ],
 "C6401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_ORIGIN_29K.txt",
  "e5e12d6a1463b42bc95a655ee35fb5fa426c2d38b76dc8d2e177b03efeb1379b"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C4416": [
  "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
  "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
 ],
 "C5809": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/check_outer.txt",
  "b198c8d884d393b9ca129751170b1bef6b62b661e9f26a0e4b32dfd9c495b241"
 ],
 "C5302": [
  "cl_mainline_coord_resume_20261226/takeover/records/software_primary29i.txt",
  "0ff93c0bba3eb695c5c58c69bb44de3df0cbbc3dc45db9f7ccec00ae11762b64"
 ],
 "C5059": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_i.txt",
  "df34fe1bc41ffd070a7d449d2efd4f8c18e5254b7d4c339948cc70563893d518"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/accept29k.txt').open('x',encoding='utf-8') as out:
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

    import ast, base64, io, traceback
    from copy import deepcopy as copy
    from types import ModuleType,SimpleNamespace as NS
    try:
        me()
        for k,n,h in (('C6413','PLAN_29K.md',sys.argv[2]),('C6414','CLAIMS_PLAN_29K.txt',sys.argv[3])):
            pins[k]=[str((W/n).relative_to(T)),h]
        pair('C6413','C6414')
        pair('C6400','C6401')
        log('PC ONLY. All installation bytes, independent approvals and load packets are imaginary.')
        checks=[]
        def case(name,got,want):
            if name in checks:raise ValueError('duplicate case')
            eq(name,got,want)
            checks.append(name)
        def reject(name,fun,error,reason):
            try:
                fun()
            except error as e:
                case(name,str(e),reason)
            else:
                case(name,'UNEXPECTED SUCCESS',reason)
        def defs(name,body):
            m=ModuleType(name)
            exec(compile(body,name,'exec',dont_inherit=True),m.__dict__)
            return m
        b=defs('builder',raw('C6411'))
        eq('assets pinned to program',b.SOURCES=={k:pins[k] for k in b.SOURCES},True)
        files={Path(path).name:raw(k) for k,(path,h) in b.SOURCES.items()}
        inner=b.programs(files)
        first=b.definitions(files)
        old=lines('C4416')
        old_outer=lines('C5809')
        old_lib=lines('C5059')
        hist=lines('C5302')
        anchor=first.LOCK
        case('R1.host_exe_alias',all(x in old[n-1] for x,n in
             [(anchor['host'],60),(anchor['exe'],19),(anchor['alias'],18),
              (anchor['numpy'],45),(anchor['native'],46),('2.2.6',68)]),True)
        case('R1.executable',anchor['python'],inner['python_path'])
        case('R1.outer_continuity',[old_outer[n-1].split()[:5] for n in (38,40,42,44)],
             [['static',k,p,str(size),h] for k,(p,size,h) in anchor['external'].items()])
        case('R1.literal_locations',all(first.PATHS[key] in old_lib[i-1] for key,i in
             [('python',75),('numpy',79),('h5py',83)]) and
             ('h5py 3.16.0 expected independent source unverified' in hist[54]),True)
        case('R1.no_target_import',set(first.__dict__).intersection(b.LIBS+b.OUTER),set())
        # Fake reader, no OS calls. Only the isolated fixture copy uses invented file digests.
        class Reader:
            machine=anchor['host']
            real=anchor['python']
            def __init__(self,values):
                self.calls=[]
                self.data=copy(values)
            def host(self):return self.machine
            def alias(self):return self.real
            def read(self,key):
                self.calls.append(key)
                if key not in self.data:raise FileNotFoundError(key)
                return self.data[key]
        data={n:('only-a-hand-example '+n).encode() for n in ['python','native',*b.OUTER,*b.LIBS]}
        data['header']=b'#define PY_VERSION "3.10.77"\n'
        for lib,version in (('h5py','3.16.0'),('numpy','2.2.6')):
            meta=('Name: '+lib+'\nVersion: '+version+'\n\n').encode()
            data[lib+'.METADATA']=meta
            to_list=[(lib+'/__init__.py',data[lib]),(lib+'-'+version+'.dist-info/METADATA',meta)]
            if lib=='numpy':
                to_list.append(('numpy/_core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so',data['native']))
            def row(k,value):
                code=base64.b64encode(bytes.fromhex(sha(value)),altchars=b'-_').decode().rstrip('=')
                return k+',sha256='+code+','+str(len(value))+'\n'
            data[lib+'.RECORD']=''.join(row(k,v) for k,v in to_list).encode()
        reject('R1.unmodified_lock',lambda:first.collect(Reader(data)),first.Hold,'python_bytes')
        sim=b.definitions(files)
        sim.LOCK['exe']=sha(data['python'])
        for k in ('numpy','native'):sim.LOCK[k]=sha(data[k])
        for n in b.OUTER:sim.LOCK['external'][n][1:]=[len(data[n]),sha(data[n])]
        rd=Reader(data)
        candidate=sim.collect(rd)
        case('R1.kind',candidate['kind'],'INSTALL_CANDIDATE_ONLY')
        case('R1.exact_reads',(len(rd.calls),sorted(rd.calls)),(13,sorted(data)))
        case('R1.versions',candidate['versions'],{'python':'3.10.77','numpy':'2.2.6','h5py':'3.16.0'})
        case('R1.installed_records',all(item==dict(path=sim.PATHS[key],real=sim.PATHS[key],sha256=sha(data[key]))
             for key,item in {'python':candidate['python'],**candidate['modules'],**candidate['installation']}.items()),True)
        for attr,why in [('machine','host'),('real','python_alias')]:
            bad=Reader(data)
            setattr(bad,attr,'OTHER')
            reject('R1.'+attr,lambda:sim.collect(bad),sim.Hold,why)
        for k in data:
            bad=Reader(data)
            del bad.data[k]
            missing=sim.collect(bad)
            case('R2.absent.'+k,(missing['kind'],missing['missing']),('MISSING_INSTALLATION',[k]))
        for name,key,value,why in [
            ('exe','python',b'other','python_bytes'),('header','header',2*data['header'],'python_install_version'),
            ('entry','numpy',b'other','numpy_bytes'),('native','native',b'other','native_bytes'),
            ('dist_name','h5py.METADATA',data['h5py.METADATA'].replace(b'h5py',b'other'),'metadata.h5py'),
            ('dist_version','h5py.METADATA',data['h5py.METADATA'].replace(b'3.16.0',b'3.16.1'),'locator.h5py'),
            ('record_duplicate','h5py.RECORD',2*data['h5py.RECORD'],'record.h5py'),
            ('record_missing','numpy.RECORD',data['numpy.RECORD'].splitlines(True)[0],'record.numpy'),
            ('meta_hash','numpy.METADATA',data['numpy.METADATA']+b'drift','record.numpy'),
            ('body_hash','h5py',b'other','record.h5py'),
            *[('drift.'+n,n,data[n][::-1],'outer.'+n) for n in b.OUTER]]:
            bad=Reader(data)
            bad.data[key]=value
            reject('R2.'+name,lambda:sim.collect(bad),sim.Hold,why)
        # Isolated POSIX descriptor substitute for a single fixed leaf, never the PC filesystem.
        fsmod=b.definitions(files)
        class FD:
            O_DIRECTORY,O_PATH,O_NOFOLLOW,O_CLOEXEC,O_RDONLY,O_NONBLOCK,O_NOCTTY=1,2,4,8,16,32,64
            mode=0o100444
            replace=False
            def __init__(self):
                self.slots={}
                self.closed=[]
            def open(self,name,flags,*,dir_fd):
                if not (flags & self.O_NOFOLLOW):raise AssertionError('nofollow')
                fd=len(self.slots)+1
                self.slots[fd]=(dir_fd,name)
                return fd
            def state(self,leaf,changed=False):
                return NS(st_dev=1,st_ino=1+int(changed),st_mode=self.mode if leaf else 0o40755,
                    st_size=len(data['header']),st_mtime_ns=8,st_ctime_ns=9)
            def stat(self,name,*,dir_fd,follow_symlinks):
                if follow_symlinks:raise AssertionError('follow')
                return self.state(name=='patchlevel.h')
            def fstat(self,fd):
                leaf=self.slots[fd][1]=='patchlevel.h'
                return self.state(leaf,self.replace and leaf)
            def fdopen(self,fd,mode,*,closefd):return io.BytesIO(data['header'])
            def close(self,fd):self.closed.append(fd)
        def fdtest(attr=None,v=None):
            fake=FD()
            if attr:setattr(fake,attr,v)
            fsmod.os=fake
            try:return fsmod.Install().read('header')
            finally:
                if fake.closed!=list(reversed(fake.slots)):raise ValueError('fd close')
        case('R2.fd',fdtest()==data['header'],True)
        reject('R2.link',lambda:fdtest('mode',0o120777),fsmod.Hold,'header')
        reject('R2.inode',lambda:fdtest('replace',True),fsmod.Hold,'header')

        # Separate, non-persistent transport fixture. The historical constants stay unchanged.
        a=copy(candidate)
        a['python']['sha256']=anchor['exe']
        a['modules']['numpy']['sha256']=anchor['numpy']
        a['installation']['native']['sha256']=anchor['native']
        for n in b.OUTER:a['modules'][n]['sha256']=anchor['external'][n][2]
        def entry(n,h):return dict(path=first.PATHS[n],real=first.PATHS[n],sha256=h)
        ext={n:entry(n,h) for n,(p,size,h) in anchor['external'].items()}
        ext.update(numpy=entry('numpy',anchor['numpy']),h5py=entry('h5py',sha(data['h5py'])))
        expected=dict(host=anchor['host'],python=entry('python',anchor['exe']),
            versions={'python':'3.10.77','h5py':'3.16.0','numpy':'2.2.6'},modules={**inner['inner'],**ext})
        environment=dict(origin='FICTIONAL_COORDINATOR_TEST_ONLY',scope=copy(b.SCOPE),runtime=expected)
        review=dict(base_request_sha256=sha(files[b.BASE]),base_stdout_sha256=sha(b.encode(a)),
                    deployment_sha256=sha(b'fictional source only'),environment=environment)
        def bundle(aa=a,rr=review,source=files,tail=b''):
            # For one-field counterexamples transport pins of changed documents are recomputed.
            one=b.encode(aa)+tail
            two=b.encode({**rr,'base_stdout_sha256':sha(one)})
            return (source,one,two,sha(one),sha(two))
        args=bundle()
        request=b.render(*args)
        case('R3.reviewed_only',request.count(b.TOKEN),0)
        case('R3.deterministic',request==b.render(*args),True)
        reject('R3.only_candidate',lambda:b.render(files,args[1],args[1],args[3],args[3]),b.Hold,'release_pins')
        reject('R3.stale_pin',lambda:b.render(*args[:4],sha(b'other')),b.Hold,'release_pins')
        reject('R3.newline',lambda:b.render(*bundle(tail=b'\n')),b.Hold,'canonical')
        reject('R3.template_change',lambda:b.render(*bundle(source={**files,b.TEMPLATE:b'other'})),b.Hold,'source_pin')
        for name,where,value,why in [
             ('kind','a.kind','MISSING_INSTALLATION','first'),
             ('swap','a.scope.seed',20261007,'first'),
             ('alias','a.python.real','/other','locations'),
             ('host','a.host','other','interpreter'),
             ('outer','a.modules.cl131.sha256',sha(b'other'),'static_drift'),
             ('native','a.installation.native.sha256',sha(b'other'),'numpy'),
             ('entry','a.modules.h5py.sha256',sha(b'other'),'independent_difference'),
             ('request','r.base_request_sha256',sha(b'other'),'release'),
             ('deploy','r.deployment_sha256',args[3],'deployment'),
             ('blank','r.deployment_sha256',None,'deployment'),
             ('observed','r.environment.origin','P06_29K_MEASURED','independent'),
             ('seed','r.environment.scope.seed',20261007,'independent'),
             ('runtime','r.environment.runtime.versions.python','3.10.78','independent_difference'),
             ('inner','r.environment.runtime.modules.scoring_entries.sha256',sha(b'other'),'independent_difference')]:
            obj={'a':copy(a),'r':copy(review)}
            objref=obj
            cols=where.split('.')
            for c in cols[:-1]:objref=objref[c]
            objref[cols[-1]]=value
            reject('R3.'+name,lambda:b.render(*bundle(obj['a'],obj['r'])),b.Hold,why)
        for key in ('header','h5py.RECORD'):
            cut=copy(a)
            del cut['installation'][key]
            reject('R3.omission.'+key,lambda:b.render(*bundle(cut)),b.Hold,'completeness')

        # No shell or transport call. Parse quoted here-docs and the original PC wrapper as text.
        patterns={n.targets[0].id:re.compile(ast.literal_eval(n.value.args[0]))
             for n in ast.parse(raw('C3895')).body if isinstance(n,ast.Assign) and
             isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('DENY','RM')}
        eq('patterns',sorted(patterns),['DENY','RM'])
        def heres(raw_bytes,delim):
            text=raw_bytes.decode('utf-8')
            shell,doc=text.split("<<'"+delim+"'\n")
            if '\r' in text or doc.splitlines().count(delim)!=1 or not doc.endswith('\n'+delim+'\n'):
                raise ValueError('heredoc')
            return shell.rstrip().splitlines(),doc[:-len(delim)-1]
        for phase,text in [('base',files[b.BASE]),('example',request)]:
            shell,code=heres(text,'P06_'+('BASE' if phase=='base' else 'LOAD')+'_PY')
            case('R4.'+phase+'.guard',[name for name,pat in patterns.items() if pat.search(text.decode())],[])
            case('R4.'+phase+'.first',shell[0],'nvidia-smi --help >/dev/null 2>&1 || exit $?')
            if phase=='base':
                case('R4.base.isolated',shell[-1],'exec '+inner['python_path']+' -IBS -X utf8 -')
        worker=json.loads(files['01_s06_f3.in'])['worker_template'].splitlines()
        entry=[x for x in worker if x.startswith('ionice ')][0].split(' -B ')[0]
        case('R4.context',shell[1:],['set -eu',*[x for x in worker if x.startswith(('cd ','export '))],
                                     'exec '+entry+' -B -'])
        reject('R4.end',lambda:heres(request+b'X','P06_LOAD_PY'),ValueError,'heredoc')
        assignment,=[a for a in ast.walk(ast.parse(code)) if isinstance(a,ast.Assign)
                     and isinstance(a.targets[0],ast.Tuple) and
                     [x.id for x in a.targets[0].elts]==['files','envelope']]
        buffers,envbox=ast.literal_eval(assignment.value)
        case('R4.buffers',len(buffers)==7 and buffers=={n:files[n] for n in b.MODULES},True)
        case('R4.commitments',envbox==dict(environment=environment,env_pin=sha(b.encode(environment)),
                 base_stdout_sha256=args[3],review_sha256=args[4],deployed=True),True)
        harness=defs('not_main',code)
        # Retain actual source digest checks. Interpose only at sibling(), never call a Linux backend.
        regular=harness.original
        src=regular('sources29j',buffers['sources29j.py'],pins['C6018'][1])
        module=src.module(buffers,'runtime06.py')
        receiver=src.module(buffers,'receive06.py')
        admin=src.module(buffers,'admin_link.py')
        calls=[]
        def fake(source,blocks,env,pre,origin,*,deployed):
            if blocks!=buffers or env!=environment or pre!=dict(scope=b.SCOPE,env_pin=admin.pin(environment),
                    host=anchor['host'],python=module.PYTHON) or deployed is not True or origin!='P06_29K_MEASURED':
                raise ValueError('call boundary')
            calls.append('fixture')
            return dict(kind='SIBLING_ONLY',origin=origin,scope=copy(b.SCOPE),runtime=copy(expected),
                     loaded=('numpy','h5py'),resolved_only=module.INNER+module.OUTER,scoring_process_attested=False)
        def intercepted(name,data,pin):
            obj=regular(name,data,pin)
            if name=='load29j':obj.sibling=fake
            elif name!='sources29j':raise ValueError('unexpected import')
            return obj
        harness.original=intercepted
        reject('R4.pin',lambda:harness.observe(buffers,{**envbox,'env_pin':sha(b'other')}),ValueError,'binding')
        reject('R4.loader',lambda:harness.observe({**buffers,'load29j.py':b'other'},envbox),ValueError,'binding')
        case('R4.no_calls',len(calls),0)
        report=harness.observe(buffers,envbox)
        case('R4.calls',len(calls),1)
        packet=receiver.source_part(dict(bundle=module.BUNDLE),'runtime_observed','P06_29K_MEASURED',lambda _:expected)
        case('R4.original_route',report['packet']==packet,True)
        case('R4.limits',(len(report['loaded']),len(report['resolved_only']),report['scoring_process_attested']),(2,19,False))
        def receive(obj=report,change=None,submitted=request):
            raw_bytes=harness.encode(obj)
            meta=dict(host='10.4.42.241',rc=0,stdout_sha256=sha(raw_bytes),stderr_sha256=sha(b''),
                      request_sha256=sha(submitted))
            if change:meta.update(change)
            return b.accept_load(*args,raw_bytes,submitted,meta)
        case('R5.no_release',receive(),'SIBLING_PAIR_ONLY')
        reject('R5.request',lambda:receive(submitted=request+b'\n'),b.Hold,'request')
        for key,value in [('host','other'),('rc',4),('rc',False),('rc','timeout'),
                          ('request_sha256','wrong'),('stdout_sha256','wrong'),('stderr_sha256','wrong')]:
            reject('R5.meta.'+key+'.'+str(value),lambda:receive(change={key:value}),b.Hold,'transport')
        for key,value in [('scoring_process_attested',True),('kind','SYNTHETIC_ONLY'),
                          ('loaded',['numpy','h5py','cl131']),('review_sha256',args[3]),
                          ('base_stdout_sha256',args[4]),('env_pin',sha(b'other')),
                          ('resolved_only',list(report['resolved_only'][:-1]))]:
            reject('R5.'+key,lambda:receive(obj={**report,key:value}),b.Hold,
                   'members' if key=='resolved_only' else 'witness')
        bad=copy(report)
        bad['packet']['body']['versions']['python']='3.10.78'
        reject('R5.packet',lambda:receive(bad),b.Hold,'witness')
        case('R5.still_one',len(calls),1)
        case('R5.no_target_import',all(n not in sys.modules for n in module.INNER+module.OUTER+b.LIBS),True)
        for group in ('R1','R2','R3','R4','R5'):
            log('GROUP',group,sum(n.startswith(group+'.') for n in checks))
        log('TOTAL PC cases',len(checks),'unique',len(set(checks)))
        for key in ('C6409','C6410','C6411','C6413','C6414'):raw(key)
        me()
        log('RESULT: PASS')
    except BaseException:
        traceback.print_exc(file=out)
        raise
print('29K PC synthetic only.')
