set -eu
date -Is
/usr/bin/python3 -IBS - 06 24b90e64d5f98bb025a983d6a94a3910fa4f224f85a5e5ee1b9002d061a1262e <<'ADMIN'
"""Administrative-only terminal receipt. No original case or output access."""
from pathlib import Path
import os,sys,socket,json,stat,hashlib
def need(v):
    if not v:raise ValueError('receipt')
def get(d,n):
    p=d/n
    a=p.lstat()
    need(p.resolve()==p and stat.S_ISREG(a.st_mode) and a.st_uid==1000090 and a.st_mode&0o777==0o400 and a.st_size<1048576)
    def stamp(v):
        return v.st_dev,v.st_ino,v.st_mode,v.st_uid,v.st_nlink,v.st_size,v.st_mtime_ns,v.st_ctime_ns
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        need(stamp(os.fstat(f.fileno()))==stamp(a))
        b=f.read()
        need(stamp(a)==stamp(os.fstat(f.fileno()))==stamp(p.lstat()) and len(b)==a.st_size)
    return b
def sha(b):return hashlib.sha256(b).hexdigest()
def receipt(seed,pin):
    need(seed in ('06','07') and socket.gethostname()==('newslab-server-241' if seed=='06' else 'newslab-server139') and os.getuid()==1000090)
    d=Path('/home/thsxw/MT_CL1330_TRACE_'+seed)
    need(sha(get(d,'order'))==pin)
    held=(d/'HOLD').exists()
    info=dict(seed=seed,order=pin,started=(d/'START').exists(),hold=held)
    if not (d/'EXIT').exists():return dict(info,state='PENDING')
    rc=int(get(d,'EXIT'))
    if held or rc or not info['started']:return dict(info,state='STOP',rc=rc,fault=json.loads(get(d,'HOLD')) if held else None)
    a=get(d,'START');b=get(d,'CLOSED');z=json.loads(b)
    need(z['start']==sha(a) and json.loads(a)['order']==pin and z['seed']==seed and z['science'] is False)
    need(sorted(v['role'] for v in z['results'])==[0,1,2])
    return dict(info,state='CLOSED',rc=rc,receipt=sha(b),summary=z)
if __name__=='__main__':print(json.dumps(receipt(*sys.argv[1:]),sort_keys=True,allow_nan=False))


ADMIN
date -Is
