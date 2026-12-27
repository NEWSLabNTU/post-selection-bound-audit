from pathlib import Path
from datetime import datetime,timezone
import os,stat,socket,re,json
uid=os.getuid()
home=Path('/home/thsxw')
other=Path('/mnt/renegade/thsxw')
assert socket.gethostname()=='newslab-118-server'
for root,device in [(home,'/dev/nvme0n1p2'),(other,'/dev/nvme1n1p1')]:
    assert root.resolve()==root and root.stat().st_uid==uid and root.stat().st_dev==os.stat(device).st_rdev
    v=os.statvfs(root)
    print('SPACE',device,v.f_bavail*v.f_frsize,datetime.now(timezone.utc).isoformat())
base=home/'mtr_formal_118'
smoke=base/'smoke_v1'
dev=home.stat().st_dev
skip=re.compile('truth|sealed|confirmation|judgement|真值|封存|heldout|label',re.I)
old={'cl829-reference-smoke-a','cl829-reference-smoke-b'}
def names(p):
    assert p.resolve()==p and p.stat().st_uid==uid and p.stat().st_dev==dev
    fd=os.open(p,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_NOATIME)
    try: return sorted(n for n in os.listdir(fd) if n not in old and not skip.search(n))
    finally: os.close(fd)
def collect(p,rows):
    s=p.lstat()
    if s.st_uid!=uid or s.st_dev!=dev or p.is_mount(): raise ValueError('scope')
    if stat.S_ISDIR(s.st_mode):
        for n in names(p): collect(p/n,rows)
    elif not stat.S_ISREG(s.st_mode) or s.st_nlink!=1: raise ValueError('link or special')
    rows.append(s)
units={}
for parent in [smoke/'runs',base/'scope_recovery_v2/runs']:
    if not parent.is_dir(): continue
    for n in names(parent):
        if n.startswith(('cl829-smoke-118-','cl829-reference-smoke-c','native_')):
            units[parent/n]=[]
for folder in [smoke/'control',smoke/'cache',smoke/'tmp',base/'scope_recovery_v2/control']:
    if folder.is_dir(): units[folder]=[]
for p,rows in units.items():
    try: collect(p,rows)
    except (OSError,ValueError) as exc:
        print('EXCLUDE',p,type(exc).__name__)
        rows.clear()
ids={(s.st_dev,s.st_ino):str(p) for p,rows in units.items() for s in rows}
busy=set()
ancestors=set()
parent=os.getppid()
while parent>1:
    a=Path('/proc',str(parent))
    if a.stat().st_uid!=uid: break
    ancestors.add(a.name)
    parent=int((a/'stat').read_text().rsplit(')',1)[1].split()[1])
for proc in Path('/proc').glob('[0-9]*'):
    try:
        if proc.stat().st_uid!=uid or proc.name==str(os.getpid()): continue
        cmd=(proc/'cmdline').read_bytes()
        for p in units:
            if str(p).encode() in cmd: busy.add(str(p))
        for f in [proc/'cwd',proc/'exe',*list((proc/'fd').iterdir())]:
            try: s=f.stat()
            except FileNotFoundError: continue
            key=(s.st_dev,s.st_ino)
            if key in ids: busy.add(ids[key])
        with (proc/'maps').open('rb') as f:
            for line in f:
                if b'mtr_formal_118/' in line:
                    busy.update(str(p) for p in units if str(p).encode() in line)
    except (FileNotFoundError,ProcessLookupError): continue
    except PermissionError:
        info=dict(l.split(':',1) for l in (proc/'status').read_text().splitlines() if ':' in l)
        name=info['Name'].strip()
        manager=Path('/proc',info['PPid'].strip())
        if name=='sshd' and proc.name in ancestors: print('ADMIN SSH ancestor')
        elif name=='(sd-pam)' and manager.stat().st_uid==uid and (manager/'comm').read_text().strip()=='systemd': print('ADMIN PAM')
        elif info['State'].strip().startswith('Z'): print('ADMIN zombie')
        else: print('UNRESOLVED process')
for p,rows in units.items():
    if rows:
        print('UNIT',str(p),len(rows),sum(s.st_blocks*512 for s in rows),max(s.st_mtime_ns for s in rows),'BUSY' if str(p) in busy else 'no observed use')
print('END',datetime.now(timezone.utc).isoformat())