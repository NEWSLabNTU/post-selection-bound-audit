from pathlib import Path
import os, stat, socket, json, time, re
from datetime import datetime,timezone
def check(ok,msg):
    if not ok: raise RuntimeError(msg)
home=Path('/home/thsxw')
other=Path('/mnt/renegade/thsxw')
base=other
stage=other/'cl1322_nu_private'
roots=[base/'write_test']
uid=os.getuid()
def space(p):
    v=os.statvfs(p)
    return v.f_bavail*v.f_frsize
def ready():
    print(datetime.now(timezone.utc).isoformat(),'available',space(home),space(other),flush=True)
    check(socket.gethostname()=='newslab-118-server','host')
    for p,d in [(home,'/dev/nvme0n1p2'),(other,'/dev/nvme1n1p1')]:
        check(p.resolve()==p and p.stat().st_dev==os.stat(d).st_rdev and p.stat().st_uid==uid,'mount')
    check(base.resolve()==base and base.stat().st_uid==uid ,'parents')
def walk(p,dev):
    check(not re.search('heldout|label|truth|sealed|confirmation|judgement|真值|封存',p.name,re.I),'restricted')
    s=p.lstat()
    check(s.st_uid==uid and s.st_dev==dev and (stat.S_ISDIR(s.st_mode) or
           (stat.S_ISREG(s.st_mode) and s.st_nlink==1)) and not p.is_mount(),'ownership/link/mount')
    yield p,s
    if stat.S_ISDIR(s.st_mode):
        fd=os.open(p,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_NOATIME)
        try: names=sorted(os.listdir(fd))
        finally: os.close(fd)
        for child in (p/n for n in names):
            yield from walk(child,dev)
def inspect(roots):
    ids=set()
    for root in roots:
        items=list(walk(root,other.stat().st_dev))
        print(root.name,len(items),sum(s.st_blocks*512 for p,s in items),max(s.st_mtime for p,s in items),
              'dirs',len([p for p,s in items if stat.S_ISDIR(s.st_mode)]),flush=True)
        ids.update((s.st_dev,s.st_ino) for p,s in items)
    blocked=[]
    for proc in Path('/proc').glob('[0-9]*'):
        try:
            if proc.stat().st_uid!=uid or int(proc.name)==os.getpid(): continue
            cmd=(proc/'cmdline').read_bytes()
            check(not any(str(r).encode() in cmd or r.name.encode() in cmd for r in roots),'cmd dependency')
            for fd in [proc/'cwd',proc/'exe',*list((proc/'fd').iterdir())]:
                try: s=fd.stat()
                except FileNotFoundError: continue
                check((s.st_dev,s.st_ino) not in ids,'open file')
            with (proc/'maps').open('rb') as f:
                for line in f:
                    check(not any(str(r).encode() in line for r in roots),'mapped')
        except PermissionError:
            try:
                fields=dict(line.split(':',1) for line in (proc/'status').read_text().splitlines() if ':' in line)
                info={k:fields[k].strip() for k in ('Name','State','Uid','PPid','Threads')}
                blocked.append((proc.name,info))
            except (FileNotFoundError,ProcessLookupError): continue
        except (FileNotFoundError,ProcessLookupError): continue
    print('limited',blocked,flush=True)
    ancestors=set()
    parent=os.getppid()
    while parent>1:
        ancestor=Path('/proc',str(parent))
        if ancestor.stat().st_uid!=uid: break
        ancestors.add(str(parent))
        parent=int((ancestor/'stat').read_text().rsplit(')',1)[1].split()[1])
    for pid,inf in blocked:
        if inf['State'].startswith('Z'): continue
        if inf['Name']=='sshd' and pid in ancestors:
            print('current SSH ancestor',pid)
            continue
        if inf['Name']=='(sd-pam)':
            manager=Path('/proc',inf['PPid'])
            if manager.stat().st_uid==uid and (manager/'comm').read_text().strip()=='systemd':
                print('systemd user PAM helper',pid)
                continue
        raise RuntimeError('uncertain process '+pid)
    print('own processes clear',flush=True)
    return True
