nvidia-smi -i 0 --query-gpu=index,uuid,memory.total,memory.free,memory.used,utilization.gpu --format=csv,noheader,nounits || exit 10
set -eu
export LC_ALL=C PATH=/usr/bin:/bin
date -Is
test "$(hostname)" = newslab-server-241 && test "$(id -u)" = 1000090 && test "$(id -un)" = thsxw || exit 12
hostname
id -u
echo COMPUTE
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv,noheader,nounits
echo END_COMPUTE
/usr/bin/python3 -IBS - <<'PY'
import os,ctypes,errno,resource,pathlib,subprocess,json,sys
P=pathlib.Path
lib=ctypes.CDLL(None,use_errno=True)
out={}
out['ram']={s.split(':')[0]:int(s.split()[1])*1024 for s in P('/proc/meminfo').read_text().splitlines() if s.startswith(('MemAvailable:','SwapFree:'))}
out['rlimits']={name:resource.getrlimit(getattr(resource,'RLIMIT_'+name)) for name in ('NOFILE','AS','DATA','NPROC')}
out['fd_used']=sum(1 for n in os.listdir('/proc/self/fd') if n.isdigit() and os.path.exists('/proc/self/fdinfo/'+n))
out['status']={s.split(':')[0]:s.split(':')[1].strip() for s in P('/proc/self/status').read_text().splitlines() if s.startswith(('NoNewPrivs:','Seccomp:','Cpus_allowed_list:','CapEff:'))}
out['ns']={}
for f in ('user/max_user_namespaces','kernel/unprivileged_userns_clone','kernel/apparmor_restrict_unprivileged_userns'):
    p=P('/proc/sys')/f
    if os.access(p,os.R_OK):out['ns'][f]=p.read_text().strip()
out['levels']=[]
for line in P('/proc/self/cgroup').read_text().splitlines():
    n,k,c=line.split(':',2)
    if n!='0' or '..' in c.split('/'):continue
    root=P('/sys/fs/cgroup')
    d=root/c.lstrip('/')
    while d!=root:
        out['levels'].append({a:(d/a).read_text().strip() for a in ('memory.max','memory.current','memory.high','pids.max','pids.current') if os.access(d/a,os.R_OK)})
        d=d.parent
out['filesystems']={}
for mp in ('/home','/mnt/evo'):
    dev,fs,opts=subprocess.check_output(['findmnt','-n','-T',mp,'-o','SOURCE,FSTYPE,OPTIONS']).decode().strip().split()
    v=os.statvfs(mp)
    x=dict(dev=dev,fs=fs,options=opts,avail=v.f_bavail*v.f_frsize,inodes=v.f_favail)
    for typ,name in enumerate(('user','group','project')):
        fmt=ctypes.c_int()
        rc=lib.quotactl((0x800004<<8)|typ,dev.encode(),0,ctypes.byref(fmt))
        x[name+'_fmt']=errno.errorcode.get(ctypes.get_errno(),'UNKNOWN') if rc else fmt.value
        if typ<2:
            buf=(ctypes.c_uint64*32)()
            rc=lib.quotactl((0x800007<<8)|typ,dev.encode(),[os.getuid(),os.getgid()][typ],buf)
            x[name+'_own']=errno.errorcode.get(ctypes.get_errno(),'UNKNOWN') if rc else list(buf[:6])
    out['filesystems'][mp]=x
print(json.dumps(out,sort_keys=True))
PY
sha256sum /usr/bin/bwrap /usr/bin/nvidia-smi /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Is
