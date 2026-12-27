set -eu
cd /home/thsxw
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
date -Is
/usr/bin/nvidia-smi -i 0 --query-gpu=timestamp,uuid,memory.total,memory.used,memory.free,utilization.gpu --format=csv
/usr/bin/nvidia-smi -i 0 --query-compute-apps=pid,used_gpu_memory --format=csv
grep -E '^(MemTotal|MemAvailable|SwapFree):' /proc/meminfo
cat /proc/loadavg
nproc
ulimit -Sn
ulimit -Hn
df -B1 /home /mnt/evo
df -i /home /mnt/evo
tmux -V
/usr/bin/python3 -I -B -S - <<'PY'
from pathlib import Path
import os
base=Path('/sys/fs/cgroup')
p=base/next(x[4:] for x in Path('/proc/self/cgroup').read_text().splitlines() if x.startswith('0::/'))
while p.is_relative_to(base):
    print({k:(p/k).read_text().strip() for k in ('memory.current','memory.high','memory.max','pids.current','pids.max') if (p/k).exists()})
    p=p.parent
for x in ('WF_COORD25','WF_COORD25/event25.json','WF_O_CL1306','WF_COORD26','WF_O_LINK26'):
    print(x,os.path.lexists(x))
PY
/usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
import os,stat,json,hashlib,subprocess
def need(x):
    if not x:raise ValueError('HOLD')
def h(b):return hashlib.sha256(b).hexdigest()
home=Path('/home/thsxw')
state=home/'WF_O_LINK24/state'
old=home/'WF_CL1324/state'
run='WF-O-CL1307-a01'
layout='97734880ad04bb5ae60c679af2c38fd23ce7f8ccff2126d015d970a84485b150'
py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
main=str(home/'WF_O_LINK24/code/wf_main.py')
def record(p):
    st=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o600 and 0<st.st_size<=8192)
    b=p.read_bytes()
    print(p,h(b),flush=True)
    return json.loads(b),h(b)
unwanted=[home/(run+k) for k in ('','.entry','.issue23','.server23','.grant.json','.occupied24')]
unwanted+=[old/k for k in ('O.event','O.HOLD','O.handover.json')]
unwanted+=[state/k for k in ('WF_HOLD','COORD_HOLD','COORD_INTENT','COMMITMENT','DELIVERY','WF_RETURN','COORD_RETURN','COORD_WAIT','REGISTRAR25','SCHEDULE25','BRIDGE25','BRIDGE25_HOLD','RETURN25','COORD_ALLOCATION','COORD_SETTLED')]
conflicts=[p.name for p in unwanted if os.path.lexists(p)]
print('conflicts',conflicts,'registration',os.path.lexists(old/'O.registration.json'),'ready',os.path.lexists(state/'READY'),flush=True)
need(not conflicts)
r,reg=record(old/'O.registration.json')
a,ready=record(state/'READY')
boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip()
need(boot==r['boot']=='a11acd87-d3ec-4314-b818-3d5377592b66')
need(r['role']=='O' and r['handler']==main and r['handler_sha']=='70766f28aaab060865643c2ea70b664db5634674a464041e22a8c270285985cc')
need(r['manifest']=='ada8ae62927a476b2893e9330c3920c449c2e9fe515e4c707ada18cf4e240976' and r['prepared']=='2956760debc5e922077720e9fe27b5f38a349116714d41b2c5051601cc25b7e0')
need(a['registration']==reg and a['host']=='newslab-server-241' and a['run']==run and a['role']=='01a27483-73bf-7a93-9cc9-e91ebdeb2a23')
pane=subprocess.check_output(['/usr/bin/tmux','-L','WFO1307a01','display-message','-p','-t',run+':','#{session_name} #{pane_pid} #{pane_dead} #{window_panes} #{session_windows} #{pid}'],timeout=8).decode().split()
pid=r['pid']
need(type(pid) is int and pid>1 and pane[:5]==[run,str(pid),'0','1','1'])
p=Path('/proc')/str(pid)
statrow=(p/'stat').read_bytes().rsplit(b')',1)[1].split()
need(p.stat().st_uid==1000090 and statrow[0] not in (b'X',b'Z') and int(statrow[19])==r['starttick'])
cmd=(p/'cmdline').read_bytes()
need(cmd==b''.join(x.encode()+b'\0' for x in [py,'-I','-B',main,layout]) and h(cmd)==r['argv'] and (p/'exe').samefile(py))
need(a['physical']==dict(boot=boot,pid=pid,leader=pid,role=a['role'],server=pane[5],tick=r['starttick'],argv=r['argv'],layout=layout))
sk=(state/'release.sock').lstat()
need(stat.S_ISSOCK(sk.st_mode) and sk.st_uid==1000090 and sk.st_mode&0o077==0)
print('MATCH',json.dumps(dict(physical=a['physical'],command=cmd.split(b'\0')[:-1] and cmd.rstrip(b'\0').decode().split('\0'),uid=sk.st_uid,state=statrow[0].decode(),registered_ns=r['at'],ready_ns=a['at'],socket_mode=oct(stat.S_IMODE(sk.st_mode)),occupied=False),sort_keys=True))
PY
date -Is
