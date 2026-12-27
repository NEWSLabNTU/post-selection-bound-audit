set -eu
export PATH=/usr/bin:/bin LC_ALL=C
date -Is
/usr/bin/python3 -IBS - <<'PY'
import os,resource,socket,stat,subprocess,ctypes,errno
from pathlib import Path as P
assert socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090
print('identity',socket.gethostname(),os.getuid(),os.uname().release)
w=P('/home/thsxw/cl131/cl1005_multiobj/heldout')
env=P('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128')
site=env/'lib/python3.10/site-packages'
def info(p):
    try:s=p.lstat()
    except FileNotFoundError:print(p,'absent');return True
    except OSError as e:print(p,'unknown',e.errno);return False
    print(p,stat.filemode(s.st_mode),s.st_uid,s.st_dev,'W',os.access(p,os.W_OK,follow_symlinks=False))
    return stat.S_ISDIR(s.st_mode) and s.st_uid==os.getuid()
if info(w):
    if info(w/'formal'):
        for n in ('root','ACCESS_LOG_HO7B_MULTI.jsonl'):info(w/'formal'/n)
    for n in ('formal_launch','launch','v2','cfg/label_real.json'):info(w/n)
for p in (env/'bin/python',site,site/'numpy',site/'torch',site/'cryptography',site/'custody30',P('/usr/bin/bwrap'),P('/usr/bin/unshare'),P('/dev/nvidia0')):info(p)
for mount in ('/home','/mnt/evo'):
    v=os.statvfs(mount)
    dev,fs,opts=subprocess.check_output(['findmnt','-n','-T',mount,'-o','SOURCE,FSTYPE,OPTIONS'],timeout=6).decode().split()
    print('disk',mount,dev,fs,v.f_bavail*v.f_frsize,v.f_favail,'ro',bool(v.f_flag&os.ST_RDONLY),[o for o in opts.split(',') if 'quota' in o])
    if dev.startswith('/dev/') and fs in ('ext4','xfs'):
        lib=ctypes.CDLL(None,use_errno=True)
        for i,kind in enumerate(('user','group','project')):
            fmt=ctypes.c_int()
            rc=lib.quotactl((0x800004<<8)|i,dev.encode(),0,ctypes.byref(fmt))
            print('quota-format',mount,kind,errno.errorcode.get(ctypes.get_errno(),'unknown') if rc else fmt.value)
print('limits',{k:resource.getrlimit(getattr(resource,'RLIMIT_'+k)) for k in ('NOFILE','AS','DATA','NPROC','FSIZE')})
for f,keys in [('/proc/self/status',('NoNewPrivs','Seccomp','CapEff','Cpus_allowed_list')),('/proc/meminfo',('MemTotal','MemAvailable','SwapFree','Shmem'))]:
    print({k:v.strip() for k,_,v in (line.partition(':') for line in P(f).read_text().splitlines()) if k in keys})
for x in ('user/max_user_namespaces','kernel/unprivileged_userns_clone','kernel/apparmor_restrict_unprivileged_userns'):
    p=P('/proc/sys')/x
    if os.access(p,os.R_OK):print(x,p.read_text().strip())
print('kernel channel symbols only',all(hasattr(socket,n) for n in ('SO_PASSCRED','SO_PEERCRED','SCM_CREDENTIALS','SOCK_SEQPACKET')))
for line in P('/proc/self/cgroup').read_text().splitlines():
    if not line.startswith('0::/'):continue
    base=P('/sys/fs/cgroup')
    assert '..' not in line[4:].split('/')
    d=base/line[4:]
    while d!=base:
        print('ancestor',{k:(d/k).read_text().strip() for k in ('memory.current','memory.high','memory.max','pids.current','pids.max') if os.access(d/k,os.R_OK)})
        d=d.parent
PY
/usr/bin/nvidia-smi -i 0 --query-gpu=uuid,driver_version,memory.total,memory.free,memory.used,compute_mode,utilization.gpu --format=csv,noheader,nounits
date -Is
