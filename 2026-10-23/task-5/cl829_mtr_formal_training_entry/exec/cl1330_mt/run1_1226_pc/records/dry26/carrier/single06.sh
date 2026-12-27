nvidia-smi --help >/dev/null || exit 70
set -eu
umask 077
export CUDA_VISIBLE_DEVICES=''
/usr/bin/python3 -IBS - <<'MTR_PY'
STEP='20261006'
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

import math
def check_trace(lines):
    need(len(lines)==2 and lines[1]=='check rc 0','prior check rc')
    e=json.loads(lines[0])
    need(e.get('step')=='check' and e.get('state')=='accepted' and e.get('release')==PIN and e.get('mode')=='real','prior check evidence')
def assess(x,s):
    need(x['seed']==s and x['release']==PIN and x['label_source']=='asked, not opened','prelabel identity')
    need(x['windows']==x['apart_windows']==5858 and x['unequal']==0,'support')
    need(x['stage_on_the_stand_in']=='through' and x['stand_in_reached_C'] is True and x['context_difference_within_tolerance'] is True,'completion')
    a=x['apart_mm']
    need(set(a)=={'threshold_S','threshold_N6','C','W1','W2','W4'},'fields')
    feature=x['apart_feature']
    need(all(type(t) in (float,int) and math.isfinite(t) and t>=0 for t in [*a.values(),feature]),'numeric')
    fit=max(a.values())
    return [fit,feature,fit<=1e-9 and feature<=1e-12]
def receipted(admin,s):
    key='prelabel_'+str(s)+'_01'
    status=json.loads(secure(admin/('EXIT_'+key+'.json')))
    need(status['rc']==0,'child exit')
    b=secure(admin/('PRELABEL_'+str(s)+'.json'))
    return digest(b),assess(json.loads(b),s)

import subprocess,shlex
def gate(admin):
    starts=sorted(admin.glob('START_20261006_*.json'))
    checks=sorted(admin.glob('CHECK_20261006_*.json'))
    need(starts and checks,'06 incomplete')
    last=starts[-1].with_name(starts[-1].name.replace('START','EXIT'))
    need(json.loads(secure(last))['rc']==0,'06 exit')
    said=json.loads(secure(checks[-1]))['out'].splitlines()
    need(said and said[0].endswith('gate passed'),'06 gate')
    need(said[-1]=='F ACCEPTED, C accepted','06 acceptance')
    h=json.loads(secure(admin/'HANDED_20261006.json'))
    need(h['release']==PIN and h['acceptance']==0 and h['judged']=='none' and h['open']==[],'06 handed')
def build(rel,stage):
    need(stage in ('20261006','all'),'stage')
    python=rel['interpreter']['path']
    need(digest(Path(python).read_bytes())==rel['interpreter']['sha256'],'interpreter pin')
    need(set([9,10,12,13,14,19,20,23])<=os.sched_getaffinity(0),'cpuset')
    log=RUN/'parent.txt'
    lines=secure(log).decode().splitlines()
    check_trace(lines[:2])
    need(stage==STEP,'separate request')
    previous='prelabel' if stage=='20261006' else '20261006'
    need(lines[-1]==previous+' rc 0','parent rc')
    e=json.loads(lines[-2])
    need(e['step']==previous and e['state']=='complete','parent state')
    admin=RUN/'root/admin'
    directory(admin)
    for copy in (RUN/'root.USED',admin/'RELEASE.json'):need(digest(secure(copy))==PIN,'binding')
    for s in rel['seeds']:need(receipted(admin,s)[1][2],'comparison')
    if stage=='20261006':
        need(time.time_ns() in range(rel['valid_from_ns'],rel['expires_ns']),'time')
    else:gate(admin)
    for s in rel['seeds'][int(stage=='all'):]:
        need(not any(admin.glob('START_%s_*.json'%s)) and not any(os.path.lexists(admin/(k+'_'+str(s)+ext)) for k,ext in [('ACCESS','.jsonl'),('HANDED','.json')]),'used')
    call=shlex.join([python,'-B','-s',str(KIT/'code/parent41.py'),str(RUN/'RELEASE.json'),PIN])
    return template(stage,call,str(log))
def template(stage,call,log):
    previous='prelabel' if stage=='20261006' else '20261006'
    pre='[ "$(tail -1 "$log")" = "'+previous+' rc 0" ] || exit 72'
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
    subprocess.run(['tmux','new-session','-d','-s','mtr_womd_run1_formal',cmd],check=True)
    print('tmux submitted only; require parent.txt evidence',STEP,PIN)

MTR_PY
