from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent.parent
T=W.parents[9]
O=W.parents[4]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'step_q6'/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    # All verification targets are pinned ordinary code, releases or inactive templates.
    import ast,types
    from copy import deepcopy
    from types import SimpleNamespace as NS, ModuleType
    from importlib.machinery import ExtensionFileLoader as Ext
    from pathlib import PurePosixPath as PP
    plan,receipt=sys.argv[2:4]
    pair(W/'PLAN_ENV_29Q4.md',plan,receipt)
    files={
     "C9812": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/current_q4.py",
      "49ee6204cba066f47951ea81549c2a4efdacd4f26fe59deee6b165501596145f"
     ],
     "C9813": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py",
      "ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"
     ],
     "C9814": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/runtime_q4.py",
      "a0f8636851eeb88217120ada228e99c394478c45b9ae0247918a83865d595bf6"
     ],
     "C9815": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/link06_q4.py",
      "b16384d3cf33bbef7d4f18c772c9708ef9aeb26e3dca4bb79fcf7f7d627cd382"
     ],
     "C9818": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/CURRENT_Q4.in.json",
      "a259afbfe0cef5a65b530d69ca520dd69f0dab819125d940c906f4d9bb905da2"
     ],
     "C9819": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/WORKER_LINK_Q4.in.json",
      "7a3d5b3aae41a1f5d7ad573959aedc22f4f35efe74adf4dad4f10b68e07df353"
     ],
     "C9820": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/worker.diff",
      "e1249c7007fafb5baedbd5eabad712f5ee4c00c6ab7a028054a35f1b409530ad"
     ],
     "C9821": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/current.diff",
      "d638a068cea07122a9ac05b0c0db319297c175f6c307d4e0e27f8da6b40d365d"
     ],
     "C9822": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/link.diff",
      "8000c6e53c315701007e6c00ed1b4fdf8660e90ae61586be27d0f60d420cb829"
     ],
     "C7696": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json",
      "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
     ],
     "C7697": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt",
      "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
     ],
     "C8820": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/link06.py",
      "49f77acc8e01a0c559e1da3690b85dbc311c5989fcb9e987b42fcfd938977431"
     ],
     "C8821": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/WORKER_LINK_06.in.json",
      "ba4550f1e8399abd12d54be19f78e06a620712e1cbd0fee11a44701adc7bdad2"
     ],
     "C8514": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/current_o.py",
      "99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"
     ],
     "C8517": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py",
      "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
     ],
     "C3201": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
      "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
     ],
     "C4063": [
      "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
      "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
     ],
     "C4416": [
      "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
      "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
     ],
     "C5046": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
      "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
     ],
     "C570": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/software_p.py",
      "35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883"
     ],
     "C8928": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json",
      "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
     ],
     "C5820": [
      "cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt",
      "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
     ],
     "C8462": [
      "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
      "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
     ]
    }
    data={k:pin(T/f,h) for k,(f,h) in files.items()}
    def module(k):
        m=ModuleType('toy_'+k)
        m.__file__=str(T/files[k][0])
        if k=='C9815':
            # Static site paths only. Never open them, or replace pathlib process-wide.
            import builtins
            def imported(name, globals=None, locals=None, fromlist=(), level=0):
                if name=='pathlib' and fromlist==('Path',) and not level:
                    return NS(Path=PP)
                return builtins.__import__(name,globals,locals,fromlist,level)
            m.__dict__['__builtins__']=dict(vars(builtins),__import__=imported)
        exec(compile(data[k],m.__file__,'exec',dont_inherit=True),vars(m))
        return m
    base,src,monitor,link,adapter,sw=map(module,('C9812','C9813','C9814','C9815','C8517','C570'))
    counts=[0,0]
    def yes(name,a,b):
        eq('POS '+name,a,b)
        counts[0]+=1
    def no(name,why,fn):
        try:fn()
        except ValueError as err:actual=str(err)
        else:actual='accepted'
        eq('NEG '+name,actual,why)
        counts[1]+=1
    enc=base.encode
    prior,r,three=map(data.__getitem__,('C8928','C7696','C7697'))
    d=src.eight(r,three)
    template=src.template(prior,r,three)
    inputs=dict(inner=data['C4063'],three=three,historic=data['C4416'],admin=data['C5046'])
    admin,anchor=base.fixed(inputs)
    def program_ver(raw):
        if raw!=data['C8514'].replace(b'6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c',sha(three).encode()):
            raise ValueError('delta')
        return True
    yes('A.minimal',program_ver(data['C9812']),True)
    no('A.other_byte','delta',lambda:program_ver(data['C9812']+b' '))
    yes('A.layout',enc(template)==data['C9818'] and len(template['runtime']['modules'])==21 and
        not set(sw.CHILD).intersection(template['runtime']['modules']) and
        all(anchor['modules'][k]==v for k,v in d['core'].items()),True)
    no('A.three','layout',lambda:src.eight(r,three+b'!'))
    no('A.release','release',lambda:src.eight(r+b'!',three))
    manifest={line.split('  ./tools/cl131/')[1]:line.split('  ')[0] for line in data['C5820'].decode('utf-8-sig').splitlines() if '  ./tools/cl131/' in line}
    yes('A.eight',[len(d['core']),len(d['companion']),{k:v['sha256'] for k,v in {**d['core'],**d['companion']}.items()}==sw.SOURCES,all(manifest[n]==h for n,h in src.PINS.items())],[3,5,True,True])
    yes('A.only_numpy',[k for k,v in template['documents'].items() if v],['numpy'])
    yes('A.locks',link.LOCKS,{n:sha(data[k]) for n,k in [('current_q4.py','C9812'),('entry_current_o.py','C8517'),('witness.py','C3201'),('release_q4.py','C9813'),('software_p.py','C570'),('runtime_q4.py','C9814')]})
    def worker(w):
        old=json.loads(data['C8821'])
        lines=old['worker_template'].splitlines(keepends=True)
        lines[3]=lines[3].replace(src.OLD,src.ROOT)
        lines[11]=lines[11].replace('link06.py','link06_q4.py').replace(sha(data['C8820']),sha(data['C9815']))
        old['worker_template']=''.join(lines)
        if w!=old:raise ValueError('worker')
        return (w['status'],w['keeper_pin'],w['worker_sha256'])
    w=json.loads(data['C9819'])
    yes('A.worker',worker(w),('PC_UNISSUED',None,None))
    no('A.old_path','worker',lambda:worker(dict(w,worker_template=w['worker_template'].replace(src.ROOT,src.OLD))))
    yes('A.entry', [ast.parse(data['C8462']).body[-1].lineno,link.ENTRY_PIN],[149,sha(data['C8462'])])
    # No release module is executed. Synthetic issuer documents, no live reference.
    scope=deepcopy(base.SCOPE)
    proof={}
    docs={k:('fiction-'+k).encode() for k in base.ROLES}
    docs['numpy']=data['C4416']
    docs['gate_source']=b'import collections\nGATE_TOY=True\n'
    def auth(k,obj):
        proof[k]=enc(obj)
        proof[k+'_pin']=sha(proof[k])
    def pub(source):
        return dict(origin='INDEPENDENT_CURRENT_RELEASE',module='cl149_gate',file='cl149_gate.py',
                    scope=src.ROLE,cl131_manifest=src.MANIFEST,size=len(source),
                    sha256=sha(source),imports=sw.top(source))
    g=pub(docs['gate_source'])
    auth('publication',g)
    gate_row=src.record(src.GATE,sha(docs['gate_source']))
    py=dict(alias=template['alias'],file=template['runtime']['python'],version='3.10.99')
    site_root=PP(py['file']['path']).parent.parent/'lib/python3.10/site-packages'
    h5=dict(version='0.0.9',entry=src.record(str(site_root/'h5py/__init__.py'),sha(b'h5 toy')),
            native={'h5py.h5':src.record(str(site_root/'h5py/h5.cpython-310-x86_64-linux-gnu.so'),sha(b'extension'))})
    def projection(k,v):
        return dict(origin='INDEPENDENT_RELEASE',host=src.HOST,role=k,document=sha(docs[k]),value=v)
    for k,item in [('python',py),('h5py',h5)]:
        auth(k,projection(k,item))
        yes('B.'+k,src.build(k,proof[k],proof[k+'_pin'],docs[k],prior)==item,True)
        no('B.'+k+'.document',k+' source',lambda:src.build(k,proof[k],proof[k+'_pin'],docs[k]+b'.',prior))
    def changed(k,v):
        raw=enc(projection(k,v))
        return src.build(k,raw,sha(raw),docs[k],prior)
    no('B.alias','python lock',lambda:changed('python',dict(py,alias=py['file']['path'])))
    no('B.python','python lock',lambda:changed('python',dict(py,version='3.11.99')))
    no('B.extension','h5py build',lambda:changed('h5py',dict(h5,native={})))
    no('B.h5name','h5py extension',lambda:changed('h5py',dict(h5,native={'h5py.other':h5['native']['h5py.h5']})))
    yes('B.gate',src.gate(sw,docs['gate_source'],proof['publication'],proof['publication_pin']),gate_row)
    no('B.gate_bytes','gate release',lambda:src.gate(sw,docs['gate_source']+b' ',proof['publication'],proof['publication_pin']))
    bad=enc(dict(g,file='test_scoring_gate.py'))
    no('B.test','publisher',lambda:src.gate(sw,docs['gate_source'],bad,sha(bad)))
    bad=enc(dict(g,imports=[]))
    no('B.inventory','gate release',lambda:src.gate(sw,docs['gate_source'],bad,sha(bad)))
    def site(step,seed,attempt):
        return dict(release=proof['publication_pin'],host=src.HOST,seed=seed,scope=src.ROLE,
            attempt=attempt,files={**d['core'],**d['companion'],'cl149_gate':gate_row},
            imports_reviewed_before_entry=True,other_dependencies_covered_by_original_runner=True)
    def loc(q,step,attempt):
        raw=enc(q)
        return src.location(d,gate_row,raw,sha(raw),proof['publication_pin'],step,attempt)
    for step,seed in [('01_s06_f3',20261006),('02_s06_score',20261006),('03_s07_f3',20261007),('04_s07_score',20261007)]:
        a=sha(step.encode())
        q=site(step,seed,a)
        yes('C.'+step,loc(q,step,a)==q,True)
        no('C.cross.'+step,'site',lambda:loc(q,step,sha(b'other')))
    no('C.dev08','site',lambda:loc(q,'05_s08_f3',a))
    no('C.import','import review',lambda:loc(dict(q,imports_reviewed_before_entry=False),step,a))
    no('C.five','site files',lambda:loc(dict(q,files=d['core']),step,a))
    item=sha(scope['step'].encode())
    auth('site',site(scope['step'],scope['seed'],item))
    def make(version='0.0.9'):
        form=deepcopy(template)
        form['runtime']['versions'].update(python=py['version'],h5py=version)
        form['runtime']['modules'].update(cl149_gate=gate_row,h5py=h5['entry'])
        form['native'].pop('h5py.<required_extensions>')
        form['native'].update(h5['native'])
        form['peer']=dict(host='fiction-peer',versions=deepcopy(form['runtime']['versions']))
        form['deployment']=sha(enc({k:form[k] for k in ['scope','runtime','alias','native']}))
        form['imports'].update(binding=form['deployment'],reviewed_before_entry=True)
        form['documents']={k:sha(v) for k,v in docs.items()}
        payload=enc(form)
        return dict(inputs=inputs,documents=docs,payload=payload,
            issued=dict(scope=scope,reference=sha(payload),issue_pin=item))
    grant=make()
    aa,checked,bound=src.prepare(base,sw,r,prior,grant,proof)
    yes('C.join',[len(checked['environment']['runtime']['modules']),len(bound['companion']),
        checked['comparison'],checked['history'],checked['authorization']],
        [21,5,dict(host=False,python=True,numpy=True,h5py=True),'UNVERIFIED',False])
    no('C.unreviewed_h5','independent builds',lambda:src.prepare(base,sw,r,prior,make('0.0.8'),proof))
    bad=make()
    bad['issued']['scope']=dict(scope,step='02_s06_score')
    no('C.first','first only',lambda:src.prepare(base,sw,r,prior,bad,proof))
    badproof=dict(proof,site_pin=sha(b'site failure'))
    no('C.site','site pin',lambda:src.prepare(base,sw,r,prior,grant,badproof))
    # Bind once with wholly invented launcher proofs. Never call the worker or keeper.
    def ticket(change=False):
        wbuf=b'invented worker'
        req=sha(b'imaginary request')
        rt=checked['environment']['runtime']
        members={'scoring_entries.py':link.ENTRY_PIN,**{'unused'+str(i):sha(str(i).encode()) for i in range(23)}}
        s=dict(control=str(link.CONTROL),bundle=str(link.BUNDLE),mode='f3',split='dev',step=link.STEP,
               seed=scope['seed'],issue='TOY_ONLY',request=req,manifest=link.MANIFEST,
               formal={'sha256':sha(b'imaginary')},expected_runtime=rt,members=members)
        spec=sha(enc(s))
        rows=[dict(relative=k,expected=v,actual=v) for k,v in sorted(members.items())]
        start=enc(dict(schema='launcher-pre-entry-v1',issue='TOY_ONLY',step=link.STEP,
             seed=scope['seed'],mode='f3',request=req,worker=sha(wbuf),spec=spec,formal=s['formal']['sha256'],
             bundle=str(link.BUNDLE),manifest=link.MANIFEST,members=rows,runtime=rt,
             launcher_pid=21,probe_pid=33,time_ns=100))
        ctrl={'worker.sh':wbuf,'start.spec.json':enc(s),'attempt/START.json':start}
        pin=sha(b'fictional holder')
        t=link.ticket(['./link06_q4.py',sha(start),'21',pin],22,21)
        issued=dict(grant['issued'],parent=21,request_path=link.REQUEST,request=req,worker=sha(wbuf),start=sha(start))
        fg=dict(grant,issued=issued,issue='TOY_ONLY',spec=spec,keeper_pin=pin)
        if change:ctrl['worker.sh']+=b'.'
        return link.bind(t,fg,checked,ctrl.__getitem__,enc)
    issued=ticket()
    yes('C.bind',issued['issue_pin'],item)
    no('C.worker','observed pins',lambda:ticket(True))
    # Separate synthetic platform layer. No production files, real events, data or exec of application code.
    # Replace every inspected payload and corresponding reference with a toy in private memory.
    actions=[]
    def sample(fault=''):
        actions.clear()
        c,b=deepcopy(checked),deepcopy(bound)
        rt=c['environment']['runtime']
        mods,native=rt['modules'],c['native']
        memory={}
        entry=mods['scoring_entries']['path']
        for i,(name,row) in enumerate({**mods,**native,**b['companion'],'python':rt['python']}.items()):
            raw=('TOY_MARK = '+str(i)+'\n').encode() if name!='cl149_gate' else docs['gate_source']
            row['sha256']=sha(raw)
            memory[row['path']]=raw
        b['core']={k:dict(mods[k]) for k in b['core']}
        c['env_pin']=admin.pin(c['environment'])
        exe=rt['python']['path']
        main=ModuleType('__main__')
        main.__file__=entry
        main.run=lambda:None
        hooks=[]
        trace=[None]
        ident=[22,21,src.HOST,exe,'3.10.99']
        path=[str(PP(entry).parent)]*2+[str(PP(src.GATE).parent),src.ROOT]
        table={'__main__':main}
        api=NS(argv=[entry],path=path,modules=table,gettrace=lambda:trace[0],
               settrace=lambda f:trace.__setitem__(0,f),addaudithook=hooks.append,
               implementation=NS(name='cpython'),version_info=(3,10,99))
        alias=[exe]
        platform=NS(interpreter=api,identity=lambda:tuple(ident),source=memory.__getitem__,
                    real=lambda p:alias[0] if p==c['alias'] else p)
        result=[]
        def publish(data):
            actions.append('publish')
            result.append(json.loads(data))
            if fault=='alias_after':alias[0]='other'
            return data+b'!' if fault=='readback' else data
        def args():
            actions.append('arguments')
            return ('f3',issued['request_path'],issued['request'])
        if fault=='old':path[3]=src.OLD
        if fault=='alias':alias[0]='elsewhere'
        if fault=='patch':api.version_info=(3,10,98)
        if fault=='preexisting':table['cl131.ledger']=ModuleType('cl131.ledger')
        if fault=='cross':b['attempt']=sha(b'another')
        if fault=='before':memory[b['companion']['cl131.native_rows']['path']]+=b'!'
        adapter4=monitor.Runtime(adapter,sw,src,b)
        code=adapter4.arm(c,issued,admin=admin,write_once=publish,original_args=args,platform=platform)
        def toy():return None
        for k,v in {**mods,**native,**b['companion']}.items():
            if k=='wfledger.radii':continue
            p=v['path']
            if k!='scoring_entries':
                obj=ModuleType(k)
                obj.__file__=p
                obj.__spec__=NS(name=k,origin=p)
                if k in ('numpy','h5py'):obj.__version__=rt['versions'][k]
                if k in native:
                    obj.__loader__=Ext(k,p)
                    obj.__loader__.path=p
                    obj.__spec__.loader=obj.__loader__
                table[k]=obj
            if not p.endswith('.py'):continue
            if fault=='missing' and k=='cl131.model_adapter':continue
            raw=memory[p]+(b'Y=0\n' if fault=='foreign' and k=='cl131.ledger' else b'')
            obj_code=code if k=='scoring_entries' else compile(raw,p,'exec',dont_inherit=True)
            for f in hooks:f('exec',(obj_code,))
        gate=table['cl149_gate']
        f3=table['f3_inputs']
        access=table['access_io']
        common=table['cl131.common']
        main.gate=f3.gate=gate
        for k in sw.SLOTS:setattr(gate,k,toy)
        gate.CB=table['cl131.cache_build']
        gate.NR=table['cl131.native_rows']
        gate.CB.read_manifest=gate.NR.load_scene_bytes=gate.NR.unpickle_scene=toy
        f3.canonical_json=common.canonical_json=toy
        access.check_split=common.check_split=toy
        access.H5Truth=table['cl131.scoring'].H5Truth=toy
        if fault=='gate_alias':f3.gate=None
        if fault=='cb':gate.CB=None
        if fault=='nr':gate.NR=None
        if fault=='common':access.check_split=None
        if fault=='api':gate.run_gate=None
        if fault=='version':table['h5py'].__version__='other'
        if fault=='numpy':table['numpy'].__version__='other'
        if fault=='loader':table['h5py.h5'].__loader__=None
        if fault=='module':table['cl131.ledger']=ModuleType('cl131.ledger')
        if fault=='after':memory[b['companion']['cl131.native_rows']['path']]+=b'!'
        if fault=='pid':ident[0]+=1
        if fault=='native':memory[native['h5py.h5']['path']]+=b'!'
        frame=NS(f_code=code,f_globals=vars(main),f_lineno=150 if fault=='late' else 149)
        trace[0](frame,'line',None)
        rec=result[0]
        detail=rec['software_q4']
        return [list(actions),api.argv,trace[0],rec['located_only'],sorted(detail['witness']['observed']),
                sorted(detail['native']),detail['implementation'],rec['authorization'],len(result)]
    yes('D.full',sample(),[['publish','arguments'],[link.ENTRY,'f3',link.REQUEST,issued['request']],
        None,['wfledger.radii'],sorted(sw.NAMES),['h5py.h5',base.NP],'cpython',False,1])
    bads={'old':'approved search','alias':'python alias','patch':'python alias',
          'preexisting':'preloaded','cross':'independent attempt','before':'before bytes',
          'missing':'exec coverage','foreign':'exec version','gate_alias':'gate alias',
          'cb':'gate dependencies','nr':'gate dependencies','common':'cl131 alias',
          'api':'gate API','version':'actual versions','numpy':'actual versions',
          'loader':'native object','module':'object','after':'after bytes',
          'pid':'context','native':'startup bytes','late':'entry boundary missed',
          'readback':'combined readback','alias_after':'python alias'}
    for fault,why in bads.items():
        no('D.'+fault,why,lambda:sample(fault))
        eq('D.'+fault+' before CLI',actions,['publish'] if fault in ('readback','alias_after') else [])
    for k,(n,h) in files.items():eq('unchanged '+k,sha((T/n).read_bytes()),h)
    eq('plan after',sha((W/'PLAN_ENV_29Q4.md').read_bytes()),plan)
    log('SUMMARY positive/negative',counts,'raw bindings',len(files),'synthetic runtime only')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
