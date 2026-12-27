"""Receive one reviewed plaintext deployment. No worker, ticket or attempt."""
import os,sys,hashlib,json,socket,stat,importlib.metadata as md
from pathlib import Path as P
def need(ok):
    if not ok: raise ValueError('placement hold')
def sha(b):return hashlib.sha256(b).hexdigest()
def directory(p):
    st=p.lstat()
    need(stat.S_ISDIR(st.st_mode) and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o700)
    fd=os.open(p,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
def get(p,h):
    need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_uid==1000090 and p.stat().st_nlink==1)
    data=p.read_bytes()
    need(sha(data)==h)
    return data
need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
need(sys.flags.isolated and sys.flags.dont_write_bytecode and sys.flags.no_site and not sys.flags.optimize)
root=P('/home/thsxw/cl788/wf1302b')
out=root.with_name('wf1302b_exit')
old=root.with_name('wf1206')/'code'
for d in root.parents:
    st=d.lstat()
    need(stat.S_ISDIR(st.st_mode) and st.st_uid in (0,1000090) and not st.st_mode&0o022)
need(not os.path.lexists(root) and not os.path.lexists(out))
raw=sys.stdin.buffer.read()
need(sha(raw)==sys.argv[1])
header,raw=raw.split(b'\n',1)
cfg=json.loads(header)
files={}
for name,h in cfg['old'].items():
    files['code/'+name]=get(old/name,h)
need(len(files)==41)
sup='code/cl449/supervisor.py'
source=files[sup].splitlines(keepends=True)
pieces=[]
for a,b,n in cfg['patch']:
    if n:
        pieces.append(raw[:n])
        raw=raw[n:]
    else:pieces.extend(source[a:b])
files[sup]=b''.join(pieces)
for name,size in cfg['plain']:
    need(name not in files)
    files[name],raw=raw[:size],raw[size:]
need(not raw and files.keys()==cfg['final'].keys())
for name,data in files.items():
    need(all(x not in ('','.','..') for x in name.split('/')) and name.split('/')[0]!='runs')
    need(sha(data)==cfg['final'][name])
s=json.loads(files['sign.json'])
exe,ver,h=s['python']
need(exe==sys.executable and ver==sys.version and sha(P(exe).resolve(strict=True).read_bytes())==h)
lib=P(exe).parent.parent/'lib/python3.10/site-packages'
pkgs=[]
for dist in sorted(md.distributions(path=[str(lib)]),key=lambda x:str(x._path)):
    need(dist._path.resolve().is_relative_to(P(exe).parent.parent))
    r=dist._path/'RECORD'
    pkgs.append([dist.metadata['Name'],dist.version,sha(r.read_bytes()) if r.is_file() else None])
need(pkgs==s['packages'])
print('SOURCE_RUNTIME',len(pkgs),len(files),sha(header),flush=True)
os.umask(0o077)
dirs={root,out,root/'runs'}
for name in files:
    for d in (root/name).parents:
        if d==root:break
        dirs.add(d)
for d in sorted(dirs,key=lambda p:(len(p.parts),str(p))):
    d.mkdir(mode=0o700)
    directory(d)
for name,data in sorted(files.items()):
    p=root/name
    with p.open('xb') as f:
        need(f.write(data)==len(data))
        os.fchmod(f.fileno(),0o400)
        f.flush()
        os.fsync(f.fileno())
for d in sorted(dirs,key=lambda p:-len(p.parts)):directory(d)
fd=os.open(root.parent,os.O_RDONLY|os.O_DIRECTORY)
try:os.fsync(fd)
finally:os.close(fd)
for name,h in sorted(cfg['final'].items()):
    p=root/name
    need(get(p,h)==files[name] and stat.S_IMODE(p.stat().st_mode)==0o400)
    print('READBACK',name,h,sha(files[name]))
print('PLACED',len(files),sha(header),'NO_TICKET_NO_RUN')
