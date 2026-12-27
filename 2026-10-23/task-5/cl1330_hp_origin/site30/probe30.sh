set -eu
date -Is
/usr/bin/python3 -IBS - <<'PY'
import os,sys,socket,subprocess,hashlib
from pathlib import Path
assert socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090
u='/usr/bin/unshare'
env='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
for f,h in ((u,'9f41a192393e7a05b843ae51bd187a76e09482392d37275d796f8881db97dde6'),('/usr/bin/bwrap','bf6cf3d4456665f5d80c14eb79a76e0ce87b39a0883e614a161658b4ec33492c'),(env+'/bin/python','181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')):
 assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
print('boot',Path('/proc/sys/kernel/random/boot_id').read_text().strip(),flush=True)
code=r"""
import os,sys,ctypes,socket,subprocess
from pathlib import Path
def need(x):
    if not x:raise RuntimeError('held')
def ns():
    return [os.readlink('/proc/self/ns/'+k) for k in ('user','mnt','net')]
def private(old):
    need(len(old)==3 and all(i!=j for i,j in zip(ns(),old)))
    need(not any(' shared:' in row or ' master:' in row for row in Path('/proc/self/mountinfo').read_text().splitlines()))
def freeze(path):
    # Bind only in an ephemeral private mount namespace. Retain all existing restriction flags.
    path=Path(path)
    need(path.is_absolute() and path.resolve(strict=True)==path)
    v=os.statvfs(path)
    opts=1
    for n,bit in [('NOSUID',2),('NODEV',4),('NOEXEC',8),('NOATIME',1024),('NODIRATIME',2048),('RELATIME',2097152)]:
        if v.f_flag & getattr(os,'ST_'+n,0):opts|=bit
    lib=ctypes.CDLL(None,use_errno=True)
    bind=lib.mount
    bind.argtypes=[ctypes.c_char_p,ctypes.c_char_p,ctypes.c_char_p,ctypes.c_ulong,ctypes.c_void_p]
    bind.restype=ctypes.c_int
    p=os.fsencode(path)
    need(bind(p,p,None,4096,None)==0)
    need(bind(None,p,None,4096|32|opts,None)==0)
    need(os.statvfs(path).f_flag&os.ST_RDONLY)
def actual(paths):
    m={row.split()[4]:row.split()[5].split(',') for row in Path('/proc/self/mountinfo').read_text().splitlines()}
    for k in paths:
        need('ro' in m[str(k)] and os.statvfs(k).f_flag&os.ST_RDONLY)
        need(not any(n.startswith(str(k)+'/') and 'ro' not in opts for n,opts in m.items()))
    return True
def drop():
    lib=ctypes.CDLL(None)
    need(lib.prctl(38,1,0,0,0)==0)
    need(lib.prctl(47,4,0,0,0)==0)
    header=(ctypes.c_uint32*2)(0x20080522,0)
    caps=(ctypes.c_uint32*6)()
    need(lib.capset(header,caps)==0)
    unprivileged()

def unprivileged():
    data=dict(row.split(':',1) for row in Path('/proc/self/status').read_text().splitlines() if ':' in row)
    need(all(int(data[k],16)==0 for k in ('CapEff','CapAmb','CapPrm','CapInh')))
    need(int(data['NoNewPrivs'])==1 and os.getuid()==os.geteuid()==1000090)


old=sys.argv[1:4]
env=sys.argv[4]
private(old)
freeze(env)
actual([env])
print('private env readonly',not os.access(env,os.W_OK),flush=True)
drop()
print('no caps, nnp',flush=True)
# Empty ordinary namespace. No study path or GPU.
cmd=['/usr/bin/bwrap','--unshare-all','--die-with-parent','--new-session','--clearenv','--cap-drop','ALL',
     '--proc','/proc','--dev','/dev','--tmpfs','/tmp','--chdir','/tmp','--setenv','LANG','C.UTF-8']
for p in ('/usr','/etc/ld.so.cache','/etc/localtime'):cmd+=['--ro-bind',p,p]
for k in ('bin','lib','lib64','sbin'):cmd+=['--symlink','usr/'+k,'/'+k]
cmd+=['--','/usr/bin/python3','-IBS','-c','import os;print("ordinary isolated uid",os.getuid())']
pr=subprocess.run(cmd,stdin=subprocess.DEVNULL,timeout=8)
print('nested',pr.returncode,flush=True)
assert pr.returncode==0
"""
ns=[os.readlink('/proc/self/ns/'+k) for k in ('user','mnt','net')]
cmd=[u,'--user','--map-current-user','--mount','--propagation','private','--net','--keep-caps','--',
     '/usr/bin/python3','-IBS','-c',code,*ns,env]
rc=subprocess.run(cmd,stdin=subprocess.DEVNULL,cwd='/',env=dict(PATH='/usr/bin:/bin',LANG='C.UTF-8'),timeout=18).returncode
print('private rc',rc,flush=True)
raise SystemExit(rc)
PY
date -Is
