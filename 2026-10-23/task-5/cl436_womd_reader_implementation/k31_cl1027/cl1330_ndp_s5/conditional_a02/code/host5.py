"""241, one S5 P0 timing only. The external issuer pins grant and FILES bytes.
PC preparation exercises only modules() and configuration(). No evaluator or training inputs.
"""
import os, sys, ctypes, math, json, gc, time, subprocess, hashlib, functools
from contextlib import redirect_stdout, ExitStack
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=Path("/home/thsxw/cl1330_ndp_s5_a02")
USED=ROOT/"cal.1.P0.0.0.used"
SEAL="3434af1b7fb0572edf21a7d8cb5d95fbe7ad44f2c9559b52953ee400e2325e36"
OWNER="ed5ce6a0574e446ef13f4110bc504fed5ff116657dc77d604f681cbe34ca90fb"
EXPIRES=1797859800000000000
ATTEMPT="NDPNet-CL1330-S5-cal.1.P0.0.0-a02"
PY="/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
ENTRY="tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main"
START=time.monotonic()
PHASE="startup"
OUT=None

def need(v):
    if not v: raise ValueError("S5 precondition")

def sha(data):
    return hashlib.sha256(data).hexdigest()

def pack(o):
    return (json.dumps(o,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)+"\n").encode()

def checked(p,digest):
    need(p.resolve(strict=True)==p and p.is_file())
    b=p.read_bytes()
    need(sha(b)==digest)
    return b

def grant_for(manifest):
    return dict(attempt=ATTEMPT,owner_sha256=OWNER,cpu=23,expires_ns=EXPIRES,ram_gib=20,manifest_sha256=manifest)

def modules():
    sys.path[:0]=[str(HERE),str(HERE/ENTRY)]
    import main,adapter_r3,independent,s5_timing,source5
    need(Path(main.__file__).resolve()==HERE/ENTRY/"main.py")
    need(main.code()==json.loads((HERE/"code.json").read_bytes()))
    need(main.r.cl298_core.RSS_LIMIT_GB==12)
    import policies
    policies.core.Config=functools.partial(policies.core.Config,threads=1)
    return main,adapter_r3,independent,s5_timing,source5

def configuration(main,src,pins,token):
    need(pins["model"]=="NDPNet" and pins["scope"]=="E9")
    need(json.loads((HERE/ENTRY/"ledger_refs.json").read_bytes())==pins["ledgers"])
    plan=main.identity(src.PLAN)
    return dict(pins["support"],model="NDPNet",scope="E9",review_only=False,
                source=SEAL,clearance=token,plant=src.PLAN,scientific_approval=plan,
                positive_control=plan,code=main.code(),ledgers=pins["ledgers"],
                training_status=pins["training_status"])

UID=1000090
def available30():
    value=int(next(row.split()[1] for row in Path('/proc/meminfo').read_text().splitlines() if row.startswith('MemAvailable:')))*1024
    base=Path('/sys/fs/cgroup')
    sub,=[row[4:] for row in Path('/proc/self/cgroup').read_text().splitlines() if row.startswith('0::/')]
    cur=base/sub
    if cur.resolve(strict=True)!=cur or not (cur==base or base in cur.parents):raise ValueError('cgroup')
    while True:
        for n in ('memory.max','memory.high'):
            if (cur/n).exists():
                x=(cur/n).read_text().strip()
                if x!='max':value=min(value,int(x)-int((cur/'memory.current').read_text()))
        if cur==base:return value
        cur=cur.parent

def credit30(p):
    proc=Path('/proc/3654495')
    try:
        def current():
            z=(proc/'stat').read_bytes().rsplit(b')',1)[1].split()
            return (proc.stat().st_uid==UID and z[0] not in (b'Z',b'X') and int(z[19])==p['k6_tick']
                    and Path('/proc/sys/kernel/random/boot_id').read_text().strip()==p['boot'])
        if not current():return 0
        banks={}
        for f in (proc/'fd').iterdir():
            if os.readlink(f)!='/memfd:k6-rows (deleted)':continue
            v=f.stat()
            if v.st_size!=9686609744 or v.st_uid!=UID or os.readlink(f)!='/memfd:k6-rows (deleted)':return 0
            banks[v.st_dev,v.st_ino]=min(v.st_size,v.st_blocks*512)
        if len(banks)!=3 or not current():return 0
        credit=sum(banks.values())
        if p.get('credit_anon') is not True:return credit
        if p['boot']!='a11acd87-d3ec-4314-b818-3d5377592b66' or p['k6_tick']!=31464776:return 0
        # Anonymous RSS excludes the shmem banks. VmRSS is only a ceiling.
        status={}
        for z in (proc/'status').read_text().splitlines():
            key,_,tail=z.partition(':')
            if key not in ('RssAnon','VmRSS','VmSwap'):continue
            v=tail.split()
            if key in status or len(v)!=2 or v[1]!='kB' or not v[0].isdigit():return 0
            status[key]=int(v[0])*1024
        if status['VmSwap'] or not 0<=status['RssAnon']<=status['VmRSS']<=32*2**30:return 0
        if not current():return 0
        return min(70*2**30,credit+status['RssAnon'])
    except (OSError,KeyError,ValueError):return 0

