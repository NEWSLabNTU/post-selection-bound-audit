"""Offline preparation library. Never signs, dispatches, starts, or edits a reader."""
import hashlib,json,os,re,stat,sys,time
from pathlib import Path
ORIGINAL='de46e9324348f7bb39a4c863dec31dc817d433e9e753a749228be8aaa6af1b22'
CHANGED=("bridge.py","lane.py","parent.py","site_resources.py")
LEGACY='/home/thsxw/cl1330_ndp_s5_E9-S5-125705-a01'
OLDROOT=LEGACY+'-r2'
READER='710656ec98e4f919e961687d5b7f179099fa06933a0c17a1ec05d8943b70014e'
def need(x):
    if not x:raise ValueError('S5 handover mismatch')
def token(s):
    need(type(s) is str and re.fullmatch('[a-f0-9]{64}',s))
    return s
def sha(b):return hashlib.sha256(b).hexdigest()
def pack(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode('utf8')
def unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs))
    return d
def parse(b):return json.loads(b,object_pairs_hook=unique)
def checked(p,h):
    need(p.resolve(strict=True)==p and p.is_file())
    raw=p.read_bytes()
    need(sha(raw)==token(h))
    return raw

def delta(before,after):
    need(set(before)==set(after) and len(after)==98 and after['code.json']==READER)
    need({k for k in before if before[k]!=after[k]}==set(CHANGED))
    for k,h in after.items():
        q=Path(k)
        need(not q.is_absolute() and '..' not in q.parts and q.as_posix()==k and '\\' not in k)
        token(h)

def inventory(code,digest):
    m=parse(checked(code/'FILES.json',digest))
    files=set()
    for p in code.rglob('*'):
        need(not p.is_symlink())
        if p.is_dir():continue
        need(p.is_file())
        files.add(p.relative_to(code).as_posix())
    need(set(m)|{'FILES.json'}==files and len(files)==99)
    for k,h in m.items():checked(code/k,h)
    return m

def empty(root):
    need(root.resolve(strict=True)==root)
    need({p.name for p in root.iterdir()}=={'code','admin','restricted'})
    for k in ('admin','restricted'):
        p=root/k
        need(p.resolve(strict=True)==p and not any(p.iterdir()))

def write_once(p,b):
    need(p.parent.resolve(strict=True)==p.parent)
    fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0)|getattr(os,'O_BINARY',0),0o400)
    with os.fdopen(fd,'wb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    need(checked(p,sha(b))==b and p.stat().st_nlink==1)

def publish(admin,name,raw,pin,before_commit):
    """Stage an exact externally hashed blob. No in-place write or replacement fallback."""
    import ctypes
    need(sys.platform=='linux' and admin.resolve(strict=True)==admin)
    need(sha(raw)==token(pin) and re.fullmatch('[a-zA-Z0-9_.-]+',name) and not name.startswith('.'))
    dst=admin/name
    tmp=admin/('.incoming-'+name)
    need(not os.path.lexists(dst) and not os.path.lexists(tmp))
    libc=ctypes.CDLL(None,use_errno=True)
    transfer=libc.renameat2
    transfer.argtypes=(ctypes.c_int,ctypes.c_char_p,ctypes.c_int,ctypes.c_char_p,ctypes.c_uint)
    transfer.restype=ctypes.c_int
    d=os.open(admin,os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        write_once(tmp,raw)
        os.fsync(d)
        before_commit()
        # RENAME_NOREPLACE, within one directory. Failure keeps the candidate for review.
        if transfer(d,os.fsencode(tmp.name),d,os.fsencode(name),1):
            err=ctypes.get_errno()
            raise OSError(err,os.strerror(err))
        os.fsync(d)
        need(checked(dst,pin)==raw and dst.stat().st_nlink==1 and stat.S_IMODE(dst.stat().st_mode)==0o400)
    finally:os.close(d)
    return dst

def deploy(newroot,manifest,manifest_pin,modules):
    """A separate fresh root. Copy verified bytes, never links or old attempt state."""
    import fcntl
    old=Path(OLDROOT)
    need(newroot==Path(LEGACY+'-r3') and not os.path.lexists(newroot))
    empty(Path(LEGACY))
    need(newroot.name.startswith('cl1330_ndp_s5_E9-') and sha(manifest)==token(manifest_pin))
    lock=os.open(old,os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        empty(old)
        prev=inventory(old/'code',ORIGINAL)
        new=parse(manifest)
        delta(prev,new)
        need(set(modules)==set(CHANGED) and all(sha(modules[k])==new[k] for k in CHANGED))
        fs=os.statvfs(old.parent)
        need(fs.f_bavail*fs.f_frsize>=2*2**30 and fs.f_favail>=100000)
        newroot.mkdir(mode=0o700)
        for k in ('code','admin','restricted'):(newroot/k).mkdir(mode=0o700)
        for k,h in new.items():
            file=newroot/'code'/k
            file.parent.mkdir(parents=True,mode=0o700,exist_ok=True)
            write_once(file,modules[k] if k in CHANGED else checked(old/'code'/k,h))
        write_once(newroot/'code/FILES.json',manifest)
        need(inventory(newroot/'code',manifest_pin)==new)
        empty(newroot)
        empty(old)
        empty(Path(LEGACY))
    finally:os.close(lock)
