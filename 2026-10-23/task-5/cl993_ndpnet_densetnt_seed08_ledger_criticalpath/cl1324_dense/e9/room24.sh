set -eu
test "$(hostname)" = newslab-server-241
test "$(id -un)" = thsxw
date -Is
/usr/bin/python3 -IB - <<'PY'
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
if __name__=='__main__':print(json.dumps(current(),sort_keys=True))

import resource,platform
assert os.getuid()==1000090
mem={k:int(v.split()[0])*1024 for k,v in (t.split(':',1) for t in Path('/proc/meminfo').read_text().splitlines()) if k in ('MemTotal','MemAvailable','SwapTotal','SwapFree','Shmem','MemFree','CommitLimit','Committed_AS')}
print('system',platform.machine(),platform.release(),hasattr(ctypes.CDLL(None),'memfd_create'),os.cpu_count(),sorted(os.sched_getaffinity(0)),os.getloadavg(),mem)
print('fds',resource.getrlimit(resource.RLIMIT_NOFILE),len(os.listdir('/proc/self/fd')),'AS',resource.getrlimit(resource.RLIMIT_AS))
for row in Path('/proc/self/cgroup').read_text().splitlines():
    _,typ,part=row.split(':',2)
    if typ and not set(typ.split(','))&{'cpu','memory','cpuset'}:continue
    root=Path('/sys/fs/cgroup')
    if typ:
        root=root/typ
        if not root.exists():root=root.parent/typ.split(',')[0]
    if '..' in Path(part).parts:print('namespace-unresolved');continue
    path=root/part.lstrip('/')
    for i in range(len(path.relative_to(root).parts)+1):
        values={}
        for n in 'cpu.max cpu.stat cpuset.cpus.effective cpuset.cpus memory.max memory.high memory.current memory.swap.max memory.swap.current memory.events cpu.cfs_quota_us cpu.cfs_period_us memory.limit_in_bytes memory.usage_in_bytes memory.memsw.limit_in_bytes memory.memsw.usage_in_bytes'.split():
            z=path/n
            try:values[n]=z.read_text().strip().replace('\n',' ')
            except FileNotFoundError:pass
            except OSError as e:values[n]=e.errno
        print('self-level',typ or 'unified',i,json.dumps(values))
        path=path.parent
PY
nvidia-smi -i 0 --query-gpu=index,memory.total,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
date -Is
