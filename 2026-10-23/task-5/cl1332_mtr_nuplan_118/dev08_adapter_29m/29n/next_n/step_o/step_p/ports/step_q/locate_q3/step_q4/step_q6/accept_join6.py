from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[10]
O=W.parents[5]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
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
    # Import ordinary adapter code in memory. No call to main, enter, system hook or application.
    import ast
    from copy import deepcopy
    from types import SimpleNamespace as NS, ModuleType
    from importlib.machinery import ExtensionFileLoader as Ext
    from pathlib import PurePosixPath as PP
    plan,receipt=sys.argv[2:4]
    pair(W/'PLAN_JOIN6.md',plan,receipt)
    files={
     "C6618": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/runtime_q6.py",
      "a967a8080eb63541542a175e374ff1371e71d37c47f32b814e0d5a38140f01ee"
     ],
     "C6619": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/link06_q6.py",
      "3c76498a1fdc3c4d1d5b02e0c36b7605a7f9820d44a838cedbd0e11016147f97"
     ],
     "C6622": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/WORKER_LINK_Q6.in.json",
      "e7c177f56ed108abb2d58688203eb488c76169fd1a7195ba828f7e3f7d00491b"
     ],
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
     "C9819": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/WORKER_LINK_Q4.in.json",
      "7a3d5b3aae41a1f5d7ad573959aedc22f4f35efe74adf4dad4f10b68e07df353"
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
     "C7696": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json",
      "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
     ],
     "C7697": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt",
      "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
     ],
     "C7695": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/INSTALL_CL131_29Q4.sh",
      "e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1"
     ],
     "C7720": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/CL131_A_8.zip",
      "84e84f090e53b91a885dff522db28a31123905d7545a926fdd3af7cb0945f3e7"
     ],
     "C8928": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json",
      "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
     ],
     "C7818": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/software_5.py",
      "b135741a0619cf0420f81050aa7308a40f4f7c4942621723c605c54c24b3d203"
     ],
     "C6604": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/ENTRY_CONTACT_5.json",
      "223b7ed0ed8fbdeb3d75be138ea6573ff5ac6e076a1fe930cf810ac5e1d34137"
     ],
     "C7814": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/HANDOFF_RB_12867.md",
      "6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39"
     ],
     "C7815": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/CLAIMS_HANDOFF_RB_12867.txt",
      "c55f224bcde6a590df1bd7aaf56baf62781e03ce1bb91ab3c52de85d531452de"
     ],
     "C8117": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12867_10.4.42.241/stdout.txt",
      "5c9bfd09404a6da340b1f3215acdd96b5c85060592c9e819dea5d4e65d206940"
     ],
     "C8114": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/receive_install.txt",
      "ebe3e821341738bf416f032c73812a9cd45e39569acd4df58cc8983165e3b348"
     ],
     "C6611": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/accept_posix6.py",
      "e749df8b8406baac6faa41cb831c1be9e6f28908610c072304518ef986812fce"
     ],
     "C6615": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/accept_posix6.txt",
      "cc11233d5f68d2d67dbee52ded79298ac49550ac9d55b63062ee2fbb82455d78"
     ],
     "C6600": [
      "cl_mainline_coord_resume_20261226/takeover/P06_LINK_29Q6.md",
      "d9cbe60ee4892f7b6f3cee0ba2287b7ea1881c38f13a3c2260ed71642daee520"
     ],
     "C6601": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_LINK_29Q6.txt",
      "00d1723c367b541329592fd06a35aa4b57c1643b230dc22efe121840936d24d9"
     ]
    }
    data={k:pin(T/n,h) for k,(n,h) in files.items()}
    def module(k):
        m=ModuleType('toy_'+k)
        m.__file__=str(T/files[k][0])
        if k=='C6619':
            # Static site paths only. Never open them, or replace pathlib process-wide.
            import builtins
            def imported(name, globals=None, locals=None, fromlist=(), level=0):
                if name=='pathlib' and fromlist==('Path',) and not level:
                    return NS(Path=PP)
                return builtins.__import__(name,globals,locals,fromlist,level)
            m.__dict__['__builtins__']=dict(vars(builtins),__import__=imported)
        exec(compile(data[k],m.__file__,'exec',dont_inherit=True),vars(m))
        return m
    base,src,monitor,link,adapter,sw=map(module,('C9812','C9813','C6618','C6619','C8517','C7818'))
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
    def check_basis(s):
        expected={field:sha(data[k]) for field,k in [('release','C7696'),('three','C7697'),
              ('archive','C7720'),('request','C7695'),('stdout','C8117'),('reviewer','C7814'),
              ('receipt','C7815'),('contact','C6604')]}
        expected.update(kind='STATIC8_ONLY',number=12867,host='newslab-server-241',authorization=False)
        if s!=expected:raise ValueError('static references')
        return s['kind'],s['number'],s['authorization']
    yes('A.static',check_basis(monitor.STATIC8),('STATIC8_ONLY',12867,False))
    no('A.static_only','static references',lambda:check_basis(dict(monitor.STATIC8,authorization=True)))
    def check_locks(locks):
        want={Path(files[k][0]).name:sha(data[k]) for k in
              ('C9812','C8517','C3201','C9813','C7818','C6618')}
        contact=json.loads(data['C6604'])
        if list(locks.items())!=list(want.items()) or locks['software_5.py']!=contact['companion_code_sha256']:
            raise ValueError('support identities')
        return (len(locks),contact['proposed_fixed']==base.FIXED,contact['authorization'])
    yes('A.locks',check_locks(link.LOCKS),(6,True,False))
    no('A.wrong_code','support identities',lambda:check_locks(dict(link.LOCKS,**{'software_5.py':sha(b'toy')})))
    def text_defs(k):
        text=data[k].decode()
        return {n.name:ast.get_source_segment(text,n) for n in ast.parse(text).body if isinstance(n,ast.FunctionDef)}
    current,old=text_defs('C6619'),text_defs('C9815')
    yes('A.boundaries',[(k,current[k]==old[k]) for k in ('bind','enter')],[('bind',True),('enter',True)])
    def check_worker(doc):
        expect=json.loads(data['C9819'])
        lines=expect['worker_template'].splitlines(True)
        lines[11]=lines[11].replace('link06_q4.py','link06_q6.py').replace(sha(data['C9815']),sha(data['C6619']))
        expect['worker_template']=''.join(lines)
        if doc!=expect:raise ValueError('worker delta')
        return doc['status'],doc['step'],doc['worker_sha256'],doc['keeper_pin']
    worker=json.loads(data['C6622'])
    yes('A.worker',check_worker(worker),('PC_UNISSUED','01_s06_f3',None,None))
    no('A.old','worker delta',lambda:check_worker(dict(worker,worker_template=json.loads(data['C9819'])['worker_template'])))
    # Only synthetic build, publication, site and control records from here.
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
    auth('python',projection('python',py))
    auth('h5py',projection('h5py',h5))
    def site(step,seed,attempt):
        return dict(release=proof['publication_pin'],host=src.HOST,seed=seed,scope=src.ROLE,
            attempt=attempt,files={**d['core'],**d['companion'],'cl149_gate':gate_row},
            imports_reviewed_before_entry=True,other_dependencies_covered_by_original_runner=True)
    def common(step,token,p,documents=docs,three_bytes=three):
        return monitor.shared(src,sw,r,three_bytes,prior,documents,p,step=step,attempt=token)
    def routed(step,seed):
        token=sha(step.encode())
        auth('site',site(step,seed,token))
        row=common(step,token,proof)
        return (row['step'],row['seed'],row['attempt'],len(row['files']),row['versions'],
                row['alias'],row['python'],row['native'],row['site'],row['authorization'])
    for step,seed in [('01_s06_f3',20261006),('02_s06_score',20261006),
                      ('03_s07_f3',20261007),('04_s07_score',20261007)]:
        token=sha(step.encode())
        observed=routed(step,seed)
        want=(step,seed,token,9,dict(python='3.10.99',numpy='2.2.6',h5py='0.0.9'),
              py['alias'],py['file'],{base.NP:template['native'][base.NP],**h5['native']},
              sha(enc(site(step,seed,token))),False)
        yes('B.'+step,observed,want)
        no('B.other_attempt.'+step,'site',lambda:common(step,sha(b'different'),proof))
    no('B.dev08','step',lambda:common('05_s08_f3',token,proof))
    no('B.wrong_seed','site',lambda:common('01_s06_f3',token,proof))
    no('B.three','layout',lambda:common(step,token,proof,three_bytes=three+b'!'))
    no('B.numpy','numpy source',lambda:common(step,token,proof,dict(docs,numpy=b'?')))
    no('B.h5','h5py source',lambda:common(step,token,proof,dict(docs,h5py=b'?')))
    no('B.interpreter','python source',lambda:common(step,token,proof,dict(docs,python=b'?')))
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
    # Feed new connect() the unchanged public interfaces, in memory only.
    t=link.ticket(['./link06_q6.py',sha(b'start'),'21',sha(b'holder')],22,21)
    support=(base,adapter,NS(encode=enc),src,sw,monitor)
    def checkout(first,parts,retain):
        table={'RELEASE_4.json':r,'CURRENT_O_NUMPY.in.json':prior}
        keeper=NS(checkout=lambda tx:first,software=lambda tx,at:parts,keep_companion=retain)
        return link.connect(t,support,keeper,raw=table.__getitem__)
    actions=[]
    received=[]
    current_fault=['']
    def retain(tx,at,rec,audit):
        actions.append('companion')
        eq('keeper identity',(tx,at),(t,item))
        received.append((rec,audit))
        return (rec+b'!' if current_fault[0]=='companion' else rec,
                audit+b'!' if current_fault[0]=='audit' else audit)
    same,checked,admin,linked=checkout(grant,proof,retain)
    approved=linked.approved
    yes('C.join',[same is grant,approved['bound']['gate_source'] is docs['gate_source'],
        approved['reference']==grant['issued']['reference'],approved['env_pin']==checked['env_pin'],
        approved['attempt']==item,approved['authorization'],len(approved['bound']['companion']),
        len(checked['environment']['runtime']['modules']),actions],[True,True,True,True,True,False,5,21,[]])
    no('C.holder','companion keeper',lambda:checkout(grant,proof,None))
    no('C.gate','gate release',lambda:checkout(dict(grant,documents=dict(docs,gate_source=b'foreign')),proof,retain))
    no('C.release','publication',lambda:checkout(grant,dict(proof,publication_pin=sha(b'foreign')),retain))
    no('C.site','site pin',lambda:checkout(grant,dict(proof,site_pin=sha(b'foreign')),retain))
    wrong=deepcopy(grant)
    wrong['issued']['scope']['step']='03_s07_f3'
    no('C.only06','first only',lambda:checkout(wrong,proof,retain))
    # Existing launcher boundaries have been compared above. Only construct synthetic issued fields.
    issued=dict(grant['issued'],parent=21,request_path=link.REQUEST,request=sha(b'toy request'),
                worker=sha(b'toy worker'),start=t['start'])
    # Only synthetic payloads are compiled to model events. No production module runs.
    def sample(fault=''):
        actions.clear()
        received.clear()
        current_fault[0]=fault
        c=deepcopy(checked)
        p6=deepcopy(approved)
        b=p6['bound']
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
        p6['env_pin']=c['env_pin']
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
        originals=[]
        def publish(data):
            actions.append('original')
            originals.append(data)
            if fault=='alias_after':alias[0]='elsewhere'
            return data+b'!' if fault=='original' else data
        def args():
            actions.append('arguments')
            return ('f3',issued['request_path'],issued['request'])
        if fault=='legacy':path[3]=src.OLD
        if fault=='dual':path.append(src.ROOT+'/')
        if fault=='preload':table['cl131.ledger']=ModuleType('cl131.ledger')
        if fault=='before':memory[b['companion']['cl131.native_rows']['path']]+=b'!'
        runtime=monitor.Runtime(adapter,sw,src,p6,linked.keep_companion)
        code=runtime.arm(c,issued,admin=admin,write_once=publish,original_args=args,platform=platform)
        if fault=='digest':b['gate_source']=b'Z'+b['gate_source'][1:]
        if fault=='mutable':b['gate_source']=bytearray(b['gate_source'])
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
        if fault=='after':memory[b['companion']['cl131.native_rows']['path']]+=b'!'
        if fault=='drive_np':table[base.NP].__loader__.path='D:'+chr(92)+table[base.NP].__file__.lstrip('/')
        if fault=='drive_h5':table['h5py.h5'].__loader__.path='D:'+chr(92)+table['h5py.h5'].__file__.lstrip('/')
        frame=NS(f_code=code,f_globals=vars(main),f_lineno=149)
        trace[0](frame,'line',None)
        rec,combined=received[0]
        original=originals[0]
        version=json.loads(rec)
        inner=json.loads(original)
        full=json.loads(combined)
        context=full.pop('software_q4')
        label=full.pop('software_q6')
        return [list(actions),len(received),len(originals),trace[0],api.argv,
                version['entry']==context['original_record_sha256']==sha(original),
                label==dict(companion_sha256=sha(rec),static=monitor.STATIC8),
                enc(full)==original,version['result']==context['witness'],
                version['package']==src.RELEASE,version['three']==src.THREE,
                version['reference']==issued['reference'],version['result']['attempt']==item,
                sorted(context['witness']['observed']),sorted(context['native']),inner['located_only'],
                inner['authorization'],version['authorization'],version['result']['first_installation']]
    yes('D.pair',sample(),[['companion','original','arguments'],1,1,None,
        [link.ENTRY,'f3',link.REQUEST,issued['request']],True,True,True,True,True,True,True,True,
        sorted(sw.NAMES),['h5py.h5',base.NP],['wfledger.radii'],False,False,'UNVERIFIED'])
    negatives={'drive_np':'native object','drive_h5':'native object','digest':'gate source digest',
        'mutable':'gate source type','legacy':'approved search','dual':'isolated path',
        'preload':'preloaded','missing':'exec coverage','foreign':'exec version',
        'before':'before bytes','after':'after bytes','gate_alias':'gate alias','cb':'gate dependencies',
        'companion':'companion readback','audit':'combined readback','original':'entry readback',
        'alias_after':'python alias'}
    for key,reason in negatives.items():
        no('D.'+key,reason,lambda:sample(key))
        allowed=(['companion','original'] if key in ('original','alias_after') else
                 ['companion'] if key in ('companion','audit') else [])
        eq(key+' retained before stop, never arguments',actions,allowed)
    for k,(n,h) in files.items():eq('post '+k,sha((T/n).read_bytes()),h)
    eq('plan after',sha((W/'PLAN_JOIN6.md').read_bytes()),plan)
    eq('receipt after',sha((W/'CLAIMS_PLAN_JOIN6.txt').read_bytes()),receipt)
    log('SUMMARY new interfaces POS NEG',counts,'bindings',len(files),'local synthetic only')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
