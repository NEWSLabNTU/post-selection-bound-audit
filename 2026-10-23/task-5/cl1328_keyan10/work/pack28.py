from base28 import *
import base64
d=R/'callback'
event=d/'event28.py'
builder=T/'cl1328_wf_origin/grant28.py'
def package(envelope,pin):
 assert sha(envelope)==pin
 z=json.loads(envelope)
 assert z['handler']==h(d/'handler27.py') and z['receiver']==h(d/'receive27.py') and z['builder']==h(builder)
 assert h(event)=='6dc827335021e1de2623edbd0e36f54557f94745f564e02baa43c5064bdd59b8'
 src="""import os,sys,hashlib,stat,base64,resource
from pathlib import Path
os.umask(0o077)
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
D=Path('/home/thsxw/WF_CPU_CALLBACK28')
p=D/'event28.py'
b=p.read_bytes()
if hashlib.sha256(b).hexdigest()!=%r or p.resolve()!=p or p.stat().st_uid!=1000090 or p.stat().st_nlink!=1:raise SystemExit(52)
m={'__name__':'wf_event'}
exec(compile(b,str(p),'exec'),m)
m['handle'](base64.b64decode(%r,validate=True),%r)
"""%(h(event),base64.b64encode(envelope),pin)
 py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
 shell="""set -eu
umask 077
cd /home/thsxw/WF_CPU_CALLBACK28
set -C
exec >outer.log 2>&1
sha256sum -c --status SHA256
set +e
/usr/bin/env -i HOME=/home/thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 %s -I -B invoke.py
rc=$?
set -e
printf '%%s\\n' "$rc" > outer.wait
sync -f outer.wait
ln outer.wait outer.rc
exit "$rc"
"""%py
 payload={f.name:f.read_bytes() for f in (d/'handler27.py',d/'receive27.py',builder,event)}
 payload.update({'invoke.py':src.encode(),'wait.sh':shell.encode()})
 payload['SHA256']=''.join(sha(v)+'  '+n+'\n' for n,v in payload.items()).encode()
 s="""set -eu
umask 077
cd /home/thsxw
test "$(id -u)" = 1000090
test "$(hostname)" = newslab-server-241
test "$(pwd -P)" = /home/thsxw
echo '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8  %s' | sha256sum -c --status
mkdir -m 700 WF_CPU_CALLBACK28
cd WF_CPU_CALLBACK28
set -C
"""%py
 for n,v in payload.items():s+="base64 -d > "+n+" <<'BYTES'\n"+base64.b64encode(v).decode()+"\nBYTES\n"
 s+="echo '"+sha(payload['SHA256'])+"  SHA256' | sha256sum -c --status\nsha256sum -c SHA256\nsync -f .\n"
 s+="/usr/bin/tmux -N -L WFO1307a01 new-session -d -P -F '#{session_name}|#{pid}|#{pane_id}|#{pane_pid}' -s WFMAIN28 -c /home/thsxw/WF_CPU_CALLBACK28 /bin/bash --noprofile --norc /home/thsxw/WF_CPU_CALLBACK28/wait.sh\n"
 s+="printf '%s\\n' 'DISPATCH_ONLY "+pin+"'\n"
 put(R/'dispatch28.sh',s)
 print('dispatch',h(R/'dispatch28.sh'))
