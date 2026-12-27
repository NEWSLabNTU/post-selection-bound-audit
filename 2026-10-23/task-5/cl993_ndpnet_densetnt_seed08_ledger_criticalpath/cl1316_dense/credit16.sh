set -eu
date -Is
hostname
id -un
/usr/bin/python3 -IBS - <<'PY'
"""Read only. Scope is own UID/primary GID, original private parents on 118 and 241."""
import ctypes,errno,json,os,pwd,socket,stat,subprocess
from pathlib import Path
PARENTS={'newslab-118-server':[('/home/thsxw','/dev/nvme0n1p2'),('/mnt/renegade/thsxw','/dev/nvme1n1p1')],
         'newslab-server-241':[('/home/thsxw/womd_recv_v1','/dev/sdb1')]}
def volume(p,device):
    dev,fs,opts=subprocess.check_output(['findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',p],text=True).split()
    path=Path(p)
    a=path.stat()
    mount=(path.resolve(strict=True)==path and stat.S_ISDIR(a.st_mode) and a.st_uid==os.getuid()
           and dev==device and fs=='ext4' and 'quota' not in opts and 'rw' in opts.split(',')
           and os.access(p,os.W_OK|os.X_OK) and a.st_dev==os.stat(dev).st_rdev)
    result=[]
    if mount:
        lib=ctypes.CDLL(None,use_errno=True)
        for kind,who in enumerate((os.getuid(),os.getgid())):
            ctypes.set_errno(0)
            rc=lib.quotactl((0x800007<<8)|kind,dev.encode(),who,ctypes.create_string_buffer(256))
            result.append([rc,errno.errorcode.get(ctypes.get_errno()) if rc else 'active'])
    v=os.statvfs(p)
    expected=[[-1,'ESRCH'],[-1,'ESRCH']]
    return dict(path=p,device=dev,fs=fs,options=opts,mount=mount,observed=result,expected=expected,
                site_criterion=mount and result==expected,available=v.f_bavail*v.f_frsize,
                free_inodes=v.f_favail,block=v.f_frsize)
def current():
    host=socket.gethostname()
    if pwd.getpwuid(os.getuid()).pw_name!='thsxw' or host not in PARENTS:raise ValueError('host')
    return [volume(p,d) for p,d in PARENTS[host]]
assert socket.gethostname()=='newslab-118-server'
before=current()
p=Path('/home/thsxw/dense_B1_cl1306/all')
assert p.resolve(strict=True)==p and p.stat().st_uid==os.getuid()
import re,datetime
def rf(f):
    a=f.lstat()
    assert stat.S_ISREG(a.st_mode) and a.st_uid==os.getuid() and a.st_nlink==1 and f.resolve(strict=True)==f
    return f.open('rb')
total=[0,0]
count=0
for flag in ('STOP','YIELD','complete'):print(flag,os.path.lexists(p/flag))
for seed in range(20261006,20261009):
    for j in range(3):
        a=p/f'{seed}.{j}'
        if j!=2 and os.path.lexists(a/'windows'):
            w=n=tail=0
            by=[0,0]
            with rf(a/'windows') as f:
                for line in f:
                    if not line.endswith(b'\n'):tail+=1;continue
                    m=re.search(rb'"placement":\[[^,\]]+,[^,\]]+,([0-9]+),([01]),([01])\]',line)
                    assert m and int(m[2])==j
                    size=int(m[1]);disk=int(m[3]);assert size>0
                    w+=1;n+=size;by[disk]+=4096*((5845*size+4095)//4096)
            print(seed,j,'windows',w,'actions',n,'credit',by,'partial_not_counted',tail)
            count+=n
            for i in range(2):total[i]+=by[i]
        if os.path.lexists(a/'exit'):
            with rf(a/'exit') as f:print(seed,j,'exit',int(json.load(f)['rc']))
after=current()
print('actions',count,'block_credit',total)
for i in range(2):
    print('volume',i,before[i],after[i])
    assert all(v['site_criterion'] and v['block']==4096 for v in (before[i],after[i]))
    free=min(before[i]['available'],after[i]['available'])
    unit=[8948588544,10347745280][i]
    floor=[30000000000,15000000000][i]
    margin=free+total[i]-3*unit-floor
    print('disk',i,'effective',free,'07_min',floor+2*unit,'after06',free+total[i]-unit,'08_min',floor+unit,'after07',free+total[i]-2*unit,'start_margin',margin,'budget_margin',margin-512000000)
PY
date -Is