def room():
    import resource
    vm=subprocess.check_output(["/usr/bin/vmstat","1","4"],text=True)
    samples=[list(map(int,x.split())) for x in vm.splitlines()[-3:]]
    need(len(samples)==3 and all(x[6]==x[7]==0 and x[14]>0 and x[15]<10 for x in samples))
    need(Path("/proc/sys/vm/overcommit_memory").read_text().strip()=="0")
    need(not Path("/proc/swaps").read_text().splitlines()[1:])
    a=available30()
    k=credit30(dict(boot="a11acd87-d3ec-4314-b818-3d5377592b66",k6_tick=31464776,credit_anon=True))
    need(a+k >= (94+20)*2**30)
    v=os.statvfs(ROOT)
    need(v.f_bavail*v.f_frsize>=2*2**30 and v.f_favail>=512 and resource.getrlimit(7)[0]>=128)
    base=Path("/sys/fs/cgroup")
    rel,=[l[4:] for l in Path("/proc/self/cgroup").read_text().splitlines() if l.startswith("0::/")]
    p=base/rel
    while p!=base:
        if (p/"cpu.max").exists():need((p/"cpu.max").read_text().split()[0]=="max")
        p=p.parent
    need(os.sched_getaffinity(0)=={23} and os.nice(0)==19)
    need(ctypes.CDLL(None).syscall(252,1,0)>>13==3) # x86_64 ioprio_get
    return a,k

def restrict(files):
    # Linux x86_64 Landlock ABI 4. Exact file rules, no directory-wide research grants.
    libc=ctypes.CDLL(None,use_errno=True)
    attr=(ctypes.c_uint64*2)((1<<15)-1,3)
    fd=libc.syscall(444,ctypes.byref(attr),ctypes.sizeof(attr),0)
    need(fd>=0)
    def allow(p,rights):
        f=os.open(p,os.O_PATH|os.O_CLOEXEC)
        try:
            rule=(ctypes.c_uint32*3)(rights,0,f)
            need(libc.syscall(445,fd,1,ctypes.byref(rule),0)==0)
        finally: os.close(f)
    try:
        for p in files:
            need(p.resolve(strict=True)==p and p.is_file())
            allow(p,4)
        allow(Path(sys.prefix)/"lib",12)
        allow(Path("/proc/self/status"),4)
        need(libc.prctl(38,1,0,0,0)==0 and libc.syscall(446,fd,0)==0)
    finally: os.close(fd)
    def audit(event,args):
        if event in ("socket.connect","socket.bind","os.fork","os.exec","subprocess.Popen","os.system"):
            raise PermissionError("S5 isolation")
    sys.addaudithook(audit)

def mark(phase,seed=None,**fields):
    global PHASE
    import resource
    PHASE=phase
    gc.collect()
    ctypes.CDLL(None).malloc_trim(0)
    record=dict(stage=phase,seed=seed,unix_ns=time.time_ns(),cpu_s=round(time.process_time(),3),
                elapsed_s=round(time.monotonic()-START,3),peak_kib=resource.getrusage(0).ru_maxrss,**fields)
    OUT.write(pack(record))
    OUT.flush()
    os.fsync(OUT.fileno())

def consume(token):
    need(time.time_ns()<EXPIRES)
    with USED.open("xb") as f:
        f.write(pack(dict(attempt=ATTEMPT,pid=os.getpid(),at_ns=time.time_ns(),grant=token)))
        f.flush()
        os.fsync(f.fileno())
    d=os.open(ROOT,os.O_DIRECTORY)
    try: os.fsync(d)
    finally: os.close(d)

