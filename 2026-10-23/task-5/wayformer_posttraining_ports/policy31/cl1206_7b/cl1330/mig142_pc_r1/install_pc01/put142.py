"""Offline candidate. No launcher, permit issuance, transmission or phase access.
The original service verifies the independent grant, code, hostname, exclusive slot
and current operating window before calling run(ticket, archive, manifest).
This entry is only for a previously absent root. No retries or cleanup.
"""
import hashlib,io,json,os,re,socket,stat,sys,time,zipfile
from pathlib import Path,PurePosixPath
ROOT=Path('/tmp3/thsxw_wf/wf1206')
PY='/home/thsxw/cl464/venv310/bin/python'
PY_SHA='03bb5d246e83c44204ef38044b062fdc46c2835881874e763c44c48b4304c490'
ZIP='e648a7b79d0c2b09f11f9c52e7b47cd99c6d4bcb95c198117c52e7177ce3cde9'
MAN='3d39728eb41c36303f3964e6fd73fc0d33d08cb1d12327733b9bb6f1840fbe7d'
PROPOSAL='7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'
def need(ok):
    if not ok:raise ValueError('142 software hold')
def H(b):return hashlib.sha256(b).hexdigest()
def pack(v):return json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def unpack(archive,manifest):
    need(H(archive)==ZIP and H(manifest)==MAN)
    rows={}
    for line in manifest.decode().splitlines():
        h,size,name,_=line.split('\t')
        p=PurePosixPath(name)
        need(str(p)==name and '..' not in p.parts and p.parts[0]=='code' and name not in rows)
        rows[name]=(int(size),h)
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        need(len(z.namelist())==len(rows)==29 and set(z.namelist())==set(rows))
        files={n:z.read(n) for n in rows}
    need({n:(len(b),H(b)) for n,b in files.items()}==rows)
    return files
def sync(p):
    fd=os.open(p,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
def put(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush();os.fsync(f.fileno())
    sync(p.parent)
    st=p.lstat()
    need(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and p.resolve(strict=True)==p)
    need(st.st_uid==os.geteuid() and stat.S_IMODE(st.st_mode)==0o600 and p.read_bytes()==b)
    return H(b)
def run(ticket,archive,manifest):
    import pwd
    need(socket.gethostname()=='arm-a100' and pwd.getpwuid(os.geteuid()).pw_name=='thsxw')
    need(sys.executable==PY and H(Path(PY).read_bytes())==PY_SHA and sys.flags.isolated and sys.dont_write_bytecode)
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='' and __debug__)
    need(set(ticket)=={'number','grant','program','archive','manifest','proposal','scope'})
    need(ticket['scope']=='WF142_SOFTWARE_ONLY' and re.fullmatch('[A-Za-z0-9_.-]{1,80}',ticket['number']))
    for k in ('program','grant'):need(re.fullmatch('[0-9a-f]{64}',ticket[k]) and ticket[k]!='0'*64)
    need((ticket['archive'],ticket['manifest'],ticket['proposal'])==(ZIP,MAN,PROPOSAL))
    files=unpack(archive,manifest)
    parent=ROOT.parent
    need(parent.resolve(strict=True)==parent and parent.stat().st_uid==os.geteuid() and os.access(parent,os.W_OK|os.X_OK))
    v=os.statvfs(parent)
    need(v.f_favail>=36 and v.f_bavail>=sum((len(b)+v.f_frsize-1)//v.f_frsize for b in files.values())+7)
    os.umask(0o077)
    ROOT.mkdir(mode=0o700)
    auth=ROOT/'authority'
    try:
        sync(parent)
        auth.mkdir(mode=0o700)
        sync(ROOT)
        r=put(auth/'install.reserved.json',pack(dict(ticket=ticket,started_ns=time.time_ns())))
        for d in ('code','code/wfledger'):
            (ROOT/d).mkdir(mode=0o700)
            sync((ROOT/d).parent)
        for name,b in files.items():put(ROOT/name,b)
        st=ROOT.stat()
        out=dict(ticket=ticket,reservation=r,host=socket.gethostname(),status='SOFTWARE_ONLY',
                 root=str(ROOT),dev=st.st_dev,ino=st.st_ino,uid=st.st_uid,files=len(files),
                 logical_bytes=sum(map(len,files.values())),completed_ns=time.time_ns())
        done=put(auth/'install.done.json',pack(out))
        return dict(out,done=done)
    except BaseException:
        if auth.is_dir() and not auth.is_symlink():
            put(auth/'install.stop.json',pack(dict(ticket=ticket,at=time.time_ns())))
        raise
