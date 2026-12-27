from base27 import *
import base64
s=N/'cpu_parent'
raw=t(s/'handler27.py')
block=raw[raw.index('    sys.path.insert'):raw.index('    # Keep')]
base=raw[:raw.index('    sys.path.insert')]+"""    need(not any(k.split('.')[0] in ('wf24','wf16') for k in sys.modules))
    need(len(list(Path('/proc/self/task').iterdir()))==1)
    os.umask(0o077)
    import resource
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    pre=os.fork()
    if pre==0:
        try:
"""+''.join('        '+l+'\n' for l in block.splitlines())+"""        except BaseException:os._exit(46)
        os._exit(0)
    need(os.waitpid(pre,0)==(pre,0))
    def authorize(pid,reg,facts):
        sys.path.insert(0,str(r.BASE))
        from wf24 import site24 as t
"""+raw[raw.index('        proc='):]
assert 'sys.modules[k]' not in base
ast.parse(base,feature_version=(3,10))
put(s/'issuer27.py',base)
entries={k:(s/v).read_bytes() for k,v in [('handler27.py','issuer27.py'),('receive27.py','receive27.py')]}
p={k:(sha(v),base64.b64encode(v).decode()) for k,v in entries.items()}
assert h(s/'receive27.py') in t(Z/'recpass.txt')
setup="""set -euo pipefail
umask 077
ulimit -c 0
/usr/bin/python3 -I -B - <<'ONLY'
import os,stat,hashlib,socket,base64
from pathlib import Path
def need(x):
    if not x:raise ValueError('hold')
home=Path('/home/thsxw')
need(home.resolve()==home and os.geteuid()==os.getuid()==1000090 and socket.gethostname()=='newslab-server-241')
need(home.stat().st_uid==1000090 and stat.S_IMODE(home.stat().st_mode)==0o700)
dir=home/'WF_CPU_CALLBACK27'
dir.mkdir(mode=0o700)
for k,(digest,b) in PAYLOAD.items():
    data=base64.b64decode(b,validate=True)
    need(hashlib.sha256(data).hexdigest()==digest)
    dst=dir/k
    with dst.open('xb') as f:
        need(f.write(data)==len(data))
        f.flush()
        os.fsync(f.fileno())
    need(dst.read_bytes()==data and stat.S_IMODE(dst.stat().st_mode)==0o600)
    print(k,digest)
for d in [dir,home]:
    fd=os.open(d,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    os.fsync(fd)
    os.close(fd)
print('COLD_ONLY')
ONLY
""".replace('PAYLOAD',repr(p))
put(s/'stage.sh',setup)
print(h(s/'issuer27.py'),h(s/'stage.sh'))
