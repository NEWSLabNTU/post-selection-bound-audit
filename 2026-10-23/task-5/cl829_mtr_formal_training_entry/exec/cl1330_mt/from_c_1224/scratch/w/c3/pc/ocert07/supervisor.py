"""Order certificate only, one new number after 08B. The formal order arm of the old number is reused unchanged.
One reserved directory. No deletion or restart."""
import os,sys,json,stat,hashlib,time,socket,subprocess,re,resource
from pathlib import Path
D=Path(__file__).resolve().parent
HOME=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c3/h')
G=1<<30
A=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c3/vt/thsxw_mtr_womd07_139_20261210')
RUN={'06':HOME/'mtr_formal_241/throughput06_20261206','07':A,'08':Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c3/vt/thsxw_mtr_womd08_139_20261212')}
GPU={'06':('GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f','610.57.04'),
     '07':('GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6','580.105.08')}
GPU['08']=GPU['07']
PREV={'06':('cl1286_mtr06_gpu0.CL1330','CAUSE','233e5b9e8a2b7833fa4b20bbe09bbb382655519aa7bb696d419faeaa9cb49a11'),
      '07':('MT139-CL1311-07-a01.CL1330_07B','SUPPLEMENT','ac4d39e9bb69715f9f9c3af6b729a465f9dbad952e76f17270d01ea109d97978')}
OWNER='cbb2d4af1b3b9fc1ffedebf3adc8f334366c72a0b473f23607e683e6d9bfd06b'
REQUEST='e3216f88cb7dfcb873d9c3f1eceb885f61eb1e10dc7e80fb789e5b7882ea2d1e'
def need(ok):
    if not ok:raise ValueError('hold')
def dest(s):return HOME/('MT_CL1330_ORDER_CERT_'+s)
SEED='07'
OTHER='08'
FORMAL=HOME/'MT_CL1330_ORDER_HIGH_S07_07'/'formal'
GRANT={'attempt','seed','verdict','package','from_ns','until_ns','k6_active','other_ram_bytes','other_gpu_mib',
       'ruling','supplement','authority','old_hold','peer_package','peer_grant'}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def enc(x):return (json.dumps(x,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def read(p,pin=None):
    need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_uid==os.getuid())
    raw=p.read_bytes()
    if pin is not None:need(sha(raw)==pin)
    return raw
def publish(p,x):
    b=enc(x)
    q=p.with_name('.pending_'+p.name)
    with q.open('xb') as f:
        need(f.write(b)==len(b));f.flush();os.fchmod(f.fileno(),0o400);os.fsync(f.fileno())
    os.link(q,p)
    fd=os.open(p.parent,os.O_RDONLY|os.O_DIRECTORY)
    try:os.fsync(fd)
    finally:os.close(fd)
    return sha(b)
def authenticate(s,pin):
    need(s=='07' and os.getuid()==os.geteuid()==1000090 and sys.dont_write_bytecode)
    need(socket.gethostname()==('newslab-server-241' if s=='06' else 'newslab-server139'))
    need(D==HOME/(dest('07').name+'_code') and stat.S_IMODE(D.stat().st_mode)==0o700)
    g=json.loads(read(D/'grant.json',pin))
    need(g['seed']=='07' and g['verdict']=='PASS' and g['k6_active'] is False)
    need(set(g)==GRANT and g['attempt']=='ORDERCERT139_07')
    need(all(type(g[k]) is str and re.fullmatch('[0-9a-f]{64}',g[k]) for k in ('ruling', 'supplement', 'authority', 'old_hold', 'peer_package', 'peer_grant')))
    read(D/'RULING',g['ruling'])
    need(g['from_ns']==1797784341835774059 and g['until_ns']==1798473540000000000)
    for key in ('from_ns','until_ns','other_ram_bytes','other_gpu_mib'):
        need(type(g[key]) is int and g[key]>=0)
    for line in read(D/'FILES',g['package']).decode().splitlines():
        digest,name=line.split('  ')
        need(Path(name).name==name)
        read(D/name,digest)
    read(D/'OWNER_ORDER_HIGH.md',OWNER);read(D/'ORDER_HIGH.md',REQUEST)
    return g
def previous(g):
    # This failed parent is immutable. Never accept its previous WAIT as eligibility.
    base=HOME/'MT_CL1330_ORDER_HIGH_07'
    code=HOME/'MT_CL1330_ORDER_HIGH_07_code'
    arm=base/'formal'
    for p,h in (
        (code/'FILES','19c12f233a76668730771c11190a4efa53bacc1a89d461e7c6c48fe35ef16ec2'),
        (code/'grant.json','bea6019304ad9f6282e6814cf5b9239bdb5e0e0c90bf6ffc684b35a2c24590c1'),
        (arm/'START','2bbb9f2fda55c19945a08b7d5a6dcee5a8faaa6bf5909ed26758678433fef66b'),
        (arm/'produce.exit','14e025840805b9b5d1676bd3bf34135c32db5b8d3d40d806a00ca39788250181'),
        (base/'HOLD','7ddf40752f542140a982e1e15b39d0dd80aa3b83754df90a8d3ff7b57ea3c9d6')):
        read(p,h)
    need(read(code/'EXIT')==read(base/'EXIT')==b'1\n')
    for p in (base/'CLOSED',base/'DEFERRED',base/'certificate',arm/'PRODUCED',
              arm/'HOST_CHECK_RECEIPT.json',arm/'verify.exit',arm/'CLOSED',
              HOME/'MT_CL1330_ORDER_HIGH_08',HOME/'MT_CL1330_ORDER_HIGH_08_code'):
        need(not os.path.lexists(p))
    for name in ('R3_07','R3_07_code','R3_08','R3_08_code'):
        need(not os.path.lexists(HOME/('MT_CL1330_ORDER_HIGH_'+name)))
    import retired,concurrent139
    # The other old program must have ended too. Then 08 C, as accepted by 08B, before anything is reserved.
    retired.ended(OTHER);formal=retired.unused(SEED,g['old_hold'])
    concurrent139.main08('certificate',g)
    return formal
def guard(s,g):
    need(g['from_ns']<=time.time_ns()<g['until_ns'])
    for old in ('MT_CL1330_ORDER_HIGH_07','MT_CL1330_ORDER_HIGH_07_code','MT_CL1330_ORDER_HIGH_S08_08','MT_CL1330_ORDER_HIGH_S08_08_code',
                'MT_CL1330_ORDER_HIGH_S07_07','MT_CL1330_ORDER_HIGH_S07_07_code'):
        need(not os.path.lexists(HOME/old/'COMMON_STOP'))
    folders=[D,dest(s)]
    if s=='06':
        folders.extend(HOME/p for p in ['cl1284_mtr06_gpu0','cl1286_mtr06_gpu0',PREV[s][0],'MT_CL1330_06','mtr_formal_241/mt_cl1308_a02'])
    else:
        folders.append(HOME/PREV['07'][0])
        import accepted08
        accepted08.marks()   # 08 C: its one known stop mark by digest, no other mark, no common stop
    for old in ('MT139-CL1311-07-a01','MT139-CL1311-07-a01.CL1330','MT139-CL1311-07-a01.CL1324','MT139-CL1311-07-a01.CL1330_08'):
        need(not os.path.lexists(HOME/old/'COMMON_STOP'))
    for p in folders:
        need(not os.path.lexists(p/'COMMON_STOP') and not os.path.lexists(p/'HOLD'))
def main08(role,g):
    import concurrent139
    return concurrent139.main08(role,g)
def physical(s):
    code=RUN['06']/'code' if s=='06' else A/'shared/code'
    w=code/'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work'
    for p,h in [(code/'derived/womd_throughput_gpu0.py','e85c911b92ca29f611fbae99a7b8d2b6865a017220ff75892863e72a68bc9e00'),
                (w/'entry.py','ea860af24fe3bb9b9c85e60f7150eedd0f465df231a1d8e72a5468cfcd4fd3af'),
                (w/'editor.py','829b8266d209b23f8b5fb316e0c52b68a4bf2574fcd5ace1a0fd4ec2aa7c7a7a'),
                (w/'mtr_adapter.py','5cb2d80133a998281b4b42eca85e40c7ab7e247787e8168a64af09001405a74e')]:
        read(p,h)
    if s=='06':
        read(HOME/PREV[s][0]/'START',PREV[s][-1])
        need(read(HOME/'MT_CL1330_06/EXIT')==b'0\n')
        need(read(HOME/'MT_CL1330_06/receipt').splitlines()[-1]==b'SEALED 06 c2619323bacfac3f697c637ffc86673c16ad6bc3177e6cc6605f3a3447568908')
        for path,h in [('cl1284_mtr06_gpu0','0e916b6be685ef2753d3de280a8629c3f1d5a42f22e52c807fb8fe20ea3a5f8d'),
                       ('cl1286_mtr06_gpu0','3fd10a2726a2214d04a66b22b9f53b950f306ca6a967cba73bfe3cb4261b22af')]:
            need(read(HOME/path/'EXIT.txt',h).split()[:2]==[b'EXIT',b'0'])
    else:
        if s=='08':read(RUN[s]/'s08_parts.py','e09ecbf686aad45ea07ea1fa3bd75243674cdec7241e72b37599646f4548002a')
        read(RUN[s]/('production_s'+s+'.py'),{'07':'a391d321a94690893e54741e299471973499e10a2979971ef9bf7f47173cdffd',
            '08':'5da8c70886b5a3b7871f295a5be33937776db5b293f509f6e7d33cfb35977d40'}[s])
def admission(s,g,role,already):
    import cpu30,budget30
    guard(s,g)
    cpu=cpu30.current_cpu()
    avail=budget30.available30()
    import concurrent139 as cc
    credit=0
    import peer08
    mode=peer08.status(g)
    if mode in ('released','judged'):
        reservation,extra,state,permitted=cc.prepare(s,role,g,already)
    else:
        reservation,extra,state,permitted=24*G,24576,mode,False
    net=avail+credit-reservation-g['other_ram_bytes']
    line=subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-gpu=uuid,driver_version,memory.free',
        '--format=csv,noheader,nounits'],text=True,timeout=10)
    uid,driver,free=map(str.strip,line.split(','))
    need((uid,driver)==GPU[s])
    st=os.statvfs(HOME)
    ready=(permitted and net>=16*G and int(free)>=12288+extra+g['other_gpu_mib'] and st.f_bavail*st.f_frsize>=(16 if state=='active' else 8)*G and
           st.f_favail>=(24000 if state=='active' else 12000) and resource.getrlimit(resource.RLIMIT_NOFILE)[0]>=128 and cpu['ready'] and cpu['interval_sums']['wa']<300)
    guard(s,g)
    proof=dict(ready=ready,c_phase=state,cpu=cpu,available=avail,reserved=reservation,credit=credit,net=net,
                gpu=uid,driver=driver,free=int(free),growth=extra,bytes=st.f_bavail*st.f_frsize,inodes=st.f_favail,
                time_ns=time.time_ns())
    proof['ready']=cc.ready(s,role,g,proof,already)
    if proof['ready']:
        proof['ready']=peer08.status(g)==mode
        proof['s08']=mode
    return proof
