nvidia-smi --help >/dev/null || exit 70
set -eu
umask 077
export CUDA_VISIBLE_DEVICES=''
/usr/bin/python3 -IBS - <<'MTR_PY'
SEED='20261006'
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

def summary(admin,s):
    directory(admin)
    starts=sorted(admin.glob('START_'+s+'_*.json'))
    need(starts,'no start')
    last=starts[-1].with_name(starts[-1].name.replace('START','EXIT'))
    exitrow=json.loads(secure(last))
    v=dict(seed=s,at=exitrow['at'],exit_rc=exitrow['rc'],release=PIN,opened=False,access=None,handed=None,read_again=None)
    access=admin/('ACCESS_'+s+'.jsonl')
    if os.path.lexists(access):
        data=secure(access)
        events=[json.loads(x) for x in data.splitlines()]
        need(events[0]['seed']==int(s) and events[0]['release']==PIN and events[0]['attempt']==1,'access identity')
        n=events[-1].get('read_again',0)
        need(type(n)==int and n>=0,'counter')
        v.update(opened=True,access=digest(data),read_again=n)
    hp=admin/('HANDED_'+s+'.json')
    if os.path.lexists(hp):
        raw=secure(hp)
        h=json.loads(raw)
        need(h['release']==PIN and h['seed']==int(s) and v['opened'],'handed identity')
        checks=sorted(admin.glob('CHECK_'+s+'_*.json'))
        said=json.loads(secure(checks[-1]))['out'].splitlines() if checks else []
        v.update(handed=digest(raw),points=[exitrow['rc']==0,bool(said) and said[0].endswith('gate passed'),bool(said) and said[-1]=='F ACCEPTED, C accepted',h['acceptance']==0 and h['judged']=='none' and h['open']==[]])
    return v
if __name__=='__main__':
    bound()
    v=summary(RUN/'root/admin',SEED)
    print(json.dumps(v,sort_keys=True),flush=True)
    if not all(v.get('points',[False])):raise SystemExit(7)
MTR_PY
