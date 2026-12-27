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
    env=dict(PATH='/usr/bin:/bin',HOME=str(HOME),LANG='C.UTF-8',CUDA_VISIBLE_DEVICES=dev,
             OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',
             N0_MAIN_ENTRY=str(CODE/'entry'),N0_SOURCES=str(SOURCES),MPLBACKEND='Agg')
    for key in ('TMPDIR','XDG_CACHE_HOME','XDG_CONFIG_HOME','TORCH_HOME','CUDA_CACHE_PATH','MPLCONFIGDIR'):
        env[key]=str(work)
    if domain=='B2':env['CL1148_SET']='full_v1'
    args=[PY,'-I','-B','-X','pycache_prefix='+str(work/'unused'),str(CODE/'boot.py'),domain,mh,th,str(s),str(lane)]
    meta=dict(at=now(),parent=os.getpid(),cmd=sha(b'\0'.join(map(os.fsencode,args))+b'\0'),env=sha(encode(env)),card=dev,manifest=mh,ticket=th)
    with (work/'private.log').open('xb') as f:
        p=subprocess.Popen(args,env=env,cwd=work,stdin=subprocess.PIPE,stdout=f,stderr=subprocess.STDOUT)
    meta.update(pid=p.pid)
    put(work/'spawn',meta)
    p.stdin.write(encode(meta));p.stdin.close()
    return p,work
def group(s,lanes):
    active=[];good=True
    try:
        for lane in lanes:active.append(spawn(s,lane))
    finally:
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
    tag='final08' if wave==M.SEEDS[2:] else 'initial'
    a=root/('issue-'+tag)/'arguments'
    ok(a.read_text().splitlines()==[str(os.getppid()),domain,tag,mh,th])
    ok(not (a.parent/'rc').exists())
    gpu=released()
    if wave==M.SEEDS[2:]:
        prev=json.loads(checked(root/'first'/'complete',T['previous']))
        ok(prev['seeds']==list(M.SEEDS[:2]) and prev['roots']==T['roots'] and prev['manifest']==mh)
        ok({p.name for p in root.iterdir() if p.is_dir()}=={'package','first','issue-initial','issue-final08'})
        ok((root/'issue-initial/rc').read_text().strip()=='0')
        ok(len(prev['receipts'])==6 and all(sha((root/'first'/k/'exit').read_bytes())==h for k,h in prev['receipts'].items()))
    else:
        ok(all(set(x.name for x in p.iterdir())==({'package',ticket.name,'issue-initial'} if p==root else set()) for p in roots))
    for i,p in enumerate(roots):
        v=os.statvfs(p);free=min(v.f_bavail*v.f_frsize,T['quota'][i])
        if domain=='B2':
            ok(T['floor'][i]>=15_000_000_000 and free>=max(20_000_000_000,T['floor'][i]+646234890+250000000))
        else:
            r=T['budgets'][i]
            ok(free>=T['used'][i]+T['floor'][i]+r['scratch']+r['manifests'])
        ok(T['inode_floor'][i]>0 and v.f_favail>=T['inode_floor'][i]+(len(wave)*5858 if domain=='B1' else 3))
    check_space()
    out.mkdir()
    put(out/'start',dict(at=now(),ticket=th,roots=T['roots'],manifest=mh,seeds=wave,pid=os.getpid(),gpu=gpu,
                         cmd=sha(Path('/proc/self/cmdline').read_bytes()),interpreter=sys.executable))
    for s in wave:
        released();check_space()
        group(s,[0,1] if domain=='B1' else [0])
        group(s,[2])
    put(out/'complete',dict(seeds=wave,roots=T['roots'],manifest=mh,ticket=th,at=now(),
        receipts={p.parent.name:sha(p.read_bytes()) for p in out.glob('*/exit')}))
def check_space():
    for i,p in enumerate(roots):
        v=os.statvfs(p);free=v.f_bavail*v.f_frsize
        ok(v.f_frsize==T['block'][i] and free>=T['floor'][i] and v.f_favail>=T['inode_floor'][i])
        if domain=='B2':ok(free>=20_000_000_000)
def main():
    global M,domain,mh,th,T,root,roots,wave,ticket,out,SOURCES
    os.umask(0o077)
    ok(sys.executable==PY and sys.flags.isolated and sys.dont_write_bytecode and __debug__ and sys.version_info[:2]==(3,10))
    ok(socket.gethostname()=='newslab-118-server' and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
    ok(len(sys.argv) in (4,6))
    domain,mh,th=sys.argv[1:4]
    ok(domain in ('B1','B2'))
    roots=B1 if domain=='B1' else B2;root=roots[0]
    ok(CODE==root/'package' and str(CODE/'boot.py')==sys.argv[0])
    manifest=json.loads(checked(CODE/('MANIFEST.'+domain),mh))
    for name,h in manifest.items():checked(CODE/name,h)
    ok({p.relative_to(CODE).as_posix() for p in CODE.rglob('*') if not p.is_dir()}==set(manifest)|{'MANIFEST.'+domain})
    ok(re.fullmatch('[a-f0-9]{64}',th))
    ticket=root/(th+'.json');T=json.loads(checked(ticket,th))
    ok(T['id']=='DT-'+domain+'-CL1307-a01' and T['manifest']==mh and T['roots']==list(map(private,roots)))
    ok(T['owner']=='b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5')
    ok(T['request']=='ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec')
    ok(T['claims']=='1412aca1fed041ae1fe40b8029863bcf222bec63a224334782c004237e92abb0')
    for k in ('review','admission','quota_evidence','no_prior','registry'):
        ok(re.fullmatch('[a-f0-9]{64}',T[k]) and len(set(T[k]))>1)
    SOURCES=(HOME/'dense_n1zero118_20261213/sources' if domain=='B1' else HOME/'ndpnet_densetnt_dense_linux_20261202/run03')
    for name,h in json.loads((CODE/'sources.json').read_bytes()).items():checked(SOURCES/name,h)
    sys.path.insert(0,str(CODE))
    from cl1306_keyan10.dense import b12
    M=b12
    wave=tuple(T['wave'])
    ok(wave==M.SEEDS or (domain=='B1' and wave in (M.SEEDS[:2],M.SEEDS[2:])))
    out=root/('first' if wave==M.SEEDS[:2] else 'last' if wave==M.SEEDS[2:] else 'all')
    ok(domain=='B1')
    import floor08
    floor08.verify_ticket(T,roots,len(sys.argv)==4)
    if len(sys.argv)==4:
        supervise()
    else:
        s,lane=map(int,sys.argv[4:])
        ok(s in wave and lane in ((0,1,2) if domain=='B1' else (0,2)))
        work=out/('%d.%d'%(s,lane))
        meta=json.loads(sys.stdin.buffer.read())
        ok(meta==json.loads((work/'spawn').read_bytes()) and Path.cwd()==work)
        ok((meta['parent'],meta['pid'])==(os.getppid(),os.getpid()))
        ok(meta['cmd']==sha(Path('/proc/self/cmdline').read_bytes()) and meta['ticket']==th)
        ok(meta['parent']==json.loads((out/'start').read_bytes())['pid'])
        put(work/'entered',dict(at=now(),meta=meta))
        from control import run
        run(sys.modules[__name__],s,lane,meta)
if __name__=='__main__':main()
