"""Separate project-only S05 observer. No command line. No worker edits, signal or retry.
Caller authenticates this file, the outer order, and the already installed software.
The filesystem namespace below covers only this job's incremental phase products.
"""
import hashlib,json,os,select,stat,time,types
from pathlib import Path
R=Path('/home/thsxw/wf_nuplan_7b_241_a01')
A=R/'authority'
SOFT='a830a9803654692fe452c592c7b65b411bf14ee8ca0e51c245fb4ff06d63d490'
METRICS=('logical','allocated','files','directories','inodes')
STAGES=('project',)
TREE=('cache','project_tmp')
FIXED=('common_windows.json','projection_inputs.json','SPEED_WINDOWS.json',
       'B10_ORDERS.json','inputs.json','batch.json')
CAP=128*1024**3
def need(v):
    if not v:raise ValueError('S05 HOLD')
def encode(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def H(b):return hashlib.sha256(b).hexdigest()
def emit(f,x):
    b=encode(x)+b'\n'
    need(f.write(b)==len(b))
    f.flush()
    os.fsync(f.fileno())
def base_paths():
    for n in FIXED:yield R/n
    for stage in STAGES:
        for kind in ('access','done','stop'):yield R/(stage+'.'+kind+'.json')
        for kind in ('submit','spent','pending','exit','hold'):
            yield A/('first241.'+stage+'.'+kind+'.json')
def count(entries):
    x=dict.fromkeys(METRICS,0)
    seen=set()
    for s in entries:
        need(s.st_dev==2065 and s.st_uid==1000090 and (s.st_dev,s.st_ino) not in seen)
        seen.add((s.st_dev,s.st_ino))
        if stat.S_ISDIR(s.st_mode):x['directories']+=1
        else:
            need(stat.S_ISREG(s.st_mode) and s.st_nlink==1)
            x['files']+=1
            x['logical']+=s.st_size
        x['allocated']+=s.st_blocks*512
        x['inodes']+=1
    return x
def scan():
    """Only generated trees. No names or file data retained. Never follow links."""
    churn=[0]
    def walk(parent,name):
        try:s=os.stat(name,dir_fd=parent,follow_symlinks=False)
        except FileNotFoundError:
            churn[0]+=1
            return
        need(s.st_dev==2065 and s.st_uid==1000090)
        yield s
        if stat.S_ISDIR(s.st_mode):
            try:fd=os.open(name,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW,dir_fd=parent)
            except FileNotFoundError:
                churn[0]+=1
                return
            try:
                need(os.path.samestat(s,os.fstat(fd)))
                with os.scandir(fd) as ls:
                    for ent in ls:yield from walk(fd,ent.name)
            finally:os.close(fd)
    def everything():
        for path in base_paths():
            try:s=path.lstat()
            except FileNotFoundError:continue
            need(stat.S_ISREG(s.st_mode))
            yield s
        root=os.open(R,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
        try:
            for name in TREE:
                try:s=os.stat(name,dir_fd=root,follow_symlinks=False)
                except FileNotFoundError:continue
                need(stat.S_ISDIR(s.st_mode))
                yield from walk(root,name)
        finally:os.close(root)
    x=count(everything())
    fs=os.statvfs(R)
    return dict(x,at_ns=time.time_ns(),mono_ns=time.monotonic_ns(),churn=churn[0],
        free=fs.f_bavail*fs.f_frsize,free_inodes=fs.f_favail,
        fs_free=fs.f_bfree*fs.f_frsize,fs_inodes=fs.f_ffree)
def limits(stage,budget,order):
    need(stage in STAGES and order['phase']==stage and budget['stage']==stage and budget['dev']==2065)
    need(set(budget)=={'stage','dev','interval_ms','limit_bytes','added_bytes','added_inodes',
        'unreflected_bytes','unreflected_inodes'})
    for k,v in budget.items():
        if k!='stage':need(type(v) is int and v>=0)
    need(budget['limit_bytes']==order['s05_limit_bytes']==CAP and budget['interval_ms']>0)
    # Initial admission. CAP is the frozen upstream writer identity only.
    # Counts include two S05 files. Dynamic cache, service and metadata allowances
    # must be included in the signed incremental estimate as appropriate.
    # cache directory + 4817 shards + INDEX, six named outputs, access/done,
    # submit/spent/pending/exit, trace/summary. Allow additional room in grant.
    need(budget['added_bytes']>0 and budget['added_inodes']>=4833)
    b=budget['added_bytes']+budget['unreflected_bytes']
    n=budget['added_inodes']+budget['unreflected_inodes']
    need(order['required_free_bytes']>=b and order['required_inodes']>=n)
    return order['required_free_bytes'],order['required_inodes']
def quantify(row,first,trace):
    # Trace is accounted separately, not silently attributed to other users.
    row=dict(row,trace_allocated=trace.st_blocks*512,trace_size=trace.st_size)
    row['other_net_allocated']=first['fs_free']-row['fs_free']-(row['allocated']-first['allocated'])-row['trace_allocated']
    row['other_net_inodes']=first['fs_inodes']-row['fs_inodes']-(row['inodes']-first['inodes'])-1
    return row
def statistics(rows):
    first=rows[0]
    need(first['event']=='initial' and rows[-1]['event']=='final')
    need(all(r['event']=='sample' for r in rows[1:-1]))
    need(all(a['mono_ns']<=b['mono_ns'] for a,b in zip(rows,rows[1:])))
    columns=list(METRICS)+['free','free_inodes','other_net_allocated','other_net_inodes']
    return dict(initial=first,final=rows[-1],samples=len(rows),
        sampled_max={k:max(r[k] for r in rows) for k in columns},
        sampled_min={k:min(r[k] for r in rows) for k in columns},
        max_increase={k:max(r[k]-first[k] for r in rows) for k in METRICS},
        max_gap_ns=max(b['mono_ns']-a['mono_ns'] for a,b in zip(rows,rows[1:])),
        transient_misses=sum(r['churn'] for r in rows))

def supervise(f,rx,first,delay):
    # A single writer at a time. EOF without the parent marker leaves partial evidence.
    while True:
        ready,_,_=select.select([rx],[],[],delay)
        if ready:
            need(os.read(rx,1)==b'E')
            return
        row=quantify(scan(),first,os.fstat(f.fileno()))
        emit(f,dict(row,event='sample'))

def measure(f,first,delay,operation):
    rx,tx=os.pipe()
    try:pid=os.fork()
    except BaseException:
        os.close(rx)
        os.close(tx)
        raise
    if not pid:
        code=2
        try:
            os.close(tx)
            supervise(f,rx,first,delay)
            code=0
        finally:os._exit(code)
    os.close(rx)
    try:return operation()
    finally:
        try:need(os.write(tx,b'E')==1)
        finally:
            os.close(tx)
            child,status=os.waitpid(pid,0)
            need(child==pid and os.waitstatus_to_exitcode(status)==0)

def run_metered(stage,*,accepted_bytes,budget,authenticated_order,verified_sha256):
    """Only after the external stage issuer checks the order, its budget and software pins.
    S05 budget is hashed as compact sorted ASCII JSON without LF. A single operation
    is fixed here. No callback, independent grant, CLI, worker termination or retries.
    """
    need(stage in STAGES and Path(__file__)==R/'meter_project.py')
    os.umask(0o077)
    file=R/'s05_241.py'
    s=file.lstat()
    need(stat.S_ISREG(s.st_mode) and s.st_uid==1000090 and s.st_nlink==1 and file.resolve(strict=True)==file)
    b=file.read_bytes()
    need(H(b)==SOFT)
    soft=types.ModuleType('wf_software')
    soft.__file__=str(file)
    exec(compile(b,str(file),'exec'),vars(soft))
    m,y=soft.base(accepted_bytes)
    m.directory(A)
    g=m.parse(m.check(authenticated_order,verified_sha256))
    need(g['parent_sha256']==soft.PARENT and g['accepted']==m.ACCEPTED)
    m.read(Path(__file__),m.pin(g['meter_sha256']))
    need(g['s05_sha256']==H(encode(budget)))
    required,inos=limits(stage,budget,g)
    m.valid_window(g)
    project=m.module('project_parent.py',m.pin(g['project_parent_sha256']))
    need(g['finish']==g['project_parent_sha256'] and project.ISSUE==g['issue'])
    project.check_start(m,g)
    trace=project.record('s05').with_suffix('.jsonl')
    summary=project.record('s05_close')
    m.absent(summary)
    m.absent(trace)
    m.absent(R/'cache')
    first=scan()
    state='HOLD'
    result=None
    with trace.open('xb',buffering=0) as f:
        try:
            emit(f,dict(first,event='initial',order=verified_sha256,budget=budget,
                        trace_size=0,trace_allocated=0,other_net_allocated=0,other_net_inodes=0))
            fd=os.open(A,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
            try:os.fsync(fd)
            finally:os.close(fd)
            need(first['free']>=required and first['free_inodes']>=inos)
            result=measure(f,first,budget['interval_ms']/1000,
               lambda:project.run_once(authenticated_order,verified_sha256=verified_sha256,accepted_bytes=accepted_bytes))
            need(result['phase']==stage and result['status']=='EXIT_ZERO' and result['rc']==0)
            need(result['s05']==g['s05_sha256'] and result['s05_limit_bytes']==CAP)
            m.check_root(y)
            state='EXIT_ZERO'
        finally:
            try:
                end=quantify(scan(),first,os.fstat(f.fileno()))
                emit(f,dict(end,event='final',outcome=state))
            except BaseException:
                emit(f,dict(event='incomplete',at_ns=time.time_ns(),outcome='HOLD'))
                raise
            raw=m.read(trace)
            rows=[m.parse(line) for line in raw.splitlines()]
            stats=statistics(rows)
            if any(r['free']<budget['unreflected_bytes'] or r['free_inodes']<budget['unreflected_inodes'] for r in rows):
                state='HOLD'
            closure=m.put(summary,dict(stats,stage=stage,status=state,order=verified_sha256,
                trace_sha256=H(raw),trace_bytes=len(raw),trace_allocated=trace.stat().st_blocks*512,
                parent_exit=result['exit_sha256'] if result is not None else None))
    need(state=='EXIT_ZERO')
    return dict(stage=stage,parent=result,trace_sha256=H(raw),summary_sha256=closure,
        trace_bytes=len(raw),summary_bytes=summary.stat().st_size,
        admin_allocated=(trace.stat().st_blocks+summary.stat().st_blocks)*512,admin_inodes=2,
        sampled_max=stats['sampled_max'],max_increase=stats['max_increase'],samples=stats['samples'])
