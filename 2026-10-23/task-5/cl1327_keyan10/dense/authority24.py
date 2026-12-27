"""E9 only. Caller authenticates the closed 241 journal, owner grant and both source manifests before import."""
import sys, os, time, json, hashlib, resource, fcntl
from types import SimpleNamespace
from pathlib import Path
ROOT=Path(__file__).resolve().parent
J=ROOT/'cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
OWNER='cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c'
B5='0eb54f95902b62e6deb5e55e04e1a64d5412337b00f7c082edaf3363c2993073'
CLOSE='833462aeed08591729e5c69e9acf24d4f847643a73173f5273595022002e3a44'
METHOD='00d86815c58d99ee11cdc23d364669d536017d996e6bd6093399d90475f6a4c8'
REF='4e9f6b40aadf9dcd3c115b975b289f64f4d1136d9b6e62786b22bd967fc781bb'
GB=1<<30
def need(ok):
    if not ok: raise ValueError('HOLD E9 authority')
def sha(b):return hashlib.sha256(b).hexdigest()
def ident(x):return sha(json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False).encode())
def modules():
    need(__debug__ and sys.flags.isolated and sys.dont_write_bytecode)
    for x in (ROOT,J):
        if str(x) not in sys.path:sys.path.insert(0,str(x))
    import budget21_r2 as b, k6r3.series19 as s, main_candidate_CL1318 as m
    for x,y in ((b,ROOT/'budget21_r2.py'),(s,ROOT/'k6r3/series19.py'),(m,J/'main_candidate_CL1318.py')):
        need(Path(x.__file__).resolve()==y)
    need(sha(Path(b.__file__).read_bytes())=='0ea94553938f88a2fa7472746fd1f2a8dac0078709ea4ea6af9e5e61d12c3319')
    need(sha(Path(s.__file__).read_bytes())==b.SERIES and s.PLAN==b.GRID)
    return b,s,m
def grant_ok(g,pin):
    raise RuntimeError('inactive: new attempt and owner disposition required')
    need(ident(g)==pin and g['owner']==g['ruling']==OWNER and g['B5']==B5 and g['refs']==REF)
    need(g['activation']=='d8c5308d5bdbe838d547615d78c3e148864661fa21217be7cc6749453ca8bacb')
    need(g['attempt']=='DenseTNT-CL1324-E9-a02')
    need(g['remedy']=='d2a33da4605c3139f1130398c370cc40760c72404ddf1ce5fd49fc88d609f30d')
    need(g['remedy_request']=='55ce6c39797f8aa1cc114ed57d27f3564d05fb5bc0fe3108f59df3af6e18c658')
    need(g['predecessor']=='03f7569936c9a10f33a35bb8c4f7f65def2d9f638127cab1103837a5c5eb3bcd')
    need(g['cpus']==list(range(24)) and g['reserve_ram']>=24*GB)
    need(type(g['expires_ns'])==int and time.time_ns()<g['expires_ns'])
    need(sha((ROOT/'FILES.json').read_bytes())==g['numeric'])
def build_cfg(grant,pin,p,basis,close):
    grant_ok(grant,pin)
    b,s,m=modules()
    need(ident(close)==CLOSE and close['plan']==ident(p) and close['basis']==ident(basis)==p['basis'])
    need(basis['model']=='DenseTNT' and close['anchors']==p['anchors'] and close['intakes']==p['intakes'])
    raw=(J/'train_refs.json').read_bytes()
    need(sha(raw)==REF and json.loads(raw)['family']==p['B1_closes'])
    plant=dict(model='DenseTNT',grid=s.PLAN,method=METHOD,owner=OWNER)
    return dict(basis,scope='E9',train_sha=REF,source=b.pin(grant['activation']),clearance=OWNER,
                positive_control=METHOD,code=m.code(),ledgers=close['ledgers'],plant=plant,scientific_approval=ident(plant))
def decision(grant,pin,reading):
    grant_ok(grant,pin)
    b,s,m=modules()
    need(reading['scope']=='E9' and reading['attempt']==grant['attempt'])
    need(all(grant[k]==reading[k] for k in ('B5','activation','ruling')))
    return dict(series=b.SERIES,grid=b.GRID,scope='E9',model='DenseTNT',configuration=b.pin(reading['configuration']),
                reader=ident(reading),attempt=reading['attempt'],rule='ceil(I+133.5G)+7200',mode='preapproved_conditional_106',
                limit_s=172800,overhead_s=7200,rest=b.ident(tuple(s.groups())[1:]),expires_ns=grant['expires_ns'],
                authority=pin,adapter=sha(Path(b.__file__).read_bytes()))
