"""Load by independent SHA in the original authenticated server event handler.
No entry from stdin, command line or watched paths. Registration belongs to
the original authority, not to this module or its consumer."""
import hashlib,os,sys,json,stat,resource,time
from pathlib import Path
def need(x):
    if not x:raise ValueError('hold')
def read(p,h):
    st=p.lstat()
    need(stat.S_ISREG(st.st_mode) and st.st_uid==1000090 and st.st_nlink==1 and
         stat.S_IMODE(st.st_mode)==0o600 and p.resolve(strict=True)==p)
    b=p.read_bytes()
    need(hashlib.sha256(b).hexdigest()==h)
    return b
def register_parent(role,manifest,prepared,approved_handler_sha):
    """Physical identity only. Return to the authorized registrar for independent
    confirmation before it binds any decision. Never creates an issue or slot."""
    need(role in ('O','CPU') and os.getuid()==os.geteuid()==1000090)
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    base=Path('/home/thsxw/WF_CL1324')
    state=base/'state'
    need(state.resolve(strict=True)==state and stat.S_IMODE(state.stat().st_mode)==0o700)
    read(base/'MANIFEST.json',manifest)
    need(json.loads(read(state/'prepared.json',prepared))['manifest']==manifest)
    p=Path(sys.modules['__main__'].__file__)
    need(p==Path(sys.argv[0]) and p.is_relative_to(Path('/home/thsxw')) and not p.is_relative_to(base/'wf24'))
    read(p,approved_handler_sha)
    proc=Path('/proc/self')
    r=dict(role=role,manifest=manifest,prepared=prepared,handler=str(p),handler_sha=approved_handler_sha,
        boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip(),pid=os.getpid(),
        starttick=int((proc/'stat').read_bytes().rsplit(b')',1)[1].split()[19]),
        argv=hashlib.sha256((proc/'cmdline').read_bytes()).hexdigest(),at=time.time_ns())
    b=(json.dumps(r,sort_keys=True,separators=(',',':'))+'\n').encode()
    dst=state/(role+'.registration.json')
    with dst.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    fd=os.open(state,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
    h=hashlib.sha256(b).hexdigest()
    read(dst,h)
    return h
def dispatch(role,manifest,prepared,registration_sha,decision_sha,decision,originals):
    # The authenticated outer supplies both independent commitments as arguments.
    # Check this same persistent operator process, actual boot, argv and source.
    need(role in ('O','CPU') and os.getuid()==os.geteuid()==1000090)
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(not any(k.split('.')[0] in ('wf24','wf16') for k in sys.modules))
    base=Path('/home/thsxw/WF_CL1324')
    proc=Path('/proc/self')
    registration=read(base/'state'/(role+'.registration.json'),registration_sha)
    r=json.loads(registration)
    need(r['role']==role and r['manifest']==manifest and r['prepared']==prepared)
    need(r['boot']==Path('/proc/sys/kernel/random/boot_id').read_text().strip())
    need(r['pid']==os.getpid() and r['starttick']==int((proc/'stat').read_bytes().rsplit(b')',1)[1].split()[19]))
    need(r['argv']==hashlib.sha256((proc/'cmdline').read_bytes()).hexdigest())
    parent=Path(sys.modules['__main__'].__file__)
    need(parent.is_absolute() and parent==Path(r['handler']) and parent==Path(sys.argv[0]))
    need(parent.is_relative_to(Path('/home/thsxw')) and not parent.is_relative_to(base/'wf24'))
    read(parent,r['handler_sha'])
    need(json.loads(decision)['registration']==registration_sha)
    need(hashlib.sha256(decision).hexdigest()==decision_sha)
    tree=json.loads(read(base/'MANIFEST.json',manifest))
    for k,h in tree.items():read(base/k,h)
    sys.path.insert(0,str(base))
    from wf24.control24 import accept
    return accept(role,manifest,prepared,decision,originals,decision_sha)
