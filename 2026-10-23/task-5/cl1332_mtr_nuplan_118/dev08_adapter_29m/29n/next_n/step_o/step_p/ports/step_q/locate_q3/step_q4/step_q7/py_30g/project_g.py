from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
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
    import ast, types, copy
    from datetime import datetime
    ds={"C8476":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py","490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"],"C8477":["cl_mainline_coord_resume_20261226/takeover/P09_CG_HOST_INSTALL_29Q_r3.md","82dfbbe1b1069854883d3915cbc31174bf35b2446203c3470ceac0a17f62c7d8"],"C8450":["cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stdout.txt","077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38"],"C8451":["cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/meta.json","48ed97e81f6f5aacc22dd668ec5fcb5c44b0d8313de4144c6c8d2a0acd8a839e"],"C8452":["cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"C8928":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json","a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"],"C7930":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md","920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a"],"C6328":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md","ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920"],"C610":["cl829_mtr_formal_training_entry/exec/cl1330_mt/review5/code/deps241.py","9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60"],"C4416":["cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh","e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"],"C4810":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/receive_id7.py","55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1"],"C4811":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/build_contact7.py","185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3"],"C9813":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py","ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"],"C4809":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/P06_ID_29Q7.sh","3eca62f4b0db5d32159cad97ba5c29ee0c331b8f51faa9914f2e4038ee3640d9"],"C8442":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/host06.sh","5074e5db5c37f6b5f37d7bc3a13bdef34fae69796692fc15212774717fb97a14"],"C8443":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/REQUEST_30F.txt","fcd86b66c8bb67fbd16e824602364059cd1ef7843295a2463cd94abbffc1d903"],"C8470":["cl131_post_seed2_tools/phase_b/ssh_log/12885_10.4.42.241/stdout.txt","42ab40ad5a00d88eac49f682297251324b98e747d2dfb8b60c4160af82879e66"],"C8471":["cl131_post_seed2_tools/phase_b/ssh_log/12885_10.4.42.241/meta.json","3befcfcbf0002ff361a7458787e57a6e0c1bfa9b038c6d70582b0fbf9bee3bc0"],"C8472":["cl131_post_seed2_tools/phase_b/ssh_log/12885_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"C8223":["cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/stdout.txt","f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e"],"C8224":["cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/meta.json","0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0"]}
    def read(k):
        p,h=ds['C'+str(k)]
        return pin(T/p,h)
    def wire(x):
        return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode('ascii')
    def local(k):
        name=ds['C'+str(k)][0]
        obj=types.ModuleType(Path(name).stem)
        obj.__file__=str(T/name)
        exec(compile(read(k),name,'exec'),vars(obj))
        return obj
    def field(lines,n,token):
        key,raw=lines[n-1].split('=',1)
        eq('fixed literal line '+str(n),key.strip(),token)
        return ast.literal_eval(raw.strip())
    def check(k,x,y):
        log(k,'observed=',x,'expected=',y)
        if type(x)!=type(y) or x!=y: raise ValueError(k)
    def relation(row):
        for name,a,b in [
           ('alias',row['alias'],row['prefix']+'/bin/python'),
           ('target',row['file']['path'],row['prefix']+'/bin/python3.10'),
           ('real',row['file']['real'],row['file']['path']),
           ('binary',row['file']['sha256'],row['binary']),
           ('installed',row['installed'],row['binary']),
           ('version_digest',row['full'],row['version_digest']),
           ('boot',row['loader'],row['document']),
           ('base',row['base'],row['index']),
           ('patch',row['observed_patch'],row['prior_patch']),
           ('order',row['first']<row['middle']<row['last'],True)]:
            check(name,a,b)
    good=dict(prefix='/test',alias='/test/bin/python',file=dict(path='/test/bin/python3.10',
              real='/test/bin/python3.10',sha256='a'*64),binary='a'*64,installed='a'*64,full='b'*64,
              version_digest='b'*64,loader='c'*64,document='c'*64,base='d'*64,index='d'*64,
              prior_patch='3.10.18',observed_patch='3.10.18',first=1,middle=2,last=3)
    relation(good)
    eq('positive fixture','accepted','accepted')
    for name,path,other in [('alias','alias','/test/bin/python3'),('target','file.path','/etc/x'),
        ('real','file.real','/etc/x'),('binary','file.sha256','e'*64),('installed','installed','e'*64),
        ('version_digest','full','e'*64),('boot','loader','e'*64),('base','base','e'*64),
        ('patch','observed_patch','3.10.19'),('order','middle',3)]:
        r=copy.deepcopy(good)
        at=r['file'] if '.' in path else r
        at[path.split('.')[-1]]=other
        result='accepted'
        try: relation(r)
        except ValueError as e: result=str(e)
        eq('expected fixture rejection '+path,result,name)
    log('SUMMARY fixtures 1 valid and 10 single-field invalid. End synthetic tests.')
    # Parse literal declarations only. No host script is executable here.
    original=read(8476)
    assignments={a.targets[0].id:a.value for a in ast.parse(original).body
                 if isinstance(a,ast.Assign) and isinstance(a.targets[0],ast.Name)}
    site,owner,binary,version=[ast.literal_eval(assignments[k]) for k in ['SITE','OWNER','PYTHON','VERSION']]
    call=assignments['EXE']
    eq('literal path constructor',call.func.id,'Path')
    alias=ast.literal_eval(call.args[0])
    prior=read(8928)
    template=json.loads(prior)
    file=template['runtime']['python']
    eq('alias template',alias,template['alias'])
    old=read(4416).decode('utf-8-sig').splitlines()
    eq('alias old',field(old,18,'PY'),alias)
    eq('digest old',field(old,19,'EXE'),binary)
    deps=read(610).decode('utf-8-sig').splitlines()
    eq('physical prior',deps[12].strip(),"REAL=ENV/'bin/python3.10'")
    eq('physical digest prior',field(deps,15,'BINARY'),binary)
    history=read(6328).decode('utf-8-sig').splitlines()
    link=read(7930).decode('utf-8-sig').splitlines()
    patch=re.search(r'见 Python (3\.10\.\d+) 头',history[10]).group(1)
    eq('previous name, same historical header only',re.search(r'旧头文件 (3\.10\.\d+) ',link[15]).group(1),patch)
    install=read(8477).decode('utf-8-sig').splitlines()
    eq('installation order binds the original',install[56].split(' | ')[-1],sha(original))
    meta=json.loads(read(8451))
    first=read(8450)
    receipt=json.loads(first)
    eq('installation request',meta['request_sha256'],install[55].split(' | ')[-1])
    eq('installation stream',sha(first),meta['stdout_sha256'])
    eq('installation stderr',read(8452),b'')
    eq('installation identity',[meta['n'],meta['rc'],receipt['status'],receipt['host'],receipt['uid']],
       [12863,0,'SOFTWARE_ONLY',site,owner])
    eq('installed binary',receipt['python'],binary)
    eq('full version hash, not the patch string',receipt['version'],version)
    prefix=alias.removesuffix('/bin/python')
    eq('fixed real path',file,dict(path=prefix+'/bin/python3.10',real=prefix+'/bin/python3.10',sha256=binary))
    value=dict(version=patch,file=file,alias=alias)
    raw=wire(dict(host=site,origin='INDEPENDENT_RELEASE',role='python',document=sha(original),value=value))
    path=Z/'PYTHON_30G.json'
    put(path,raw)
    log('FROZEN projection',sha(raw),raw.decode('ascii').strip())
    log('SCOPE #12875 and #12885 cannot supply any projection value. No authenticated pin or authorization issued.')
    # PC interface compatibility only. The external reviewer must supply the real pin.
    origin=local(9813)
    contact=local(4811)
    reader=local(4810)
    source='APPROVED_SAME_BUILD_LOCK'
    test_pin=sha(path.read_bytes())
    v=contact.independent(origin,'python',original,raw,test_pin,prior,source=source)
    eq('offline interface value',v['value'],value)
    eq('offline interface source',[v['source'],v['authorization']],[source,False])
    eq('original transfer fields',[sha(v['documents']['python']),sha(v['proof']['python']),v['proof']['python_pin']],
       [sha(original),test_pin,test_pin])
    bad='0'*64 if test_pin!='0'*64 else '1'*64
    outcome='accepted'
    try: contact.independent(origin,'python',original,raw,bad,prior,source=source)
    except ValueError as e: outcome=str(e)
    eq('wrong local test pin',outcome,'python projection')
    m=json.loads(read(8224))
    measured=read(8223)
    eq('middle identity',[m['n'],m['host'],m['rc']],[12875,meta['host'],0])
    eq('middle request',[sha(read(4809)),m['request_sha256']],[reader.REQUEST,reader.REQUEST])
    eq('middle stream',sha(measured),m['stdout_sha256'])
    x=json.loads(measured)
    eq('middle site',x['host'],site)
    eq('middle executable',x['python'],file['real'])
    eq('middle bytes',x['exe_sha256'],binary)
    later=read(8442)
    lines=later.decode('utf-8-sig').splitlines()
    boot=field(lines,19,'BOOT')
    index=field(lines,20,'INDEX')
    eq('later alias',field(lines,22,'EXE'),alias)
    eq('later requires boot digest','sha(data)==BOOT' in lines[64],True)
    eq('later checks the executable and sys.version',
       'sha(h.EXE.read_bytes())==h.PYTHON and sha(sys.version.encode())==h.VERSION' in lines[89],True)
    eq('later calls checked boot',lines[87].strip(),'h = load_boot(base)')
    end=json.loads(read(8471))
    final=read(8470)
    result=json.loads(final)
    eq('later identity',[end['n'],end['host'],end['rc']],[12885,meta['host'],0])
    eq('later request',end['request_sha256'],sha(later))
    eq('later instruction',read(8443).decode('utf-8-sig').splitlines()[5].split()[-1],sha(later))
    eq('later stream',sha(final),end['stdout_sha256'])
    eq('later stderr',read(8472),b'')
    eq('later status',result['status'],'P09_HOST06_SOFTWARE_ONLY')
    for k in ('host','uid','root','code'):eq('later '+k,result[k],receipt[k])
    eq('same manifest',index,receipt['manifest'])
    dt=datetime.fromisoformat
    for key,lines0 in [('header',history),('handoff',link)]:
        t=dt(lines0[3].split('台北 ')[1][:16]+'+08:00')
        eq('older '+key+' '+t.isoformat(),t<dt(m['start']),True)
    relation(dict(prefix=prefix,alias=alias,file=file,binary=binary,installed=receipt['python'],
        full=receipt['version'],version_digest=version,loader=boot,document=sha(original),
        base=result['base'],index=index,prior_patch=patch,observed_patch=x['reported'],
        first=dt(meta['end']),middle=dt(m['start']),last=dt(end['start'])))
    eq('middle exit precedes later check',dt(m['end'])<dt(end['start']),True)
    side=contact.compare(origin,reader,prior,v,measured)
    eq('offline comparison',side,dict(role='python',observation=sha(measured),review=test_pin,
       match=True,loaded=False,authorization=False))
    eq('frozen projection unchanged',sha(path.read_bytes()),test_pin)
    def ref(k):
        name,h=ds['C'+str(k)]
        return dict(t5=name,sha256=h)
    note=dict(role='python',source=source,scope='existing host and prefix only',value=value,
       original=ref(8476),prior=ref(8928),projection=dict(t5=path.relative_to(T).as_posix(),sha256_for_review=test_pin),
       review_required='caller authenticates issuer, scope and externally supplied proof.python_pin',
       sys_version_sha256=version,prior_patch_name=[ref(6328),ref(7930)],
       original_check=ref(8450),observation_only=ref(8223),later_check=[ref(8442),ref(8470)],
       interface=[ref(k) for k in (9813,4811,4810)],offline_match=True,loaded=False,
       conda_transform_verified=False,authorization=False)
    put(Z/'CONTACT_30G.json',wire(note))
    for k in [9813,4811,4810]:eq('PC original after '+str(k),sha(read(k)),ds['C'+str(k)][1])
    log('SUMMARY local positive compare, wrong-pin rejection, own projection',test_pin,'source',source,'patch',patch,'authorization False')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
