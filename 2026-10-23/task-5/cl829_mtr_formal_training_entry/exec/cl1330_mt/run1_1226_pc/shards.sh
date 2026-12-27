nvidia-smi --help >/dev/null || exit 70
set -eu
umask 077
export CUDA_VISIBLE_DEVICES=''
/usr/bin/python3 -IBS - <<'MTR_PY'
import os,stat,hashlib,json,time,sys
from pathlib import Path
from hashlib import sha256
PIN='c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'
H=Path('/home/thsxw')
E=Path('/mnt/evo/thsxw')
RUN=H/'mtr_womd_first_read_run1'
KIT=H/'mtr_womd_first_read_5'
SPARE=E/'mtr_womd_first_read_run1_spare'
FIX='signed/CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md'
CORR='b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0'
def need(ok,why):
    if not ok: raise ValueError(why)
def digest(b):return sha256(b).hexdigest()
def identity():
    import pwd
    need(os.uname().nodename=='newslab-server-241' and os.getuid()==os.geteuid()==1000090 and pwd.getpwuid(1000090).pw_name=='thsxw','identity')
    need(not os.getenv('CUDA_VISIBLE_DEVICES') and 'FIRST_READ_PACE' not in os.environ,'environment')
    print('241',time.time_ns(),flush=True)
def directory(p,private=True):
    a=p.lstat()
    need(stat.S_ISDIR(a.st_mode) and p.resolve()==p,'directory')
    if os.name=='posix':need(a.st_uid==os.getuid() and (not private or stat.S_IMODE(a.st_mode)==0o700),'directory owner or mode')
def secure(p):
    a=p.lstat()
    need(stat.S_ISREG(a.st_mode) and a.st_nlink==1 and p.resolve()==p,'file')
    if os.name=='posix':need(a.st_uid==os.getuid() and stat.S_IMODE(a.st_mode)==0o600,'file owner or mode')
    with os.fdopen(os.open(p,os.O_RDONLY|getattr(os,'O_NOFOLLOW',0)|getattr(os,'O_BINARY',0)),'rb') as f:
        need(os.path.samestat(a,os.fstat(f.fileno())),'descriptor')
        b=f.read()
    z=p.lstat()
    need(os.path.samestat(a,z) and len(b)==a.st_size==z.st_size and a.st_mtime_ns==z.st_mtime_ns,'file drift')
    return b

def bound():
    identity()
    directory(RUN)
    raw=secure(RUN/'RELEASE.json')
    need(digest(raw)==PIN,'release pin')
    return json.loads(raw)

import re
def stat_only(w,expected):
    directory(w,False)
    before=w.stat()
    count=total=0
    with os.scandir(w) as it:
        for entry in it:
            need(re.fullmatch('[0-9a-f]{24}[.]npz',entry.name),'unexpected entry')
            s=entry.stat(follow_symlinks=False)
            need(stat.S_ISREG(s.st_mode) and s.st_size>0,'invalid entry')
            count+=1
            total+=s.st_size
    after=w.stat()
    need(os.path.samestat(before,after) and before.st_mtime_ns==after.st_mtime_ns,'changed folder')
    need(count==expected,'shard count')
    return [count,total]
def census(rel):
    rows={}
    for seed in ('20261006','20261007','20261008'):
        for arm in ('F','C','O','O_CERT'):
            w=Path(rel['ledgers'][seed][arm]['root'])/'w'
            rows[seed+'_'+arm]=stat_only(w,rel['counts'][0])
    return rows
if __name__=='__main__':
    rel=bound()
    print(json.dumps(dict(kind='stat_only_v1',release=PIN,at_ns=time.time_ns(),by_arm=census(rel)),sort_keys=True))

MTR_PY
