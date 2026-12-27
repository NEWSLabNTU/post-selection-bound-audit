nvidia-smi --help >/dev/null || exit 70
set -eu
umask 077
export CUDA_VISIBLE_DEVICES=''
/usr/bin/python3 -IBS - <<'MTR_PY'
STEP='prelabel'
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

import subprocess,shlex
def check_trace(lines):
    need(len(lines)==2 and lines[1]=='check rc 0','prior check rc')
    e=json.loads(lines[0])
    need(e.get('step')=='check' and e.get('state')=='accepted' and e.get('release')==PIN and e.get('mode')=='real','prior check evidence')
def build(rel,stage):
    need(stage in ('check','prelabel'),'stage')
    python=rel['interpreter']['path']
    need(digest(Path(python).read_bytes())==rel['interpreter']['sha256'],'interpreter pin')
    need(time.time_ns() in range(rel['valid_from_ns'],rel['expires_ns']),'time')
    need(set([9,10,12,13,14,19,20,23])<=os.sched_getaffinity(0),'cpuset')
    need(not any(os.path.lexists(RUN/k) for k in ('root','root.USED')),'attempt')
    log=RUN/'parent.txt'
    if stage=='check':need(not os.path.lexists(log),'old parent')
    else:check_trace(secure(log).decode('utf8').splitlines())
    call=shlex.join([python,'-B','-s',str(KIT/'code/parent41.py'),str(RUN/'RELEASE.json'),PIN])
    return template(stage,call,str(log))
def template(stage,call,log):
    pre='(set -C; : > "$log") || exit 71' if stage=='check' else '[ "$(tail -1 "$log")" = "check rc 0" ] || exit 72'
    return """set -u
umask 077
export CUDA_VISIBLE_DEVICES=''
[ -z "${FIRST_READ_PACE+x}" ] || exit 70
taskset -pc 9,10,12,13,14,19,20,23 $$ || exit 70
taskset -cp $$ || exit 70
log="""+shlex.quote(log)+'\n'+pre+"""
P() {
    """+call+""" "$1" 2>&1 | tee -a "$log"
    local statuses=("${PIPESTATUS[@]}")
    echo "$1 rc ${statuses[0]}" | tee -a "$log" || exit 74
    [ "${statuses[1]}" = 0 ] || exit 73
    return "${statuses[0]}"
}
P """+stage+'\n'
if __name__=='__main__':
    rel=bound()
    job=build(rel,STEP)
    cmd=shlex.join(['/bin/bash','--noprofile','--norc','-c',job])
    subprocess.run(['tmux','new-session','-d','-s','mtr_womd_run1_preparation',cmd],check=True)
    print('tmux submitted only; require parent.txt evidence',STEP,PIN)

MTR_PY
