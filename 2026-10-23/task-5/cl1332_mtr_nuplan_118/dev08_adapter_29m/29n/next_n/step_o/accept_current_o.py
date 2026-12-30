"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C8400": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "C8401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
  "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
 ],
 "C8470": [
  "cl_mainline_coord_resume_20261226/takeover/P12_PREP_ENGINEERING_REPAIR_29O.md",
  "59cbb7ea4c65c32dbeb72277a67927c1eab0f8d1196f8322c00c008ff3438665"
 ],
 "C8471": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_PREP_ENGINEERING_REPAIR_29O.txt",
  "35985075954287258c30e75e9d3aafb0d2feb3d8dd510ab2ec0f79d59130a6e0"
 ],
 "C8514": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/current_o.py",
  "99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"
 ],
 "C8515": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_o.py",
  "4ebf1e5c40c61975b0b6e613c00aae89cbe9e10940389a58e67d844b070c35a0"
 ],
 "C8516": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/DRAFT_NOTE_O.txt",
  "ac259da581f40b353ebde291fbbd36a261f65bd2ac335d8864f0e1791c9408d2"
 ],
 "C8517": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py",
  "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
 ],
 "C4063": [
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "C5832": [
  "cl_mainline_coord_resume_20261226/takeover/records/bind131_29n.txt",
  "6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"
 ],
 "C4416": [
  "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
  "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
 ],
 "C5046": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C8462": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "C8463": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
  "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
 ],
 "C8464": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/registered_scores.py",
  "74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9"
 ],
 "C5827": [
  "cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2"
 ],
 "C5833": [
  "cl_mainline_mtr_nuplan_dev_20261226/GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md",
  "c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8"
 ],
 "C8513": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/basis_current_o.txt",
  "31ef178531ea6cc0cc3ace3ce52d1f3959d4d3420d460c99706d16f4c668956b"
 ],
 "C5878": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md",
  "74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/accept_current_o.txt').open('x',encoding='utf-8') as out:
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
    for k,n,h in (('C8520','PLAN_CURRENT_O.md',sys.argv[2]),('C8521','CLAIMS_PLAN_CURRENT_O.txt',sys.argv[3])):pins[k]=[str((W/n).relative_to(T)),h]
    pair('C8520','C8521')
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
        pair('C8470','C8471')
        import difflib
        from pathlib import PurePosixPath as PP
        def artifact(name,b):
            f=W/'records'/name
            with f.open('xb') as fd:fd.write(b)
            eq('readback '+name,sha(f.read_bytes()),sha(b))
        artifact('ENTRY_DRAFT.diff',''.join(difflib.unified_diff(
            data['C8515'].decode().splitlines(True),data['C8517'].decode().splitlines(True),
            'entry_o.py','entry_current_o.py')).encode())
        core=mod('C8514')
        adapter=mod('C8517')
        inputs={k:data[c] for k,c in zip(('inner','three','historic','admin'),('C4063','C5832','C4416','C5046'))}
        admin,base=core.fixed(inputs)
        yes('A.preserved',sorted(base['modules']),sorted(set(admin.MODULES)-{'numpy','h5py','cl149_gate'}))
        yes('A.entry_source',sha(data['C8462']),base['modules']['scoring_entries']['sha256'])
        no('A.release','local releases',lambda:core.fixed(dict(inputs,three=inputs['three']+b' ')))
        top=ast.parse(data['C8462']).body[-1]
        yes('A.cli', [top.lineno,top.end_lineno,ast.unparse(top.test)], [149,155,"__name__ == '__main__'"])
        roots=PP(base['python']).parent.parent/'lib/python3.10/site-packages'
        def file(p,h=None):return dict(path=str(p),real=str(p),sha256=h)
        required=dict(base['modules'],cl149_gate=file(base['gate']),numpy=file(roots/'numpy/__init__.py',base['numpy']),
                      h5py=file(roots/'h5py/__init__.py'))
        form=dict(scope=core.SCOPE,origin='INDEPENDENT_CURRENT_29O',history='UNVERIFIED',alias=base['alias'],
            runtime=dict(modules=required,host=base['host'],python=file(base['python'],base['exe']),
                         versions=dict(python=None,numpy='2.2.6',h5py=None)),
            native={core.NP:file(roots/'numpy/_core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so',base['native']),
                    'h5py.<required_extensions>':None},
            documents=dict.fromkeys(core.ROLES),deployment=None,
            imports=dict(scope='SOFTWARE_ONLY_NO_DATA',reviewed_before_entry=None,binding=None),
            peer=dict(host=None,versions=dict(python=None,numpy=None,h5py=None)))
        artifact('CURRENT_O.in.json',core.encode(form))
        no('A.inert','roles',lambda:core.prepare(inputs,core.encode(form),sha(core.encode(form)),{}))
        # Only invented files enter the execution boundary below.
        store={}
        def put(p,b):
            store[p]=b
            return file(p,sha(b))
        home='/fake/site'
        folder=home+'/r3/bundle_s06/candidate_01'
        req=home+'/dev0607_control/01_s06_f3/request.json'
        libs='/fake/prefix/lib/python3.10/site-packages/'
        exe='/fake/prefix/bin/python3.10'
        mods={}
        for k in admin.MODULES:
            p=libs+k+'/__init__.py' if k in ('numpy','h5py') else folder+'/'+k+'.py'
            mods[k]=put(p,('NAME='+repr(k)+'\n').encode())
        ent=mods['scoring_entries']['path']
        ext={core.NP:put(libs+'numpy/_core/_multiarray_umath.fixture.so',b'np'),
             'h5py.h5':put(libs+'h5py/h5.fixture.so',b'hf')}
        runtime=dict(modules=mods,host='mock',python=put(exe,b'python'),versions=dict(python='3.10.99',numpy='2.2.6',h5py='synthetic'))
        anchor=dict(modules=deepcopy({k:v for k,v in mods.items() if k in base['modules']}),
            alias='/fake/prefix/bin/python',host='mock',python=exe,exe=sha(b'python'),
            numpy=mods['numpy']['sha256'],native=sha(b'np'),gate=mods['cl149_gate']['path'])
        docs={k:('mock '+k).encode() for k in core.ROLES}
        docs['gate_source']=store[anchor['gate']]
        bundle=dict(scope=core.SCOPE,runtime=runtime,alias=anchor['alias'],native=ext)
        lock=sha(core.encode(bundle))
        ref=dict(**bundle,history='UNVERIFIED',origin='INDEPENDENT_CURRENT_29O',
            documents={k:sha(v) for k,v in docs.items()},deployment=lock,
            imports=dict(binding=lock,reviewed_before_entry=True,scope='SOFTWARE_ONLY_NO_DATA'),
            peer=dict(host='mock',versions=deepcopy(runtime['versions'])))
        def review(r=ref,documents=docs,pin=None):
            b=core.encode(r)
            return core.review(b,pin or sha(b),documents,anchor,admin)
        approved=review()
        yes('B.match',approved['comparison'],dict(host=True,python=True,numpy=True,h5py=True))
        yes('B.history',[approved['history'],approved['authorization']],['UNVERIFIED',False])
        no('B.pin','approval pin',lambda:review(pin=sha(b'other')))
        for key in sorted(docs):
            no('B.'+key,'document '+key,lambda:review(documents=dict(docs,**{key:b'unrelated'})))
        for path,bad,exc in [
            ('scope.step','02_s06_score','scope'),('history','VERIFIED','form'),('origin','OBSERVED','scope'),
            ('alias','/fake/new','python'),('runtime.versions.numpy','2.2.7','versions'),
            ('runtime.versions.h5py','','versions'),('runtime.modules.cl131.sha256',sha(b'?'),'fixed modules'),
            ('runtime.modules.cl149_gate.sha256',sha(b'?'),'gate release'),
            ('runtime.modules.numpy.sha256',sha(b'?'),'numpy entry'),
            ('runtime.modules.h5py.path','/fake/unreviewed.py','library location'),
            ('deployment',sha(b'?'),'deployment'),('imports.reviewed_before_entry',False,'import review'),
            ('peer.host','','peer')]:
            x=deepcopy(ref)
            obj=x
            for k in path.split('.')[:-1]:obj=obj[k]
            obj[path.split('.')[-1]]=bad
            no('B.'+path,exc,lambda:review(x))
        x=deepcopy(ref)
        x['peer']['versions']['h5py']='different'
        yes('B.compare',review(x)['comparison'],dict(host=True,python=True,numpy=True,h5py=False))
        x=deepcopy(ref)
        del x['native']['h5py.h5']
        no('B.no_native','native coverage',lambda:review(x))
        x=deepcopy(ref)
        x['native'][core.NP]['path']=libs+'numpy/bad.so'
        no('B.native_path','native location',lambda:review(x))
        # Inject APIs to exercise the exact callbacks without changing the local interpreter.
        def sample(change=''):
            checked=deepcopy(approved)
            issued=dict(reference=checked['reference'],scope=deepcopy(core.SCOPE),parent=12,request_path=req,
                        **{k:sha(k.encode()) for k in ['request','worker','start','issue_pin']})
            mem=store.copy()
            main=types.ModuleType('__main__')
            main.__file__=ent
            hooks=[]
            trace=[None]
            api=NS(argv=[ent],path=[folder],modules={'__main__':main},gettrace=lambda:trace[0],
                   settrace=lambda f:trace.__setitem__(0,f),addaudithook=hooks.append)
            ident=[11,12,'mock',exe,'3.10.99']
            platform=NS(interpreter=api,identity=lambda:tuple(ident),source=mem.__getitem__,
                        real=lambda p:exe if p==anchor['alias'] else p)
            actions=[]
            rows=[]
            def once(record):
                actions.append(('durable',list(api.argv)))
                rows.append(json.loads(record))
                return record+b'!' if change=='readback' else record
            def original():
                actions.append(('args',list(api.argv)))
                return ('f3',req,sha(b'wrong') if change=='arguments' else issued['request'])
            if change=='issued':issued['parent']+=1
            if change=='exe':ident[3]+='x'
            if change=='authority':issued['extra']=False
            if change=='preexisting':api.modules['cl131']=object()
            if change=='before':mem[ent]+=b' '
            if change=='trace':api.settrace=lambda f:None
            code=adapter.arm(checked,issued,admin=admin,write_once=once,original_args=original,platform=platform)
            for k,v in {**mods,**ext}.items():
                if k=='wfledger.radii' or (change=='unloaded' and k=='h5py.h5'):continue
                p=v['path']
                if k!='scoring_entries':
                    obj=types.ModuleType(k)
                    obj.__file__=p
                    obj.__spec__=NS(name=k,origin=p)
                    if k in ('numpy','h5py'):obj.__version__=runtime['versions'][k]
                    api.modules[k]=obj
                if not p.endswith('.py') or (k=='numpy' and change=='event'):continue
                b=mem[p]+(b'OTHER=1\n' if k=='numpy' and change=='foreign' else b'')
                hooks[0]('exec',(code if k=='scoring_entries' else compile(b,p,'exec',dont_inherit=True),))
            main.gate=api.modules['cl149_gate']
            main.run=lambda:None
            if change=='version':api.modules['h5py'].__version__='other'
            if change=='spec':api.modules['h5py'].__spec__.origin+='x'
            if change=='binding':main.gate=None
            if change=='pid':ident[0]+=1
            if change=='changed':mem[exe]+=b'!'
            if change=='object':api.modules['numpy']=deepcopy_module=types.ModuleType('numpy')
            if change=='object':
                deepcopy_module.__file__=mods['numpy']['path']
                deepcopy_module.__spec__=NS(name='numpy',origin=deepcopy_module.__file__)
                deepcopy_module.__version__='2.2.6'
            frame=NS(f_code=code,f_globals=vars(main),f_lineno=150 if change=='late' else 149)
            watch=trace[0]
            watch(frame,'line',None)
            watch(frame,'line',None)
            return actions,rows,api.argv,trace[0]
        actions,rows,argv,final=sample()
        yes('C.receipt_first',actions,[('durable',[ent]),('args',[ent])])
        yes('C.original',[argv,final],[[ent,'f3',req,sha(b'request')],None])
        yes('C.once',len(rows),1)
        yes('C.located',rows[0]['located_only'],['wfledger.radii'])
        yes('C.loaded',rows[0]['loaded'],sorted((set(mods)|set(ext))-{'wfledger.radii'}))
        yes('C.identity',[rows[0][k] for k in ('pid','parent','authorization','history')],[11,12,False,'UNVERIFIED'])
        for change,why in [('issued','attempt'),('exe','interpreter'),('authority','approved projection'),
            ('preexisting','clean entry'),('before','preload bytes'),('trace','trace'),
            ('unloaded','not loaded'),('event','executed object'),('foreign','executed code'),
            ('version','actual versions'),('spec','loaded spec'),('binding','main binding'),
            ('pid','context'),('changed','startup bytes'),('object','executed object'),
            ('late','entry boundary missed'),('readback','readback'),('arguments','arguments')]:
            no('C.'+change,why,lambda:sample(change))
        eq('counts',counts,dict(A=5,B=26,C=24))
        eq('total',sum(counts.values()),55)
    try:cases()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finish()
print('PC-only synthetic. Original output under records.')