def available():
    mem={k:int(v.split()[0])*1024 for k,v in (l.split(':',1) for l in Path('/proc/meminfo').read_text().splitlines())}
    need(mem['SwapTotal']==0 and Path('/proc/sys/vm/overcommit_memory').read_text().strip()=='0')
    free=mem['MemAvailable']
    base=Path('/sys/fs/cgroup')
    sub,=[l[3:] for l in Path('/proc/self/cgroup').read_text().splitlines() if l.startswith('0::')]
    cur=base/sub.lstrip('/')
    need(cur.resolve(strict=True)==cur and (cur==base or base in cur.parents))
    seen=False
    while True:
        for k in ('memory.high','memory.max','cpu.max'):
            p=cur/k
            try:val=p.read_text().split()[0]
            except FileNotFoundError:
                # Unified levels without the CPU controller inherit ancestor limits.
                need(cur==base or (k=='cpu.max' and 'cpu' not in (cur.parent/'cgroup.subtree_control').read_text().split()))
                continue
            if k=='cpu.max':seen=True
            if val!='max':
                need(k!='cpu.max')
                free=min(free,int(val)-int((cur/'memory.current').read_text()))
        if cur==base:break
        cur=cur.parent
    need(seen)
    return free
def banks():
    files={}
    for p in Path('/proc/self/fd').iterdir():
        try:n=os.readlink(p)
        except FileNotFoundError:continue
        if n!='/memfd:k6-rows (deleted)':continue
        f=int(p.name);st=os.fstat(f)
        need(fcntl.fcntl(f,1034)==15 and st.st_size==3299254*367*8)
        files[st.st_dev,st.st_ino]=min(st.st_size,st.st_blocks*512)
    need(len(files)==3)
    return sum(files.values())
def create(decision,reading,cfg,series,main,fd,*,grant,pin,coverage):
    b,s,m=modules()
    need(s is series and m is main and decision==globals()['decision'](grant,pin,reading))
    need(ident(cfg)==decision['configuration']==m.identity(cfg) and cfg['source']==grant['activation'])
    need(cfg['positive_control']==METHOD and cfg['clearance']==OWNER and cfg['train_sha']==REF)
    def files(root,p):
        raw=(root/'FILES.json').read_bytes()
        need(sha(raw)==p)
        data=json.loads(raw)
        for n,h in data.items():
            f=root/n
            need(root in f.parents and f.resolve(strict=True)==f and f.is_file() and sha(f.read_bytes())==h)
        return data
    data=files(ROOT,grant['numeric'])
    oroot=ROOT.parent/'oracle'
    oracle=files(oroot,grant['coverage_code'])
    need('coverage24.py' in oracle and callable(coverage.faults) and callable(coverage.cv_both))
    need(type(coverage).__name__=='Coverage' and Path(sys.modules[type(coverage).__module__].__file__).resolve()==ROOT/'k6r3/orthogonal19.py')
    st=os.fstat(fd);until=decision['expires_ns'];pid=os.getpid()
    def room(proc,n):
        need(pid==proc==os.getpid() and ident(grant)==pin)
        free=available()-grant['reserve_ram']
        # Entry checks require the full original allocation. After caching, subtract
        # already resident pages from remaining demand once. Sealed pread-only
        # shmem is disjoint from anonymous process pages. No file RSS credit.
        # -1 is the handoff barrier after scanning and before building banks.
        need(type(n) is int and -1<=n<=107)
        ram=free
        if n:
            now={k:int(v.split()[0])*1024 for k,v in (line.split(':',1) for line in
                 Path('/proc/self/status').read_text().splitlines()) if k in ('RssAnon','VmRSS')}
            anon=now['RssAnon']
            rss=now['VmRSS']
            if not (0<=anon<=rss<=32*GB and free>=8*GB):
                ram=0
            else:
                ram+=anon+(banks() if n>0 else 0)
        v=os.fstatvfs(fd)
        return dict(ram=max(0,ram),disk=v.f_bavail*v.f_frsize,inodes=v.f_favail,
                    fds=resource.getrlimit(resource.RLIMIT_NOFILE)[0]-len(os.listdir('/proc/self/fd')),valid_until=until)
    return SimpleNamespace(approved=True,receipt=pin,pid=pid,decision=b.ident(decision),configuration=ident(cfg),
        scope='E9',reader=ident(reading),mode=decision['mode'],grid=s.PLAN,until_ns=until,cpus=tuple(grant['cpus']),
        required=dict(ram=70*GB,disk=2*GB,inodes=512,fds=128),resources=room,private_identity=[st.st_dev,st.st_ino],
        evidence={k:reading[k] for k in ('B5','activation','ruling')},coverage=coverage,oracle_verified=True,
        main=data[Path(m.__file__).relative_to(ROOT).as_posix()],
        series_pins={Path(k).name:v for k,v in data.items() if k.startswith('k6r3/')})
