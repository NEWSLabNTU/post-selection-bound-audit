from pathlib import Path
import os, stat, socket, json, time, re
from datetime import datetime,timezone
def check(ok,msg):
    if not ok: raise RuntimeError(msg)
home=Path('/home/thsxw')
other=Path('/mnt/renegade/thsxw')
base=home/'mtr_formal_118/smoke_v1/runs'
stage=other/'cl1320_mtr_private'
roots=[base/n for n in ('cl829-smoke-118-a-supp05','cl829-smoke-118-b-supp05','cl829-reference-smoke-c-repair')]
b1=home/'dense_B1_cl1306/all'
uid=os.getuid()
def space(p):
    v=os.statvfs(p)
    return v.f_bavail*v.f_frsize
def ready():
    print(datetime.now(timezone.utc).isoformat(),'available',space(home),space(other),flush=True)
    check(socket.gethostname()=='newslab-118-server','host')
    for p,d in [(home,'/dev/nvme0n1p2'),(other,'/dev/nvme1n1p1')]:
        check(p.resolve()==p and p.stat().st_dev==os.stat(d).st_rdev and p.stat().st_uid==uid,'mount')
    check(base.resolve()==base and base.stat().st_uid==uid and b1.resolve()==b1,'parents')
    check(not any(os.path.lexists(b1/k) for k in ('STOP','YIELD','complete','exit','20261008.0/spawn','20261008.1/spawn')),'08 or stop')
    check(any((b1/k/'actual').is_file() and not (b1/k/'exit').exists() for k in ('20261007.0','20261007.1')),'07 not active')
    print('07 active; 08 no spawn; no STOP or YIELD')
def walk(p,dev):
    check(not re.search('truth|sealed|confirmation|judgement|真值|封存',p.name,re.I),'restricted')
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
        items=list(walk(root,home.stat().st_dev))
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
def budget():
    ready()
    # Credit only the 06 and 07 outputs at 22:20:01 cl1320_cold01.
    margin=[space(home)+4459601920+4488986624+1576849408+1553473536-57357765632,
            space(other)+5188554752+5159190528+1666215936+1587142656-46555235840]
    print('conservative full-budget margins',margin,'entry margins',[x+512000000 for x in margin],flush=True)
    return margin
def fsync_dir(p):
    fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try: os.fsync(fd)
    finally: os.close(fd)
def stamp(s):
    return [s.st_dev,s.st_ino,s.st_mode,s.st_uid,s.st_gid,s.st_size,s.st_nlink,s.st_mtime_ns,s.st_ctime_ns,s.st_atime_ns,s.st_blocks]
def filehash(p):
    h=hashlib.sha256()
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NOATIME),'rb') as f:
        for b in iter(lambda:f.read(2**20),b''): h.update(b)
    return h.hexdigest()
def snapshot():
    rows=[]
    for root in roots:
        for p,s in walk(root,home.stat().st_dev):
            check(not os.listxattr(p) and s.st_gid==os.getgid(),'unexpected attributes')
            rows.append(dict(source=str(p),destination=str(stage/p.relative_to(base)),stat=stamp(s),xattrs={},
                             sha256=filehash(p) if stat.S_ISREG(s.st_mode) else None))
            check(stamp(p.lstat())==stamp(s),'source modified')
    check(len(rows)==51 and sum(row['stat'][-1]*512 for row in rows)==2616152064,'changed units')
    return rows
def verify(rows):
    check(stage.resolve()==stage and stage.stat().st_uid==uid and stat.S_IMODE(stage.stat().st_mode)==0o700,'private')
    actual={str(p):s for r in roots for p,s in walk(stage/r.name,other.stat().st_dev)}
    check(set(actual)=={r['destination'] for r in rows},'copy tree')
    for row in rows:
        dst=Path(row['destination'])
        s=actual[str(dst)]
        for i in (2,3,4,6,7,9):
            check(stamp(s)[i]==row['stat'][i],'attribute '+str(i))
        check(not os.listxattr(dst),'xattr mismatch')
        if row['sha256'] is not None:
            check(s.st_size==row['stat'][5] and filehash(dst)==row['sha256'],'copy SHA')
    print('VERIFIED 51 entries file digests and metadata',sum(x['sha256'] is not None for x in rows),flush=True)
def put(path,obj):
    content=json.dumps(obj,sort_keys=True,indent=1).encode()
    with path.open('xb') as f:
        f.write(content)
        f.flush()
        os.fsync(f.fileno())
    fsync_dir(path.parent)
    check(path.read_bytes()==content,'manifest readback')
    print(path,hashlib.sha256(content).hexdigest(),flush=True)

m=budget()
check(-2616152064<m[0]<-1831243776 and m[1]>2616152064+16777216,'insufficient or unnecessary')
check(not os.path.lexists(stage),'target exists')
inspect(roots)
rows=snapshot()
stage.mkdir(mode=0o700)
fsync_dir(other)
for row in rows:
    p=Path(row['source'])
    d=Path(row['destination'])
    if row['sha256'] is None:
        d.mkdir(mode=0o700)
    else:
        with os.fdopen(os.open(p,os.O_NOFOLLOW|os.O_NOATIME|os.O_RDONLY),'rb') as src, d.open('xb') as out:
            shutil.copyfileobj(src,out,2**20)
            out.flush()
            os.fsync(out.fileno())
for row in reversed(rows):
    d=Path(row['destination'])
    s=row['stat']
    os.chmod(d,stat.S_IMODE(s[2]))
    os.utime(d,ns=(s[9],s[7]))
    fsync_dir(d) if row['sha256'] is None else None
verify(rows)
check(snapshot()==rows,'source drift')
put(stage/'mapping.json',dict(fields='dev ino mode uid gid size nlink mtime_ns ctime_ns atime_ns blocks512',entries=rows,
    restore='After checking hashes and absence of conflicting destinations, recreate each original tree from the mapped private directory with cp -a, then verify all SHA256 and portable attributes before historical replay.'))
print('copy only; sources intact')
budget()