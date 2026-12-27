"""Single authenticated 241 stream. Called only after independent scheduling and verification of installed pins."""
import os,sys,stat,hashlib,json,socket,subprocess,ctypes,datetime,re
from pathlib import Path
from types import SimpleNamespace as NS
W=Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
SITE=W/'q6_cl1330_a01'
OUT=SITE/'outer'
AC=SITE/'ac2'
ENV=Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128')
PY=ENV/'bin/python'
CFG=W/'cfg/label_real.json'
PKG=SITE/'reader_resume30/lib/python3.10/site-packages/custody30'
OLD_PEER=SITE/'reader_env/lib/python3.10/site-packages/custody30/peer.json'
MAP=SITE/'continuation30.json'
APPROVAL='88d7bd6f24161380b26907b984fe86cde62211c5bfaff4f0e7c113a80e6da298'
AMENDMENT='ee0f964aae52cda813870e15202c57a4bf5be4adb36ba6f52ebb7dd14b0f9fd7'
ORDER_SHA='b4f01640b1f0df690fb9bc8aff05b981208b48b7d67bade0a51c845556679c11'
PEER_SHA='03cbde44c318a0585ececc36309e58900d27bd6399eba1bc8949a6c9087cd436'
START_SHA='7bf7bd3a511c2a28b12da748003f5368914811882cd90d36202318e4236829e5'
EV=str(W/'formal_launch/20261220T144254')
MF=SITE/'ac2.tsv'
MOUNT=OUT/'mount30.json'
H=lambda x:hashlib.sha256(x).hexdigest()
def need(x):
    if not x:raise RuntimeError('held')
def ns():
    return [os.readlink('/proc/self/ns/'+k) for k in ('user','mnt','net')]
def private(old):
    need(len(old)==3 and all(i!=j for i,j in zip(ns(),old)))
    need(not any(' shared:' in row or ' master:' in row for row in Path('/proc/self/mountinfo').read_text().splitlines()))
def freeze(path):
    # Bind only in an ephemeral private mount namespace. Retain all existing restriction flags.
    path=Path(path)
    need(path.is_absolute() and path.resolve(strict=True)==path)
    v=os.statvfs(path)
    opts=1
    for n,bit in [('NOSUID',2),('NODEV',4),('NOEXEC',8),('NOATIME',1024),('NODIRATIME',2048),('RELATIME',2097152)]:
        if v.f_flag & getattr(os,'ST_'+n,0):opts|=bit
    lib=ctypes.CDLL(None,use_errno=True)
    bind=lib.mount
    bind.argtypes=[ctypes.c_char_p,ctypes.c_char_p,ctypes.c_char_p,ctypes.c_ulong,ctypes.c_void_p]
    bind.restype=ctypes.c_int
    p=os.fsencode(path)
    need(bind(p,p,None,4096,None)==0)
    need(bind(None,p,None,4096|32|opts,None)==0)
    need(os.statvfs(path).f_flag&os.ST_RDONLY)
def actual(paths):
    m={row.split()[4]:row.split()[5].split(',') for row in Path('/proc/self/mountinfo').read_text().splitlines()}
    for k in paths:
        need('ro' in m[str(k)] and os.statvfs(k).f_flag&os.ST_RDONLY)
        need(not any(n.startswith(str(k)+'/') and 'ro' not in opts for n,opts in m.items()))
    return True
def put(path,data):
    with open(path,'xb') as f:
        need(f.write(data)==len(data))
        f.flush()
        os.fsync(f.fileno())
def environment():
    return dict(PATH=str(ENV/'bin')+':/usr/bin:/bin',HOME='/home/thsxw',LANG='C.UTF-8',
        OMP_NUM_THREADS='4',MKL_NUM_THREADS='4',OPENBLAS_NUM_THREADS='4',CUDA_VISIBLE_DEVICES='',
        PYTHONHASHSEED='0',PYTHONDONTWRITEBYTECODE='1',PYTHONNOUSERSITE='1',
        TMPDIR=str(W/'tmp'),XDG_CACHE_HOME=str(W/'tmp/xdg'),MPLCONFIGDIR=str(W/'tmp/mpl'))
