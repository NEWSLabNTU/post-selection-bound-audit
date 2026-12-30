"""29N P06 new software-only interfaces, PC only. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C8190": [
  "cl_mainline_coord_resume_20261226/takeover/P06_08_P09_NEXT_29N.md",
  "e0514c4260ee8b36bb33e63d172bc46a84f79bec64a8b999d41c189597fb1ad6"
 ],
 "C8191": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_08_P09_NEXT_29N.txt",
  "b9d0c19516afbe049f1e4a0f5838b5a4d89de55a5ea3f0df3ecded018544d821"
 ],
 "C8280": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/soft06_live.py",
  "56b56079e11748040c89c71db5cc1a1ddd05ff513d6b0dac113b51f89203c352"
 ],
 "C8281": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/soft06_pc.py",
  "74b6060e0db8847025eed0033d94c36419dec6ad479cdc3ddc15213eb881650e"
 ],
 "C6411": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/bind29k.py",
  "2df5f3238662ef0346817e91a0c9e31c581e05e7a1a246fb9f493a5519037066"
 ],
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
 "C4416": [
  "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
  "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
 ],
 "C5832": [
  "cl_mainline_coord_resume_20261226/takeover/records/bind131_29n.txt",
  "6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"
 ],
 "C5878": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md",
  "74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"
 ],
 "C5934": [
  "cl_mainline_coord_resume_20261226/takeover/p06_later_29n/envpath/HANDOFF_P06_ENVPATH_29N.md",
  "bbc0111f9cd1f70fddc39396815ae9e37851908bc764ecc55b6e269e84904fcf"
 ],
 "C6804": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md",
  "3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384"
 ],
 "C5180": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md",
  "a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/accept_soft_n.txt').open('x',encoding='utf-8') as out:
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
    for k,n,h in (('C8290','PLAN_SOFT_N.md',sys.argv[2]),('C8291','CLAIMS_PLAN_SOFT_N.txt',sys.argv[3])):pins[k]=[str((W/n).relative_to(T)),h]
    pair('C8290','C8291')
    import ast, types, traceback
    from copy import deepcopy
    def cases():
        pair('C8190','C8191')
        blobs={k:raw(k) for k in pins if k not in ('C8190','C8191','C8290','C8291')}
        checked=[]
        def check(tag,value,want):
            eq(tag,value,want)
            checked.append(tag)
        def reject(tag,why,fn):
            try:
                fn()
            except ValueError as exc:
                got=str(exc)
            else:
                got='ACCEPTED'
            check(tag,got,why)
        def module(name,k):
            obj=types.ModuleType(name)
            exec(compile(blobs[k],name+'.py','exec',dont_inherit=True),obj.__dict__)
            return obj
        def enc(x):
            return (json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
        pc=module('pc','C8281')
        live=module('extension','C8280')
        orig=module('original','C6411')
        check('A.program pins',(pc.BIND,pc.EXT,pc.TEMPLATE,pc.TRIO),
              tuple(pins[k][1] for k in ('C6411','C8280','C6410','C5832')))
        check('A.ten originals',orig.SOURCES,{k:pins[k] for k in
            ('C6018','C6020','C4607','C5046','C4231','C3201','C3206','C4063','C6409','C6410')})
        files={Path(p).name:blobs[k] for k,(p,h) in orig.SOURCES.items()}
        inner=orig.programs(files)
        origin=orig.definitions(files)
        old={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(blobs['C4607']).body
             if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)
             and n.targets[0].id in ('INNER','OUTER')}
        nine=('python','header','numpy','native','numpy.METADATA','numpy.RECORD',
              'h5py','h5py.METADATA','h5py.RECORD')
        outer=old['OUTER']
        names=old['INNER']+outer
        libs=('numpy','h5py')
        scope=dict(step='01_s06_f3',purpose='minimum_usability_gate',seed=20261006)
        check('A.scope',(orig.SCOPE,origin.SCOPE,pc.SCOPE,live.SCOPE),(scope,)*4)
        check('A.ordered names',(pc.INNER,pc.OUTER,live.INSIDE,live.OUTSIDE,pc.NINE,pc.LIBS,live.LIBS),
              (old['INNER'],outer,old['INNER'],outer,nine,libs,libs))
        check('A.inner count and identity',(len(inner['inner']),sorted(inner['inner'])),(15,sorted(old['INNER'])))
        check('A.paths',sorted(origin.PATHS),sorted(nine+outer))
        check('A.dist',origin.DIST,dict(numpy='numpy-2.2.6.dist-info/',h5py='h5py-3.16.0.dist-info/'))
        history=blobs['C4416'].decode('utf-8-sig').splitlines()
        for i,key in [(18,'alias'),(19,'exe'),(45,'numpy'),(46,'native'),(60,'host')]:
            check('A.continuity.'+key,origin.LOCK[key] in history[i-1],True)
        check('A.numpy.version','2.2.6' in history[67],True)
        three=json.loads(blobs['C5832'].decode('utf-8-sig').splitlines()[37].split(' ',1)[1])
        check('A.three static only',three,{k:dict(path=p,real=p,sha256=h) for k in outer[1:]
              for p,size,h in [origin.LOCK['external'][k]]})
        gate=origin.LOCK['external']['cl149_gate']
        check('A.gate identity',[gate[0],gate[1]],[origin.PATHS['cl149_gate'],14560])
        request=dict(status='REQUEST_ONLY_NO_RELEASE',scope=scope,host=origin.LOCK['host'],
            install_prefix=origin.PREFIX,alias=origin.LOCK['alias'],
            installation={k:origin.PATHS[k] for k in nine},
            installation_request=['authenticated original build ID or distribution hash per component',
                'map alias and each installed file to this host, prefix, package and version',
                'file identity = path, real, sha256 for each of the nine entries'],
            versions_observed_only={'python':'3.10.22','numpy':'2.2.6','h5py':'3.16.0'},
            gate_release=dict(target=gate[0],length_observed_only=gate[1],sha256_observed_only=gate[2],
                required=['original release identity and module digest','mapping to this exact host and installation']),
            deployment=['bind release, prefix and installed files to host',
                        'attest deployment of the exact step 01 package including the 15 fixed inner files',
                        'link to independently reviewed environment and source documents'],
            reusable_static_only=dict(CL131=sorted(three),source='C5832 L38 and C5878 L5'),
            roles=['installation','gate_release','deployment'],allow_one_record_covering_all=True,
            issue_and_normalize='coordinator must authenticate the evidence before supplying any external pin',
            missing='Unverified origin or mapping prevents assembly. No repeat measurements requested.')
        dest=W/'records/ORIGIN_REQUEST_N.json'
        data=(json.dumps(request,indent=2,ensure_ascii=False)+'\n').encode()
        with dest.open('xb') as f:eq('request saved',f.write(data),len(data))
        eq('request readback',sha(dest.read_bytes()),sha(data))

        # All runtime state below is synthetic. No alias resolves outside the virtual mapping.
        vfs={}
        def file(k):
            p='/synthetic/'+k.replace('.','/')+('.py' if k in names else '.fixture')
            data=('VALUE = '+repr('fixture '+k)+'\n').encode('ascii')
            vfs[p]=data
            return dict(path=p,real=p,sha256=sha(data))
        inventory={k:file(k) for k in nine+names}
        versions=dict(python='V0',numpy='V1',h5py='V2')
        python=inventory['python']
        host='FAKE'
        runtime=dict(host=host,python=python,versions=versions,modules={k:inventory[k] for k in libs+names})
        base=dict(kind='INSTALL_CANDIDATE_ONLY',scope=scope,python=python,host=host,versions=versions,
                  modules={k:inventory[k] for k in libs+outer},
                  installation={k:inventory[k] for k in nine if k not in ('python',*libs)})
        docs={k:('FICTION '+k).encode() for k in ('deployment','installation','gate_release')}
        lengths=len(vfs[inventory['cl149_gate']['path']])
        lock=dict(host=host,alias='/synthetic/alias',python=python['path'],
                  external={'cl149_gate':[inventory['cl149_gate']['path'],lengths,inventory['cl149_gate']['sha256']]})
        trio={k:inventory[k] for k in outer[1:]}
        env=dict(scope=scope,origin='SYNTHETIC_ONLY',runtime=runtime)
        appr=dict(environment=env,deployment_sha256=sha(docs['deployment']))
        proj=dict(scope=scope,host=host,alias=lock['alias'],versions=versions,gate_size=lengths,
                  files={k:inventory[k] for k in nine+outer},documents={k:sha(v) for k,v in docs.items()})
        def sources(projection=proj,documents=docs,approval=appr):
            s=dict(base=enc(base),approval=enc(approval),projection=enc(projection))
            return dict(**s,documents=documents,pins={k:sha(v) for k,v in s.items()},lock=lock,trio=trio)
        s=sources()
        ep=s['pins']
        proof=pc.reviewed_sources(**s)
        check('B.positive',proof,dict(source_pin=ep['projection'],native=inventory['native']))
        for role in ('installation','gate_release','deployment'):
            reject('B.changed.'+role,'unverified source '+role,
                   lambda:pc.reviewed_sources(**sources(documents={**docs,role:b'bad'})))
        reject('B.absent','roles',lambda:pc.reviewed_sources(**sources(documents={k:v for k,v in docs.items() if k!='installation'})))
        for key in ('base','approval','projection'):
            reject('B.pin.'+key,key+' pin',lambda:pc.reviewed_sources(**{**s,key:s[key]+b' '}))
        for key,value,err in [('alias','/synthetic/alias2','host or alias'),('host','OTHER','host or alias'),
                ('gate_size',lengths+1,'gate release'),('scope',dict(scope,step='other'),'scope'),
                ('versions',dict(versions,h5py='V3'),'versions')]:
            reject('B.'+key,err,lambda:pc.reviewed_sources(**sources(projection={**proj,key:value})))
        for k in nine+outer:
            changed=deepcopy(proj)
            changed['files'][k]['sha256']=sha(b'changed')
            reject('B.identity.'+k,k+' correspondence',lambda:pc.reviewed_sources(**sources(projection=changed)))
        reject('B.deployment','deployment binding',lambda:pc.reviewed_sources(**sources(
               approval=dict(appr,deployment_sha256=sha(b'wrong')))))
        reject('B.trio','CL131',lambda:pc.reviewed_sources(**{**s,'trio':dict(trio,cl131=inventory['numpy'])}))
        reject('B.gate.target','gate release',lambda:pc.reviewed_sources(**{**s,'lock':dict(lock,
               external={'cl149_gate':['/elsewhere',*lock['external']['cl149_gate'][1:]]})}))
        shared={k:docs['deployment'] for k in docs}
        joint=dict(proj,documents={k:sha(v) for k,v in shared.items()})
        check('B.single document',pc.reviewed_sources(**sources(projection=joint,documents=shared)),
              dict(source_pin=sha(enc(joint)),native=inventory['native']))
        bound=dict(environment=env,env_pin=sha(enc(env)),base_stdout_sha256=ep['base'],review_sha256=ep['approval'],deployed=True)
        prior=dict(kind='SIBLING_ONLY',loaded=libs,resolved_only=names,scoring_process_attested=False,
              env_pin=bound['env_pin'],base_stdout_sha256=ep['base'],review_sha256=ep['approval'],
              packet=dict(scope=scope,kind='runtime_observed',origin='P06_29K_MEASURED',body=runtime))
        native='numpy._core._multiarray_umath'
        expected=dict(kind='SOFTWARE_ONLY_06',scope=scope,loaded=list(libs+names),native=native,
              same_process=True,scoring_process_attested=False,authorized=False,
              env_pin=sha(enc(env)),review_sha256=ep['approval'],base_stdout_sha256=ep['base'],source_pin=sha(enc(proj)))
        NS=types.SimpleNamespace

        def simulate(fault=None,collector=None):
            # Only the test module's globals are rebound. sys.modules and the host hooks stay untouched.
            if collector is None:collector=module('collector','C8280')
            mods={}
            hook=[]
            mem=dict(vfs)
            class Virtual:
                def __init__(self,p):self.p=p
                def is_absolute(self):return self.p.startswith('/synthetic/')
                def resolve(self,strict):return self.p if strict and self.p in mem else ''
                def read_bytes(self):return mem[self.p]
            def make(name):
                obj=types.ModuleType(name)
                path=inventory['native' if name==native else name]['path']
                obj.__file__=path
                obj.__spec__=NS(name=name,origin=path)
                if name in libs:obj.__version__=versions[name]
                return obj
            mods.update({k:make(k) for k in (*libs,native)})
            fake=NS(modules=mods,path=['/synthetic/'],executable=python['path'],version='V0 fixture',addaudithook=hook.append)
            proc=NS(pid=41)
            def importer(name):
                if name in mods:return mods[name]
                obj=mods[name]=make(name)
                path=obj.__file__
                src=mem[path]
                if name==names[-1] and fault=='code':src=b'VALUE = 404\n'
                code=compile(src,path,'exec',dont_inherit=True)
                if not(fault=='event' and name==names[-1]):hook[0]('exec',(code,))
                if fault=='duplicate' and name==names[-1]:hook[0]('exec',(code,))
                exec(code,obj.__dict__)
                if name==names[-1]:
                    if fault=='pid':proc.pid+=1
                    if fault=='replaced':mods[names[0]]=make(names[0])
                    if fault=='lib':mods['h5py']=make('h5py')
                    if fault=='return':return make(name)
                    if fault=='path':fake.path[0]='/another/'
                    if fault=='after':mem[inventory[names[0]]['path']]=b'changed'
                return obj
            collector.sys=fake
            collector.os=NS(getpid=lambda:proc.pid)
            collector.Path=Virtual
            collector.socket=NS(gethostname=lambda:host)
            collector.importlib=NS(import_module=importer)
            original=deepcopy(prior)
            if fault=='preloaded':mods[names[0]]=make(names[0])
            if fault=='version':mods['numpy'].__version__='changed'
            if fault=='native':mods[native].__spec__.origin='/elsewhere'
            if fault=='before':mem[inventory[names[-1]]['path']]=b'changed'
            if fault=='interpreter':fake.executable='/other'
            if fault=='prior':original['env_pin']=sha(b'other')
            if fault=='witness':original['scoring_process_attested']=True
            return collector.collect(original,bound,proof)
        actual=simulate()
        check('C.full',actual,expected)
        for name,reason in [('event','actual executions'),('code','executed code'),('duplicate','executed code'),
            ('pid','same process'),('path','same process'),('replaced','executed module replaced'),
            ('lib','library replacement'),('return','import result'),('preloaded','preloaded'),
            ('version','library version'),('native','module identity'),('before','software bytes'),
            ('after','software bytes'),('interpreter','interpreter'),('prior','same witness'),('witness','same witness')]:
            reject('C.'+name,reason,lambda:simulate(name))

        # Compile old seven literal buffers into a candidate in memory. Do not run a shell.
        template=blobs['C6410']
        source=blobs['C8280']
        seven={k:files[k] for k in orig.MODULES}
        submitted=pc.compose(template,source,seven,bound,proof)
        check('D.unchanged launch',submitted.splitlines()[:5],template.splitlines()[:5])
        shell,sub=submitted.split(b"<<'P06_LOAD_PY'\n",1)
        body,tail=sub.rsplit(b'\nP06_LOAD_PY',1)
        check('D.delimiter',tail,b'\n')
        tree=ast.parse(body)
        main=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='main')
        a,b,c,d=ast.literal_eval(main.body[0].body[0].value)
        check('D.seven unchanged',{k:sha(v) for k,v in a.items()},{k:sha(v) for k,v in seven.items()})
        check('D.envelope',(b==bound,c==proof,sha(d)),(True,True,pins['C8280'][1]))
        check('D.no placeholder',orig.TOKEN in submitted,False)
        reject('D.template','program drift',lambda:pc.compose(template+b' ',source,seven,bound,proof))
        reject('D.extension','program drift',lambda:pc.compose(template,source+b' ',seven,bound,proof))
        # Exercise this assembly's main with an isolated original-observation stub and virtual imports.
        import io
        ns=types.ModuleType('fake_main')
        exec(compile(tree,'fictional_software_only','exec',dont_inherit=True),ns.__dict__)
        ref=ns.original
        def install(n,data,h):
            if n!='soft06_live':raise RuntimeError('unplanned module')
            collector=ref(n,data,h)
            def collected(x,y,z):
                if (x,y,z)!=(prior,bound,proof):raise RuntimeError('assembly')
                return simulate(collector=collector)
            return NS(collect=collected)
        ns.original=install
        ns.observe=lambda x,y:prior if x==seven and y==bound else None
        ns.sys=NS(stdout=NS(buffer=io.BytesIO()))
        check('D.mock main rc',ns.main(),0)
        wire=ns.sys.stdout.buffer.getvalue()
        check('D.single frame',wire,enc(expected))
        # Test only the new transport layer with a fixed synthetic request in place of final issuance.
        # No normalized production inputs or final command are emitted.
        pc2=module('pc_receiver','C8281')
        fake_sources=dict(approval=enc(appr),pins=ep)
        pc2.render=lambda **kw:submitted if kw==fake_sources else None
        m=dict(host='10.4.42.241',rc=0,request_sha256=sha(submitted),stdout_sha256=sha(wire),stderr_sha256=sha(b''))
        def receive(data=wire,req=submitted,meta=m,ret=0):
            return pc2.accept(data,req,meta,ret,**fake_sources)
        check('E.receipt',receive(),'SOFTWARE_ONLY_06')
        for key,val in [('host','other'),('rc',False),('request_sha256',sha(b'x')),
                       ('stdout_sha256',sha(b'y')),('stderr_sha256',sha(b'z'))]:
            reject('E.'+key,'transport',lambda:receive(meta={**m,key:val}))
        reject('E.request','transport',lambda:receive(req=submitted+b' '))
        reject('E.local exit','transport',lambda:receive(ret=1))
        for key,val in [('authorized',True),('scoring_process_attested',True),('same_process',False),
                         ('source_pin',sha(b'x')),('loaded',expected['loaded'][:-1])]:
            bad=enc({**expected,key:val})
            reject('E.'+key,'exact frame',lambda:receive(data=bad,meta=dict(m,stdout_sha256=sha(bad))))
        reject('E.second frame','exact frame',lambda:receive(data=wire+wire,meta=dict(m,stdout_sha256=sha(wire+wire))))
        for tag,want in [('A',15),('B',30),('C',17),('D',9),('E',14)]:
            eq('COUNT '+tag,sum(k.startswith(tag+'.') for k in checked),want)
        eq('COUNT distinct',len(set(checked)),85)
        for k,b in blobs.items():eq('post '+k,sha((T/pins[k][0]).read_bytes()),pins[k][1])
        me()
        log('RESULT: PASS')
    try:cases()
    except BaseException:
        traceback.print_exc(file=out)
        raise
print('PC-only new scope. See records/accept_soft_n.txt.')