import hashlib
import shutil
os.umask(0o077)
def stamp(s):
    return [s.st_dev,s.st_ino,s.st_mode,s.st_uid,s.st_gid,s.st_size,s.st_nlink,s.st_mtime_ns,s.st_ctime_ns,s.st_atime_ns,s.st_blocks]
def filehash(p):
    h=hashlib.sha256()
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NOATIME),'rb') as f:
        for b in iter(lambda:f.read(2**20),b''): h.update(b)
    return h.hexdigest()
import subprocess,sys
M=Path('/home/thsxw/labdrive_home')
D=M/'CL1313_private.ZJKolBez'
def need(ok):
    if not ok:raise ValueError('HOLD')
def col(k):return subprocess.check_output(['/usr/bin/findmnt','-rn','-M',str(M),'-o',k]).rstrip(b'\n')
def site():
    need(os.getuid()==os.geteuid()==1000090)
    need(hashlib.sha256(col('SOURCE')).hexdigest()=='584ff93215d598bd3f4c3893e25355c9f6a7de929b6522ad620f37fba7aa5097')
    need(col('FSTYPE')==b'fuse.sshfs' and col('TARGET')==os.fsencode(M))
    opts=col('OPTIONS').split(b',')
    need(b'rw' in opts and b'allow_other' not in opts)
    for p in (M,D):
        need(p.resolve(strict=True)==p and p.is_dir() and p.stat().st_uid==os.getuid() and os.access(p,7))
    v=os.statvfs(D)
    need(v.f_bavail*v.f_frsize>=8*10**9)
    return v.f_bavail*v.f_frsize

N=D/'CL1322_mtr_cold'
groups={
'write':('cl1322_nu_private',['write_test'],'c86fff72b02b48ffa192bcee53af5e9359196932a7e5fdec7efc012b0ce353d5','306b06068d6aa2eaec9eaec241a49d4f304c94e457af9e14cdfe8ddaceaacf14'),
'ref':('cl1317_mtr_private',['cl829-reference-smoke-a','cl829-reference-smoke-b'],'2b9858b7c66e19ba93676a51fa630a948c5c6d57b0bef25faf5b560629e88221','592b05f957b90b2ac680548d4f78959bd09c249d73be5a106f46acd482eb33c8'),
'more':('cl1320_mtr_private',['cl829-smoke-118-a-supp05','cl829-smoke-118-b-supp05','cl829-reference-smoke-c-repair'],'c2aec4902c8f4f6c71617a46834b2893ccff6903462b612ff4fdedf260d1c46d','e0a588724bad3482c56405d8e234cbcb69180d643794cd71444bcf26899ed61d')}
def private(p):
    check(p.resolve(strict=True)==p and p.is_dir() and p.stat().st_uid==uid and p.stat().st_dev==M.stat().st_dev and os.access(p,7),'private mount')
def readback(p):
    check(p.resolve(strict=True)==p and p.stat().st_uid==uid and p.stat().st_dev==M.stat().st_dev and stat.S_ISREG(p.stat().st_mode) and p.stat().st_nlink==1,'NAS file')
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):h.update(b)
    return h.hexdigest()
def save(p,raw):
    with p.open('xb') as out:
        out.write(raw)
        out.flush()
        os.fsync(out.fileno())
    digest=hashlib.sha256(raw).hexdigest()
    check(readback(p)==digest,'manifest readback')
    print(p,digest,flush=True)
    return digest
