set -eu
umask 077
ulimit -c 0
exec /usr/bin/env -i PATH=/usr/bin:/bin LANG=C.UTF-8 HOME=/home/thsxw /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB -X utf8 - <<'ND_ADMIN_ONLY'
import json,os,stat,sys,re
from pathlib import Path
def need(v):
    if not v:raise ValueError()
import math
def extract(fd,hold):
    if hold:
        b=os.read(fd,257)
        need(len(b)<=256 and not os.read(fd,1))
        m=re.fullmatch(rb'\{"at_ns":[1-9]\d{0,19},"worker_exit":(null|-?\d{1,3})\}',b)
        need(m)
        rc=json.loads(m[1])
        need(rc is None or type(rc) is int and -255<=rc<=255)
        return rc
    b=b''
    while not b.endswith(b',"report":'):
        need(len(b)<384)
        c=os.read(fd,1)
        need(c)
        b+=c
    m=re.fullmatch(rb'\{"start_ns":([1-9]\d{0,19}),"end_ns":([1-9]\d{0,19}),"elapsed_ns":([1-9]\d{0,19}),"child_cpu_seconds":([0-9.eE+-]+),"max_child_rss_bytes":([1-9]\d{0,19}),"report":',b)
    need(m and int(m[2])>=int(m[1]))
    cpu=json.loads(m[4])
    need(type(cpu) in (int,float) and math.isfinite(cpu) and cpu>=0)
    return int(m[3]),cpu,int(m[5])
def admin(fg,info):
    out=dict(worker_exit=None,elapsed_ns=None,child_cpu_seconds=None,max_child_rss_bytes=None)
    for name in ('hold','end'):
        if info[name] is None:continue
        fd=os.open(fg/(name+'.json'),os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC)
        try:
            s=os.fstat(fd)
            need(stat.S_ISREG(s.st_mode) and s.st_uid==os.getuid() and s.st_nlink==1 and not s.st_mode&0o077)
            need((s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns)==info[name])
            if name=='hold':out['worker_exit']=extract(fd,True)
            else:out['elapsed_ns'],out['child_cpu_seconds'],out['max_child_rss_bytes']=extract(fd,False)
        finally:os.close(fd)
    return out
def observe():
    need(os.uname().nodename.split('.')[0]=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    root=Path('/home/thsxw/P12_ND_29O01')
    work=root/'P12_ND_29Q09'
    fg=work/'foreground'
    def probe(path,folder=False):
        try:s=path.lstat()
        except FileNotFoundError:return None
        need(s.st_uid==os.getuid() and (stat.S_ISDIR(s.st_mode) if folder else stat.S_ISREG(s.st_mode) and s.st_nlink==1))
        need(path.resolve(strict=True)==path and not s.st_mode&0o077)
        return s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns
    def markers():
        need(probe(root,True) and probe(work,True))
        info={'foreground':probe(fg,True)}
        for n in ('reserved','began','limits','hold','end'):
            info[n]=probe(fg/(n+'.json')) if info['foreground'] else None
        return info
    info=markers()
    flags={k:v is not None for k,v in info.items()}
    facts=admin(fg,info)
    need(info==markers())
    print(json.dumps(dict(flags,**facts),sort_keys=True,allow_nan=False))
try:observe()
except BaseException:
    print('ADMIN_HOLD')
    sys.exit(1)
ND_ADMIN_ONLY
