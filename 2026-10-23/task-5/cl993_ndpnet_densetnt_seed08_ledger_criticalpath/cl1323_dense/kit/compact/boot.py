"""118 only. Trusted original executor supplies two independently bound hashes. No resume."""
import datetime, hashlib, json, os, pwd, re, socket, sys, subprocess, time, stat
from pathlib import Path
PY='/home/thsxw/cl820/cl823/venv/bin/python'
HOME=Path('/home/thsxw')
VOL=Path('/mnt/renegade/thsxw')
B1=(HOME/'dense_B1_cl1306',VOL/'dense_B1_cl1306')
B2=(VOL/'cl1148_ctrain/dense_B2_cl1306',)
SUB=HOME/'dense_subset118_20261214'
CODE=Path(__file__).resolve().parent
def ok(v):
    if not v:raise RuntimeError('hold')
def now():return datetime.datetime.now().astimezone().isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def encode(x):return json.dumps(x,sort_keys=True,allow_nan=False,separators=(',',':')).encode()
def checked(p,h):
    ok(p.resolve(strict=True)==p and p.is_file() and re.fullmatch('[0-9a-f]{64}',h))
    b=p.read_bytes();ok(sha(b)==h);return b
def save(p,b):
    with p.open('xb') as f:
        ok(f.write(b)==len(b));f.flush();os.fsync(f.fileno())
    fd=os.open(p.parent,os.O_DIRECTORY)
    try:os.fsync(fd)
    finally:os.close(fd)
def put(p,x):save(p,encode(x))
def private(p):
    st=p.lstat()
    ok(p.resolve()==p and stat.S_ISDIR(st.st_mode) and st.st_uid==os.getuid() and stat.S_IMODE(st.st_mode)==0o700)
    return [st.st_dev,st.st_ino]
def smi(query):
    return subprocess.check_output(['/usr/bin/nvidia-smi','--query-'+query,'--format=csv,noheader,nounits'],text=True).splitlines()
def released():
    for s in M.SEEDS:
        ok(all((SUB/'done'/('%d_t%02d'%(s,i))).is_file() for i in range(96)))
        rec=SUB/'done'/('total_%s'%s)
        p=Path(rec.read_text().split()[1])
        ok(p.parent.parent==SUB/'sessions' and p.name=='TOTAL_%s.json'%s)
        t=json.loads(checked(p,T['totals'][str(s)]))
        ok(t['seed']==s and t['exit']==0 and not t['bad'] and not t['files_that_differ'])
    log=checked(SUB/'job.log',T['joblog']).decode()
    ok((SUB/'FINISHED_288').is_file() and 'JOB_END lanes rc 0 0 shards done 288 of 288 seeds read again 3 of 3' in log.splitlines()[-1])
    for s in M.SEEDS:ok(' SEED_TOTAL %s rc=0 '%s in log)
    gpu=smi('gpu=uuid,name,memory.free')
    ok(len(gpu)==2 and all(line.startswith(u+', NVIDIA GeForce RTX 4090, ') and int(line.split(', ')[2])>=4000 for line,u in zip(gpu,M.DEVICES,strict=True)))
    ok(not smi('compute-apps=gpu_uuid,pid'))
    return gpu
def spawn(s,lane):
    name='%d.%d'%(s,lane);work=out/name;work.mkdir()
    dev='' if lane==2 else M.DEVICES[lane]
    env=dict(PATH='/usr/bin:/bin',HOME=str(work),LANG='C.UTF-8',CUDA_VISIBLE_DEVICES=dev,
             OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',
             N0_MAIN_ENTRY=str(CODE/'entry'),N0_SOURCES=str(SOURCES),MPLBACKEND='Agg')
    for key in ('TMPDIR','XDG_CACHE_HOME','XDG_CONFIG_HOME','TORCH_HOME','CUDA_CACHE_PATH','MPLCONFIGDIR'):
        env[key]=str(work)
    if domain=='B2':env['CL1148_SET']='full_v1'
    args=[PY,'-I','-B','-X','pycache_prefix='+str(work/'unused'),str(CODE/'boot.py'),domain,mh,th,str(s),str(lane)]
    meta=dict(at=now(),parent=os.getpid(),cmd=sha(b'\0'.join(map(os.fsencode,args))+b'\0'),env=sha(encode(env)),card=dev,manifest=mh,ticket=th)
    rd,wr=os.pipe()
    meta['barrier']=wr
    with (work/'private.log').open('xb') as f:
        p=subprocess.Popen(args,env=env,cwd=work,stdin=subprocess.PIPE,stdout=f,stderr=subprocess.STDOUT,pass_fds=(wr,))
    os.close(wr)
    p.pipe=os.fdopen(rd,'rb')
    meta.update(pid=p.pid)
    put(work/'spawn',meta)
    p.stdin.write(encode(meta)+b'\n');p.stdin.flush()
    if lane==2:p.stdin.close()
    return p,work