def launch(s,role,stage,phase,pin):
    py=HOME/'cl870_mtr_5090_short/venv/bin/python' if s=='06' else A/'runtime/bin/python'
    env=dict(HOME=str(HOME),PATH='/usr/bin:/bin',LC_ALL='C.UTF-8',
        CUDA_VISIBLE_DEVICES=GPU[s][0] if phase=='produce' else '',CUDA_DEVICE_ORDER='PCI_BUS_ID',
        CUBLAS_WORKSPACE_CONFIG=':4096:8',PYTHONHASHSEED='202610'+s,PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True')
    for k in ('CUDA_CACHE_PATH','TORCH_HOME','TMPDIR','MPLCONFIGDIR','XDG_CACHE_HOME'):
        p=stage/(phase+'_'+k);p.mkdir();env[k]=str(p)
    env['PYTHONNOUSERSITE']='1'
    if s!='06':env['PYTHONPATH']=f'{A}/shared/code/derived:{A}/shared/repos/MetaDrive:{A}/shared/repos/ScenarioNet'
    args=[str(py),'-Bu' if s=='06' else '-Bsu',str(D/'worker.py'),s,role,phase,pin]
    when=time.time_ns()
    with (stage/(phase+'.log')).open('xb') as f:
        proc=subprocess.Popen(args,env=env,cwd=RUN[s],stdin=subprocess.DEVNULL,stdout=f,stderr=subprocess.STDOUT)
        rc=proc.wait()
    info=dict(pid=proc.pid,phase=phase,rc=rc,start=when,end=time.time_ns())
    publish(stage/(phase+'.exit'),info)
    need(rc==0)
    return info
def run(s,pin):
    os.umask(0o077)
    g=authenticate(s,pin)
    formal=previous(g)
    base=dest(s)
    base.mkdir(mode=0o700)
    phase='admit'
    try:
        closed={}
        for role in ('certificate',):
            phase=role+'_admission'
            need(formal['stages'][-1]['rc']==0 and read(FORMAL/'CLOSED')==enc(formal))
            physical(s)
            already={}
            while True:
                proof=admission(s,g,role,already)
                if proof['ready']:break
                with (base/'resource_wait').open('ab') as f:
                    f.write(enc(dict(phase=phase,proof=proof)));f.flush();os.fsync(f.fileno())
                if time.time_ns()+130*10**9>=g['until_ns']:
                    publish(base/'DEFERRED',dict(phase=phase,proof=proof));return 75
                time.sleep(120)
            need(previous(g)==formal);guard(s,g);physical(s)
            import peer08
            need(peer08.status(g)==proof['s08'])
            stage=base/role;stage.mkdir()
            start=publish(stage/'START',dict(grant=pin,proof=proof,role=role,seed=s,parent=os.getpid(),ns=time.time_ns()))
            statuses=[]
            for action in ('produce','verify'):
                phase=role+'_'+action
                guard(s,g)
                statuses.append(launch(s,role,stage,action,pin))
            phase=role+'_close';guard(s,g)
            d=stage/'ledger'
            name='ORDER_VERIFIED.json' if role=='formal' else 'ORDERCERT_VERIFIED.json'
            raw=read(d/name);v=json.loads(raw)
            need(v['seed']==int('202610'+s) and v['totals']['windows']==32 and v['totals']['actions']==273)
            need(v['totals']['actions_equal_to_the_native_input']==32)
            need(sha(read(d/'SHA256SUMS.txt'))==v['sha256sums_sha256'])
            h=json.loads(read(stage/'HOST_CHECK_RECEIPT.json'))
            need(h['actions']==584 and h['windows']==32 and h['verdict']=='pass' and h['check']==sha(read(stage/'HOST_CHECK.json')))
            tail=json.loads(read(stage/'TAIL.json'))
            need(tail['all']['n']==32)
            z=dict(role=role,start=start,stages=statuses,verification=sha(raw),manifest=v['sha256sums_sha256'],
                   totals=v['totals'],pins=v['digests'],host=sha(enc(h)),tail=tail,release=False)
            z['nss']=sha(read(stage/'NSS'))
            need(h['nss']==z['nss'])
            publish(stage/'CLOSED',z);closed[role]=z
        need(previous(g)==formal)
        publish(base/'CLOSED',dict(grant=pin,formal_closed=sha(enc(formal)),arms=closed,seed=s,release=False))
        return 0
    except BaseException as ex:
        publish(base/'HOLD',dict(phase=phase,error=type(ex).__name__,ns=time.time_ns()));return 1
if __name__=='__main__':
    sys.path.insert(0,str(D))
    pin,=sys.argv[1:]
    s='07'
    result=run(s,pin)
    publish(dest(s)/'EXIT',result)
    if result!=0:sys.exit(result)