def code_pins():
    # The transport checks the install index digest independently BEFORE executing this file.
    d=json.loads((SITE/'pins.json').read_bytes())
    for name,pin in d.items():
        p=SITE/name
        need(SITE in p.parents and p.resolve(strict=True)==p and H(p.read_bytes())==pin)
    for name,pin in d.items():
        if name.startswith('reader_env/'):
            p=SITE/name.replace('reader_env/','reader_resume30/',1)
            need(p.resolve(strict=True)==p and H(p.read_bytes())==pin)
    original(SITE/'OWNER_RESUME_10189.md',APPROVAL,0o400)
    original(SITE/'RESUME_10189.md',AMENDMENT,0o400)
    return d

def original(path,pin,mode=0o600):
    need(path.resolve(strict=True)==path)
    with os.fdopen(os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        z=os.fstat(f.fileno())
        need(stat.S_ISREG(z.st_mode) and z.st_nlink==1 and z.st_uid==1000090
             and stat.S_IMODE(z.st_mode)==mode and 0<z.st_size<=1048576)
        raw=f.read(z.st_size+1)
        need(len(raw)==z.st_size and os.fstat(f.fileno()).st_ctime_ns==z.st_ctime_ns and H(raw)==pin)
    return raw

def previous(offer):
    need(offer['branch']=='A')
    original(SITE/'label_ac.json',offer['config_sha'])
    original(SITE/'RELEASE',offer['release_sha'])
    original(SITE/'RELEASE.start_line',START_SHA)
    raw=original(OLD_PEER,PEER_SHA)
    peer=json.loads(raw)
    need(C(peer)==raw and peer['uid']==1000090 and peer['bundle']==A.BUNDLE)
    return peer

def unclaimed():
    for path in (Path(A.FORMAL),Path(A.FORMAL+'_launch'),Path(A.LEAF),PKG/'peer.json',MAP):
        try:path.lstat()
        except FileNotFoundError:continue
        raise RuntimeError('existing claim')

def roots(cfg):
    paths=[cfg[k] for k in ('code_r3','bound_dir','inputs_dir')]
    paths+=[cfg[k]['root'] for k in ('a1','v0L','prelabel')]+list(cfg['ledgers'].values())
    paths+=[cfg['reader'][k] for k in ('cache_dir','h5','approval_path')]
    return sorted(paths)
def readonly(cfg):
    # The parent directory protects the label mount. Never inspect the H5 here.
    r=cfg['reader']
    c=cfg['child']
    need(r['h5']=='/home/thsxw/cl999_heldout_build/h5/0.h5')
    paths=set(roots(cfg))-{r['h5'],r['approval_path']}
    paths.update((str(Path(r['h5']).parent),str(Path(r['approval_path']).parent),
        c['unitraj_root'],str(Path(c['bound_json'][0]).parent)))
    paths.update(str(Path(v[0]).parent) for v in c['seeds'].values())
    out=[]
    for k in sorted(paths,key=lambda k:(len(Path(k).parts),k)):
        q=Path(k)
        need(q.is_absolute() and str(q)==k and len(q.parts)>3 and '..' not in q.parts)
        need(all(q!=w and q not in w.parents for w in (W,W/'formal',SITE,W/'tmp')))
        if not any(Path(n) in q.parents for n in out):out.append(k)
    return out
def stamp():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')
def packet(rx,tx):
    nonce,kind,p=wire.receive(rx)
    need(kind=='schedule' and re.fullmatch('[a-f0-9]{32}',nonce))
    need(set(p)==set('branch mount_sha review_sha role_key counter_key valid_until ram_bytes gpu_mib evo_bytes home_bytes cpu_min effective_home effective_evo'.split()))
    for k in ('mount_sha','review_sha','role_key','counter_key'):X.digest(p[k])
    need(p['role_key']!=p['counter_key'] and p['branch'] in ('A','C') and p['mount_sha']==H(MOUNT.read_bytes()))
    for k in 'ram_bytes gpu_mib evo_bytes home_bytes cpu_min effective_home effective_evo'.split():
        need(type(p[k]) is int and 0<p[k]<2**63)
    need(p['ram_bytes']>=24*2**30 and p['gpu_mib']>=8192 and p['evo_bytes']>=70000000000)
    need(p['effective_home']>=p['home_bytes'] and p['effective_evo']>=p['evo_bytes'])
    need(datetime.datetime.fromisoformat(p['valid_until'])>datetime.datetime.now().astimezone())
    wire.write(tx,[nonce,kind,[H(C(p))]])
    return p

def make_order(d,offer,ev,raw,manifest,schedule):
    need(set(d)==set('order before start signatures accepted admission continuation'.split()))
    peer=previous(offer)
    need(ev==EV and H(C(d['order']))==ORDER_SHA and H(d['start'].encode())==START_SHA)
    need(schedule['role_key']==peer['owner'] and schedule['counter_key']!=peer['counter'])
    need(C(d['continuation'])==C(dict(approval_sha=APPROVAL,order_sha=ORDER_SHA,old_peer_sha=PEER_SHA,
         old_counter_key=peer['counter'],counter_key=schedule['counter_key'],schedule_sha=H(C(schedule)))))
    o=d['order']
    for k in ('identity','run','plan'):X.digest(o[k])
    branch=offer['branch']
    before=bytes.fromhex(d['before'])
    pins=A.approval((SITE/'OWNER.txt').read_bytes(),(SITE/'REQUEST.txt').read_bytes(),before,manifest)
    ln=d['start']
    after=before+ln.encode()+(b'\r\n' if b'\r\n' in before else b'\n')
    scope=(A.FORMAL,A.ROOT,A.FORMAL+'_launch',A.SITE,A.CACHE)
    p=q6.Plan(o['run'],offer['release_sha'],A.ORDER,A.LEAF,A.ROOT+'/WRITE_RECEIPT.json',scope,A.EXTENDED)
    r=dict(mode='real',run_dir=A.FORMAL,run_root=A.ROOT,config=A.SITE+'/label_ac.json',
        config_sha256=offer['config_sha'],release=A.SITE+'/RELEASE',release_sha256=p.release,
        parent_sha256=pins['ho_label.py'],evidence_program_sha256=pins['ho_evidence.py'],shared_log_start_line_sha256=H(ln.encode()))
    t=NS(identity=o['identity'],independent_run=p.run,ev=ev,manifest=manifest,bundle=A.BUNDLE,branch=branch,
         original_config=raw,original_sha=H(raw),before=before,after=after,start=ln,run_fields=r,plan=p,
         signatures=tuple(bytes.fromhex(i) for i in d['signatures']))
    need(len(t.signatures)==2)
    ph=A.opening(t,pins,offer['config_sha'])
    accepted=datetime.date.fromisoformat(d['accepted']) if d['accepted'] is not None else None
    expiry=q6.deadline(accepted)
    need(datetime.date.today()<expiry)
    messages=A.intents(p,expiry.isoformat())
    keys=[station.public(schedule[k]) for k in ('role_key','counter_key')]
    need(C(o)==C(dict(quota=A.QUOTA,issuer='Research10-PC operation witness',owner=A.OWNER,request=A.REQUEST,
        bundle=t.bundle,prior=A.FIRST,start=H(ln.encode()),identity=t.identity,run=p.run,plan=ph,branch=branch,ev=ev,
        role_key=schedule['role_key'],counter_key=peer['counter'],config_sha=offer['config_sha'],
        signed_intents=list(map(H,messages)),run_fields=H(C(r)))))
    for sig,m in zip(t.signatures,messages):need(keys[0].verify(sig,m) is None)
    need(C(d['admission'])==C(dict(quota=A.QUOTA,identity=t.identity,run=p.run,first_closed=True,only_this_start=True,
           slot_exclusive=True,line=H(ln.encode()),evaluations=0,operations=0,unknown=0,other_issuances=0)))
    return t,keys,accepted

def enter(old):
    global A,X,q6,wire,station,C
    private(old)
    pins=code_pins()
    for p in (ENV,AC,OUT,CFG):freeze(p)
    actual((ENV,AC,OUT,CFG))
    raw=CFG.read_bytes()
    need(H(raw)=='fa681d7dba1b69933c48f9a70aaaa9f4ac1c6acc3bc445fed809f2ae611c0010')
    sys.path[:0]=[str(OUT),str(OUT/'site'),str(AC)]
    import authority30 as A,exchange30 as X,q6,relay30 as wire,station_resume30 as station
    from custody30.channel import C
    from observer30 import gate,Proof
    policy=json.loads(MOUNT.read_bytes())
    for f,h in policy['tools'].items():need(H(Path(f).read_bytes())==h)
    cfg=json.loads(raw)
    paths=roots(cfg)
    need(H(C(paths))==policy['origins'] and len(paths)==12)
    need(all(str(Path(k))==k and len(Path(k).parts)>3 and '..' not in Path(k).parts for k in paths))
    manifest=MF.read_bytes()
    rx,tx=sys.stdin.buffer,sys.stdout.buffer
    pipe=wire.Pipe(rx,tx)
    p=packet(rx,tx)
    # Only the immutable interpreter environment evaluates the reviewed pure projection.
    snippet="import sys;sys.path[:0]=sys.argv[1:];import station_resume30 as s;sys.stdout.buffer.write(s.project(sys.stdin.buffer.read(),(s.SITE/'ac2.tsv').read_bytes(),"+repr(p['branch'])+"))"
    cfgraw=subprocess.run([str(PY),'-IB','-c',snippet,str(OUT),str(OUT/'site'),str(AC)],input=raw,
        env=environment(),stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,check=True).stdout
    offer=dict(original_sha=A.ORIGINAL,bundle=A.BUNDLE,branch=p['branch'],config_sha=H(cfgraw),
               release_sha=H(A.release_bytes(H(cfgraw))))
    need(offer==policy['offers'][p['branch']])
    gate(p)
    previous(offer)
    unclaimed()
    ev=EV
    reply=pipe.ask('ready',dict(offer=offer,ev=ev,server_time=datetime.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M:%S %z')))
    t,keys,accepted=make_order(reply,offer,ev,raw,manifest,p)
    unclaimed()
    # Exclusive durable link to the existing ticket. No mutation of any predecessor.
    put(MAP,C(reply['continuation']))
    put(PKG/'peer.json',station.anchor(*keys))
    for folder in (SITE,PKG):
        dfd=os.open(folder,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        try:os.fsync(dfd)
        finally:os.close(dfd)
    for path in readonly(cfg):freeze(path)
    freeze(SITE)
    all_ro=[ENV,SITE,CFG,*readonly(cfg)]
    actual(all_ro)
    private(old)
    need(code_pins()==pins)
    # No namespace privileges are retained by the controller or the reader.
    from observer30 import drop
    drop()
    # station.inspect_site uses the original project() which imports numpy. Retain -I -B
    # and add only the fixed read-only original interpreter dependencies in the next exec.
    state=C(dict(reply=reply,offer=offer,ev=ev,p=p,old=old,ns=ns(),parent=os.getpid()))
    import fcntl
    need(fcntl.F_GET_SEALS==1034)
    fd=os.memfd_create('order',os.MFD_ALLOW_SEALING)
    need(os.write(fd,state)==len(state))
    fcntl.fcntl(fd,fcntl.F_ADD_SEALS,fcntl.F_SEAL_WRITE|fcntl.F_SEAL_GROW|fcntl.F_SEAL_SHRINK|fcntl.F_SEAL_SEAL)
    os.set_inheritable(fd,True)
    os.execve(PY,[str(PY),'-IB',str(OUT/'dispatch_resume30.py'),'bound',str(fd)],environment())

def bound(fd):
    global A,X,q6,wire,station,C
    import fcntl
    # Same Linux host and sealed descriptor across exec. #10190 verified both interpreters.
    cmd=getattr(fcntl,'F_GET_SEALS',1034)
    need(cmd==1034 and fcntl.fcntl(fd,cmd)==15)
    state=json.loads(os.pread(fd,1048576,0))
    os.close(fd)
    need(state['parent']==os.getpid() and ns()==state['ns'])
    private(state['old'])
    need(Path(sys.executable).samefile(PY))
    pins=code_pins()
    sys.path[:0]=[str(OUT),str(OUT/'site'),str(AC)]
    import authority30 as A,exchange30 as X,q6,relay30 as wire,station_resume30 as station
    from custody30.channel import C
    from observer30 import Proof,unprivileged
    unprivileged()
    raw=CFG.read_bytes()
    need(H(raw)==A.ORIGINAL)
    p=state['p']
    t,keys,accepted=make_order(state['reply'],state['offer'],state['ev'],raw,MF.read_bytes(),p)
    rx,tx=sys.stdin.buffer,sys.stdout.buffer
    need(original(MAP,H(C(state['reply']['continuation'])))==C(state['reply']['continuation']))
    class ReaderPathProof(Proof):
        def original_environment(self):
            env=super().original_environment()
            env['PATH']=str(SITE/'reader_resume30/bin')+':'+env['PATH']
            return env
        def authorize_single_launch(self,t,h):
            need(t is self.t and not self.used and h==self.state['offer']['config_sha'])
            self.used=True
            need(self.ev.parent==Path(A.FORMAL+'_launch') and self.ev.parent.resolve()==self.ev.parent)
            for root in (Path(A.FORMAL),self.ev.parent,W/'tmp'):
                root.mkdir(mode=0o700,exist_ok=True)
                need(root.resolve(strict=True)==root and root.stat().st_uid==os.getuid())
            self.ev.mkdir(mode=0o700)
            put(self.ev/'RUN.json',C(t.run_fields))
            put(self.ev/'CALL.txt',('caller dispatch_resume30.py '+self.o+' '+stamp()+'\n').encode())
            put(self.ev/'CLAIM',(self.anchor+'\n').encode())
            return self.current_order(t)
    proof=ReaderPathProof(t,state,keys,accepted,wire.Pipe(rx,tx),[ENV,SITE,CFG,*readonly(json.loads(raw))])
    modules={Path(n).name:h for n,h in pins.items() if n.startswith('reader_env/lib/python3.10/site-packages/custody30/')}
    need(station.once(t,proof,modules,rx,tx)==0)
    X.submit(proof.pipe,proof.b,proof.result)

def main():
    os.umask(0o077)
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(datetime.datetime.now().astimezone().utcoffset()==datetime.timedelta(hours=8))
    need(Path(__file__).resolve()==OUT/'dispatch_resume30.py' and sys.flags.isolated and sys.dont_write_bytecode)
    if len(sys.argv)==1:
        need(sys.flags.no_site)
        code_pins()
        for f,h in json.loads(MOUNT.read_bytes())['tools'].items():need(H(Path(f).read_bytes())==h)
        u='/usr/bin/unshare'
        os.execve(u,[u,'--user','--map-current-user','--mount','--propagation','private','--net','--keep-caps','--',
                '/usr/bin/python3','-IBS',__file__,'private',*ns()],dict(PATH='/usr/bin:/bin',LANG='C.UTF-8'))
    elif sys.argv[1]=='private':enter(sys.argv[2:])
    else:
        need(len(sys.argv)==3 and sys.argv[1]=='bound')
        bound(int(sys.argv[2]))

if __name__=='__main__':
    try:main()
    except BaseException as ex:
        trace=ex.__traceback__
        while trace.tb_next:trace=trace.tb_next
        print('held',type(ex).__name__,Path(trace.tb_frame.f_code.co_filename).name,trace.tb_lineno,file=sys.stderr)
        raise SystemExit(80)