def inventory(g):
    key,names,mh,rh=groups[g]
    src=other/key
    check(src.resolve(strict=True)==src and stat.S_IMODE(src.stat().st_mode)==0o700 and src.stat().st_uid==uid and src.stat().st_dev==other.stat().st_dev,'source')
    controls={}
    for n,h in [('mapping.json',mh),('release.json',rh)]:
        p=src/n
        check(p.resolve(strict=True)==p and p.stat().st_uid==uid and p.stat().st_nlink==1 and stat.S_ISREG(p.stat().st_mode) and filehash(p)==h,'control')
        controls[n]=p.read_bytes()
        check(hashlib.sha256(controls[n]).hexdigest()==h,'pin')
    orig=home/('mtr_eval_118_20261212' if g=='write' else 'mtr_formal_118/smoke_v1/runs')
    roots=[src/n for n in names]
    inspect(roots)
    rows=json.loads(controls['mapping.json'])['entries']
    expected={Path(x['destination']):x for x in rows}
    items={p:stamp(t) for root in roots for p,t in walk(root,other.stat().st_dev)}
    check(len(expected)==len(rows) and set(items)==set(expected),'scope')
    for p,t in items.items():
        x=expected[p]
        check(orig/p.relative_to(src)==Path(x['source']) and not os.listxattr(p),'original binding')
        check(all(t[i]==x['stat'][i] for i in (2,3,4,6,7)),'metadata')
        if x['sha256'] is not None:
            check(stat.S_ISREG(t[2]) and t[5]==x['stat'][5] and filehash(p)==x['sha256'],'source SHA')
        else: check(stat.S_ISDIR(t[2]),'type')
    print('source verified',key,len(items),sum(t[-1]*512 for t in items.values()),flush=True)
    return src,roots,controls,items,expected

def archive(g):
    ready()
    print('NAS free',site(),flush=True)
    src,roots,controls,items,expected=inventory(g)
    if g=='write': N.mkdir(mode=0o700)
    private(N)
    dst=N/src.name
    dst.mkdir(mode=0o700)
    private(dst)
    for n,raw in controls.items():save(dst/n,raw)
    for p,t in items.items():
        d=dst/p.relative_to(src)
        if stat.S_ISDIR(t[2]):
            d.mkdir(mode=0o700)
            private(d)
        else:
            with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NOATIME),'rb') as f,d.open('xb') as out:
                shutil.copyfileobj(f,out,2**20)
                out.flush()
                os.fsync(out.fileno())
            check(d.stat().st_size==t[5],'size')
    manifest=dict(intermediate=str(src),archive=str(dst),fields='dev ino mode uid gid size nlink mtime_ns ctime_ns atime_ns blocks512',
        entries=[dict(original=expected[p]['source'],intermediate=str(p),archive=str(dst/p.relative_to(src)),metadata=t,sha256=expected[p]['sha256']) for p,t in items.items()],
        restore='Check pinned mapping, release and manifest. Use only vacant destinations. Copy from archive to mapped intermediate or original paths. Verify every SHA256 and size. Apply numeric uid/gid, mode and atime/mtime ns from metadata (original stat in mapping.json for original paths), directories last in reverse order. Recheck. Reference C-repair needs reference A in cl1317_mtr_private. Compare reference A and B together. Supplement05 B needs supplement05 A. Restore parents first.')
    mp=dst/'restore.json'
    mh=save(mp,json.dumps(manifest,sort_keys=True,indent=1).encode())
    site()
    private(dst)
    check(json.loads(mp.read_bytes())==manifest,'restore readback')
    count=0
    for x in manifest['entries']:
        p=Path(x['intermediate'])
        d=Path(x['archive'])
        check(src/d.relative_to(dst)==p and x['original']==expected[p]['source'],'inverse')
        if x['sha256'] is None: private(d)
        else:
            check(readback(d)==expected[p]['sha256'] and d.stat().st_size==x['metadata'][5],'readback')
            count+=1
    print('readback verified',count,flush=True)
    site()
    private(dst)
    check(readback(mp)==mh and inventory(g)==(src,roots,controls,items,expected),'drift')
    ready()
    for p,t in reversed(list(items.items())):
        check(p.resolve(strict=True)==p and any(p==r or r in p.parents for r in roots),'path')
        if stat.S_ISDIR(t[2]):
            check(stamp(p.lstat())[:5]==t[:5],'directory')
            p.rmdir()
        else:
            check(stamp(p.lstat())==t,'file')
            p.unlink()
    fd=os.open(src,os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
    check(all(not os.path.lexists(r) for r in roots),'release')
    ready()
    save(dst/'nas_receipt.json',json.dumps(dict(restore_sha256=mh,verified=count,released=[str(r) for r in roots],allocated=sum(t[-1]*512 for t in items.values()),free=[space(home),space(other)],utc=datetime.now(timezone.utc).isoformat()),sort_keys=True).encode())
    print('DONE',g,flush=True)
archive('ref')
archive('more')