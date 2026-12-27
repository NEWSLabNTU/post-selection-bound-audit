"""This template is rendered only for an externally issued grant. No arguments on import."""
import os,sys,json,hashlib,time,base64,subprocess,signal,socket
from pathlib import Path
def need(v):
    if not v:raise ValueError('S5 one-shot contract')
def sha(v):return hashlib.sha256(v).hexdigest()
def pack(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def check(p,h):
    need(p.resolve(strict=True)==p and p.is_file())
    data=p.read_bytes()
    need(sha(data)==h)
    return data
def boot():return Path('/proc/sys/kernel/random/boot_id').read_text().strip()
def proc(pid):
    status=(Path('/proc')/str(pid)/'stat').read_bytes().rsplit(b')',1)[1].split()
    return int(status[19])
def environment():
    need(sys.flags.isolated and sys.dont_write_bytecode and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(sys.executable==PY and sha(Path(PY).read_bytes())==PY_SHA)
    need(ROOT.resolve(strict=True)==ROOT and ROOT==Path.cwd() and ROOT.name=='cl1330_ndp_s5_'+ATTEMPT)
    need(boot()==BOOT)
    for d in (ROOT,ADMIN,ROOT/'restricted',CODE):
        st=d.stat()
        need(d.resolve(strict=True)==d and d.is_dir() and st.st_uid==1000090 and st.st_mode&0o077==0)
def verified(raw):
    need(sha(raw)==EXTERNAL)
    r=json.loads(raw)
    need(pack(r)+b'\n'==raw and r['root']==str(ADMIN))
    a,t=r['scope'],r['ticket']
    need(a['owner_sha256']==OWNER and a['request_sha256']==REQUEST and a['package_sha256']==PACKAGE)
    need(a['receipt_sha256']==RECEIPT and a['site_review']==REVIEW and a['resources']['boot']==BOOT)
    need(t['context']==sha(pack(a))==CONTEXT and t['attempt']==ATTEMPT)
    return r

def install(encoded,watcher):
    import fcntl
    environment()
    raw=base64.b64decode(encoded,validate=True)
    r=verified(raw)
    lock=os.open(ROOT,os.O_DIRECTORY|os.O_CLOEXEC)
    try:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        need({p.name for p in ROOT.iterdir()}=={'code','admin','restricted'})
        need(not any(ADMIN.iterdir()) and not any((ROOT/'restricted').iterdir()))
        m=json.loads(check(CODE/'FILES.json',PACKAGE))
        need(len(m)==98 and m['code.json']==READER)
        found=set()
        for file in CODE.rglob('*'):
            need(not file.is_symlink())
            if file.is_dir():continue
            need(file.is_file() and file.stat().st_mode&0o222==0)
            found.add(file.relative_to(CODE).as_posix())
        need(found==set(m)|{'FILES.json'})
        for k,h in m.items():check(CODE/k,h)
        sys.path.insert(0,str(CODE))
        import site_entry,site_custody,parent
        site_entry.platform_guard(ROOT)
        scope,t=r['scope'],r['ticket']
        pins=(parent.FIRST,parent.BUCKETS,parent.READER)
        need(tuple(scope['pins'])==pins and site_custody.inventory(CODE,PACKAGE,pins)==m)
        ticket=parent.Ticket(**dict(t,cpu_set=tuple(t['cpu_set'])))
        site_entry.policy(ticket,scope['resources'])
        need(t['first_pin']==site_entry.first_pin(CODE,CONTEXT))
        need(set(t['cpu_set'])<=os.sched_getaffinity(0))
        need(scope['issued_ns']<=time.time_ns()<t['end_ns']-t['reserve_ns'])
        need(boot()==BOOT and not any(ADMIN.iterdir()) and not any((ROOT/'restricted').iterdir()))
        fd=os.open(GRANT,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o400)
        with os.fdopen(fd,'wb') as f:
            need(f.write(raw)==len(raw))
            f.flush()
            os.fsync(f.fileno())
        os.fsync(lock)
        need(check(GRANT,EXTERNAL)==raw)
    finally:os.close(lock)
    signal.signal(signal.SIGHUP,signal.SIG_IGN)
    proc0=subprocess.Popen([PY,'-IB','-u','-c',watcher],cwd=ROOT,stdin=subprocess.DEVNULL,
             stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,close_fds=True,start_new_session=True)
    line=proc0.stdout.readline()
    proc0.stdout.close()
    need(line and json.loads(line)['supervisor']==proc0.pid)
    print(line.decode('ascii').strip(),flush=True)

def supervise(entry):
    environment()
    verified(check(GRANT,EXTERNAL))
    need(not any(ADMIN.iterdir()))
    rec=dict(attempt=ATTEMPT,context=CONTEXT,grant_sha=EXTERNAL,package=PACKAGE,boot=BOOT,
             supervisor=os.getpid(),supervisor_tick=proc(os.getpid()),launch_ns=time.time_ns())
    p=subprocess.Popen([PY,'-IB','-u','-c',entry],cwd=ROOT,stdin=subprocess.DEVNULL,
                       stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,close_fds=True)
    rec.update(pid=p.pid,tick=proc(p.pid))
    try:os.write(1,pack(rec)+b'\n')
    except OSError:pass
    rc=p.wait()
    rec.update(rc=rc,end_ns=time.time_ns())
    fd=os.open(ADMIN/'outer.exit.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
    with os.fdopen(fd,'wb') as f:
        raw=pack(rec)+b'\n'
        need(f.write(raw)==len(raw))
        f.flush()
        os.fsync(f.fileno())
    d=os.open(ADMIN,os.O_DIRECTORY)
    try:os.fsync(d)
    finally:os.close(d)
    sys.exit(0 if rc==0 else 1)

def observe():
    # Administrative files only. No opening, hashing or listing the restricted directory's contents.
    environment()
    r=verified(check(GRANT,EXTERNAL))
    out=dict(attempt=ATTEMPT,context=CONTEXT,grant_sha=EXTERNAL,at_ns=time.time_ns())
    def get(name):
        p=ADMIN/name
        if not os.path.lexists(p):return None
        need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_nlink==1)
        raw=p.read_bytes()
        need(raw.endswith(b'\n'))
        a=json.loads(raw)
        need(a['context']==CONTEXT and a['attempt']==ATTEMPT)
        out.setdefault('sha',{})[name]=sha(raw)
        return a
    def select(a,*keys):return {k:a[k] for k in keys if k in a}
    outer=get('outer.exit.json')
    if outer:
        need(outer['grant_sha']==EXTERNAL and outer['package']==PACKAGE and outer['boot']==BOOT)
        out['outer']=select(outer,'pid','tick','supervisor','supervisor_tick','launch_ns','end_ns','rc')
    stop=get('stopped.json')
    if stop:out['stopped']=select(stop,'at_ns','reason','finished','unstarted')
    close=get('closed.json')
    used,exits={},{}
    for j in (1,*range(2,20),0):
        a=get('used.json' if j==1 else 'b%02d.used.json'%j)
        if a:
            need(a['bucket']==j and a['cpu'] in r['ticket']['cpu_set'])
            if j==1:need(a['ticket']==r['ticket'])
            used[j]=select(a,'at_ns','pid','cpu','free','sample')
        x=get('b%02d.exit.json'%j)
        if x:
            need(x['bucket']==j and (not a or x['pid']==a['pid']))
            exits[j]=select(x,'at_ns','pid','rc','state','done','error','packet_sha')
    out.update(used=used,exits=exits)
    if not outer:
        samples=sorted(ADMIN.glob('capacity_??????.json'))
        if samples:
            sample=samples[-1]
            need(sample.resolve(strict=True)==sample and sample.stat().st_nlink==1)
            raw=sample.read_bytes()
            snap=json.loads(raw)
            need(snap['context']==CONTEXT)
            out['last_capacity']=dict(file=sample.name,sha256=sha(raw),**select(snap,
                'at_ns','available','cgroup_headroom','idle_pct','swap_active','io_clear','free_bytes','free_inodes'))
        for j in set(used)-set(exits):
            path=ADMIN/('b%02d.stages.jsonl'%j)
            if not os.path.lexists(path):continue
            need(path.resolve(strict=True)==path and path.stat().st_nlink==1)
            raw=path.read_bytes()
            complete=raw.split(b'\n')[:-1]
            if complete:
                row=json.loads(complete[-1])
                need((row['context'],row['pid'],row['bucket'])==(CONTEXT,used[j]['pid'],j))
                out.setdefault('latest',{})[j]=select(row,'at_ns','pid','stage','group','seed','cpu_ns','peak_bytes')
    z=get('p0.json')
    if z:
        st=z['stage']
        need(st['context']==CONTEXT and st['first_pin']==r['ticket']['first_pin'] and st['pid']==used[1]['pid'])
        out['p0']=select(st,'pid','group_ns','total_ns','cpu_ns','peak_bytes','seeds','views')
    dec=get('decision.json')
    if dec:
        need(z and dec['pid']==used[1]['pid'] and dec['first_pin']==r['ticket']['first_pin'])
        out['decision']=select(dec,'at_ns','sample','room','forecast','proceed')
    if close:out['closed']=select(close,'at_ns','groups','buckets','private_sha','cpu_ns')
    ok=bool(outer and outer['rc']==0 and close and not stop and dec and dec['proceed'] is True
            and len(used)==len(exits)==20 and close['groups']==107 and close['buckets']==20
            and close['exits']=={str(i):0 for i in range(20)}
            and all(x['rc']==0 and x['state']=='complete' and x['done'] and not x['error'] for x in exits.values())
            and exits[0]['packet_sha']==close['private_sha']
            and sum(x['done'][-1] for x in exits.values())==close['cpu_ns']<=r['ticket']['cpu_budget_ns'])
    out['state']='outer_verified' if ok else ('stopped_or_inconsistent' if outer or stop else 'no_outer_exit_yet')
    print(pack(out).decode('ascii'))
    if outer or stop:need(ok)
