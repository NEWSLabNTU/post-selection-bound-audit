from pathlib import Path
import os, stat, socket, json, time, re
from datetime import datetime,timezone
def check(ok,msg):
    if not ok: raise RuntimeError(msg)
home=Path('/home/thsxw')
other=Path('/mnt/renegade/thsxw')
base=home/'mtr_formal_118/smoke_v1/runs'
stage=other/'cl1317_mtr_private'
roots=[base/('cl829-reference-smoke-'+x) for x in ('a','b')]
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
    check(not any(os.path.lexists(b1/k) for k in ('STOP','YIELD','complete','exit','20261007.0/spawn','20261007.1/spawn')),'07 or stop')
    check(any((b1/k/'actual').is_file() and not (b1/k/'exit').exists() for k in ('20261006.0','20261006.1')),'06 not active')
    print('06 active; 07 no spawn; no STOP or YIELD')
def walk(p,dev):
    check(not re.search('truth|sealed|confirmation|judgement|真值|封存',p.name,re.I),'restricted')
    s=p.lstat()
    check(s.st_uid==uid and s.st_dev==dev and (stat.S_ISDIR(s.st_mode) or
           (stat.S_ISREG(s.st_mode) and s.st_nlink==1)) and not p.is_mount(),'ownership/link/mount')
    yield p,s
    if stat.S_ISDIR(s.st_mode):
        for child in sorted(p.iterdir()):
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
ready()
check(not os.path.lexists(stage),'existing')
inspect(roots)
for r in roots:
    print('metadata',r.name,[(oct(s.st_mode),s.st_gid,s.st_nlink,os.listxattr(p)) for p,s in walk(r,home.stat().st_dev)])
print('parents',oct(base.stat().st_mode),oct(other.stat().st_mode))