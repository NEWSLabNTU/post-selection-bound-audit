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

def live(pid,command):
    need(type(pid)==int and pid>1,'pid')
    p=Path('/proc')/str(pid)
    def read():
        need(p.stat().st_uid==os.geteuid(),'uid')
        tick=int((p/'stat').read_bytes().rsplit(b') ',1)[1].split()[19])
        need((p/'cmdline').read_bytes()==b''.join(os.fsencode(k)+b'\0' for k in command),'own pid')
        return tick,sorted(os.sched_getaffinity(pid))
    one=read()
    need(one==read() and one[1]==[9,10,12,13,14,19,20,23],'affinity or PID')
    return one
def observe(rel,seed):
    rows=secure(RUN/'parent.txt').decode().splitlines()
    steps=[json.loads(l) for l in rows if l.startswith('{')]
    need(steps[0]['release']==PIN and steps[0]['step']=='check' and steps[0]['state']=='accepted','check receipt')
    starts=[x for x in steps if x.get('step')==seed and x.get('state')=='started']
    need(len(starts)==1 and starts[0]['attempt']==1,'start')
    e=starts[0]
    a=json.loads(secure(RUN/'root/admin'/('START_'+seed+'_01.json')))
    def cmd(name,last):
        return [rel['interpreter']['path'],'-B','-s',str(KIT/('code/'+name+'41.py')),str(RUN/'RELEASE.json'),PIN,last]
    need(a['argv']==cmd('seed',seed),'seed cmd')
    parent=cmd('parent',seed if seed=='20261006' else 'all')
    parent_info=live(a['parent'],parent)
    child_info=live(e['pid'],a['argv'])
    print(seed,e['at'],'parent',a['parent'],parent_info,'child',e['pid'],child_info)
if __name__=='__main__':observe(bound(),SEED)
MTR_PY