def entry(token,probe):
    import resource, socket
    need(ROOT.parent==Path("/home/thsxw") and ROOT.name.startswith("cl1330_ndp_s5_"))
    need(OWNER and ATTEMPT and EXPIRES>0)
    need(HERE==ROOT/"code" and socket.gethostname()=="newslab-server-241" and os.getuid()==UID)
    need(os.uname().machine=="x86_64" and ctypes.CDLL(None).syscall(444,0,0,1)>=4)
    need(sys.flags.isolated and sys.dont_write_bytecode and os.environ.get("CUDA_VISIBLE_DEVICES")=="")
    need(sys.executable==PY and sha(Path(PY).read_bytes())=="181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8")
    need(not os.path.lexists(USED))
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    need(ctypes.CDLL(None).prctl(4,0,0,0,0)==0)
    raw=(HERE/"FILES.json").read_bytes()
    manifest=sha(raw)
    if probe:
        need(token==manifest)
        grant=None
    else:
        signed=checked(ROOT/"grant.json",token)
        need(signed==pack(grant_for(manifest)))
        grant=json.loads(signed)
    files=json.loads(raw)
    need(all(HERE in (HERE/k).resolve().parents and sha(checked(HERE/k,h))==h for k,h in files.items()))
    need({p.relative_to(HERE).as_posix() for p in HERE.rglob("*") if p.is_file()}==set(files)|{"FILES.json"})
    checked(HERE/"OWNER_S5_A02.txt",OWNER)
    pins=json.loads(checked(HERE/"s5_source_pins.json",SEAL))
    mark("dependencies")
    import torch, torch._dynamo
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    main,boundary,oracle,adapter,src=modules()
    kernel=main.r.fit.__globals__["cl298_core"]
    need(kernel is main.r.cl298_core is sys.modules["cl298_core"])
    need(kernel.score_ext.__globals__ is kernel.rss_check.__globals__ is vars(kernel))
    need(kernel.score_ext.__globals__["rss_check"] is kernel.rss_check)
    if not probe:
        ram=grant["ram_gib"]
        need(type(ram) is int and ram==20)
        kernel.RSS_LIMIT_GB=float(ram)
        need(kernel.rss_check.__globals__["RSS_LIMIT_GB"]==ram)
    cfg=configuration(main,src,pins,token)
    pin=main.identity(cfg)
    need(not torch.cuda.is_initialized() and len(os.listdir("/proc/self/task"))==1)
    need(not [i for i in os.listdir("/proc/self/fd") if int(i)>OUT.fileno() and os.path.exists("/proc/self/fd/"+i)])
    a,k=room()
    mark("preflight",available=a,credit=k,manifest=manifest)
    if probe:
        restrict([HERE/f for f in files])
        need(main.code()==cfg["code"] and main.r.cl298_core.rss_gb() is not None)
        import projected
        projected.PJ.wording()
        # Zero CPU parameter only, no optimizer step, dataset or model.
        torch.optim.AdamW([torch.zeros(1,requires_grad=True)],lr=1e-3)
        mark("no_input_probe_done")
        return
    from prior_a01 import prior
    previous=prior(sys.argv[3])
    mark("prior_rss_exit_verified",previous=previous)
    consume(token)
    mark("reserved",grant=token,manifest=manifest,rss_limit_gib=kernel.RSS_LIMIT_GB)
    root=Path(pins["derived_241"])
    landed=root/"LANDED_CL1169.json"
    inputs=[landed]+[Path(cfg[x]) for x in ("features","native","cache")]
    for seed,b in cfg["ledgers"].items():
        inputs.extend([root/b["manifest"],root/("ndpnet_"+seed+".bin")])
    restrict([HERE/f for f in files]+inputs)
    mark("binding")
    checked(landed,pins["landed_sha256"])
    with ExitStack() as stack:
        ordered,dbs=main.bind(cfg,stack)
        need(pin==main.identity(cfg) and main.r.cl298_core.rss_gb() is not None)
        evidence=dict(config=pin,authorization=token,scope="E9",source=SEAL,
                      reader=cfg["code"],ledger_refs=cfg["ledgers"],shared_support=cfg["order_sha"],
                      bound_folds=cfg["folds"],training_status=cfg["training_status"],plan=cfg["scientific_approval"],
                      readback_verified=True,isolation_verified=True,source_kind="synthetic_only",
                      independent_domain=oracle.reconstruct is not main.prepare and oracle.fit_view is not main.r.fit,
                      no_truth_handle=True)
        mark("bound")
        coverage=src.run(main,boundary,oracle,adapter,cfg,evidence,ordered,dbs,mark)
        mark("timing_complete",exit=0,**coverage)

if __name__=="__main__":
    # Parent starts a clean detached process. Stdout is the only administrative sink.
    os.umask(0o077)
    os.closerange(3,1048576)
    OUT=os.fdopen(os.dup(1),"wb")
    with open(os.devnull,"wb") as sink:
        for fd in (1,2): os.dup2(sink.fileno(),fd)
    try:
        need(sys.argv[1:] and (sys.argv[1],len(sys.argv)) in (("probe",3),("one",4)))
        entry(sys.argv[2],sys.argv[1]=="probe")
    except BaseException as exc:
        t=exc.__traceback__
        frames=[]
        while t:
            frames.append((Path(t.tb_frame.f_code.co_filename).name,t.tb_lineno))
            t=t.tb_next
        mark("stopped",exit=1,where=PHASE,error=type(exc).__name__,frames=frames[-6:])
        sys.exit(1)