def group(s,lanes):
    active=[];good=True
    try:
        for lane in lanes:active.append(spawn(s,lane))
        if lanes==[0,1]:
            from barrier22 import coordinate
            coordinate(sys.modules[__name__],active)
    except BaseException:
        if not (out/'STOP').exists():put(out/'STOP',dict(at=now(),reason='barrier or worker hold'))
        raise
    finally:
        for p,_ in active:
            p.stdin.close()
            p.pipe.close()
        while active:
            for p,w in active[:]:
                rc=p.poll()
                if rc is None:continue
                done=w/'result'
                r=dict(pid=p.pid,at=now(),rc=rc,result=sha(done.read_bytes()) if done.is_file() else None)
                good=good and rc==0 and bool(r['result'])
                put(w/'exit',r);active.remove((p,w))
                if not good and not (out/'STOP').exists():put(out/'STOP',r)
            if active:time.sleep(1)
    ok(good)
def supervise():
    ok(time.time()<=T['deadline'] and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    import admit22 as link
    a=root/'issue/arguments'
    ok(a.read_text().splitlines()==[str(os.getppid()),domain,T['id'],mh,th])
    ok(not (a.parent/'rc').exists())
    bound=link.outer(root,T,th)
    ok(link.raw(a.parent/'cmd').split()[0].decode()==bound['cmdsha'])
    ok(sha(Path('/proc/%d/cmdline'%os.getppid()).read_bytes())==bound['cmdsha'])
    ok({x.name for x in root.iterdir()}=={'admit','issue','reservation','binding','package','site',ticket.name})
    if T['split']:ok(not any(roots[0].iterdir()))
    gpu=released()
    link.checkfree(T,True)
    import full60
    full60.capacity(T,0,False)
    full60.R.mkdir(0o700)
    full60.domain()
    out.mkdir()
    put(out/'start',dict(at=now(),ticket=th,roots=T['roots'],manifest=mh,seeds=wave,pid=os.getpid(),gpu=gpu,
                         cmd=sha(Path('/proc/self/cmdline').read_bytes()),interpreter=sys.executable,
                         outer=bound['cmdsha'],registry=T['registry'],route=T['route']))
    s=wave[0]
    released();link.checkfree(T,True)
    group(s,[0,1])
    link.checkfree(T,False)
    group(s,[2])
    link.checkfree(T,False)
    ok(not any(os.path.lexists(out/k) for k in ['STOP','YIELD']))
    receipts={p.parent.name:sha(p.read_bytes()) for p in out.glob('*/exit')}
    ok(set(receipts)=={'%d.%d'%(s,j) for j in range(3)})
    put(out/'complete',dict(seeds=wave,roots=T['roots'],manifest=mh,ticket=th,at=now(),
                            receipts=receipts,route=T['route'],assignment=T['assignment']))
def main():
    global M,domain,mh,th,T,root,roots,wave,ticket,out,SOURCES
    os.umask(0o077)
    ok(sys.executable==PY and sys.flags.isolated and sys.dont_write_bytecode and __debug__ and sys.version_info[:2]==(3,10))
    ok(socket.gethostname()=='newslab-118-server' and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
    ok(len(sys.argv) in (4,6))
    mode,mh,th=sys.argv[1:4]
    ok(mode in ('PLAN','B1'))
    domain='B1'
    root=CODE.parent
    ok(root.parent==VOL and root.name=='DT-B1-CL1322-08-a01')
    ok(CODE==root/'package' and str(CODE/'boot.py')==sys.argv[0])
    manifest=json.loads(checked(CODE/'MANIFEST.B1',mh))
    for name,h in manifest.items():checked(CODE/name,h)
    ok({p.relative_to(CODE).as_posix() for p in CODE.rglob('*') if not p.is_dir()}==set(manifest)|{'MANIFEST.B1'})
    SOURCES=HOME/'dense_n1zero118_20261213/sources'
    for name,h in json.loads((CODE/'sources.json').read_bytes()).items():checked(SOURCES/name,h)
    sys.path.insert(0,str(CODE))
    from cl1306_keyan10.dense import b12
    import admit22 as link
    M=b12
    private(root)
    if mode=='PLAN':
        ok(len(sys.argv)==4)
        return link.prepare(sys.modules[__name__],20261007 if root.name==link.ident(20261007) else 20261008,th)
    ticket=root/(link.pin(th)+'.json')
    T=link.doc(ticket,th)
    wave=tuple(T['wave'])
    roots=link.issued_roots(T['seed'],T['split'])
    link.verify(sys.modules[__name__])
    out=root/'all'
    if len(sys.argv)==4:
        supervise()
    else:
        s,lane=map(int,sys.argv[4:])
        ok(s in wave and lane in ((0,1,2) if domain=='B1' else (0,2)))
        work=out/('%d.%d'%(s,lane))
        meta=json.loads(sys.stdin.buffer.readline(16384))
        ok(meta==json.loads((work/'spawn').read_bytes()) and Path.cwd()==work)
        ok((meta['parent'],meta['pid'])==(os.getppid(),os.getpid()))
        ok(meta['cmd']==sha(Path('/proc/self/cmdline').read_bytes()) and meta['ticket']==th)
        ok(meta['parent']==json.loads((out/'start').read_bytes())['pid'])
        put(work/'entered',dict(at=now(),meta=meta))
        from control import run
        run(sys.modules[__name__],s,lane,meta)
if __name__=='__main__':main()
