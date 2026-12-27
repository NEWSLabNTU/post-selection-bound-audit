set -eu
cd /home/thsxw
/usr/bin/python3 -I -B -S - <<'WF_ADMIN_ONLY'
import datetime as dt,hashlib,json,os,stat,subprocess as sp,socket,time,sys
from pathlib import Path
FINAL=False
HOME=Path('/home/thsxw')
RUN='WF-O-CL1307-a01'
L=HOME/'WF_O_LINK24'/'state'
S=HOME/'WF_CL1324'/'state'
T=HOME/RUN
B=HOME/(RUN+'.server23')
E=HOME/(RUN+'.entry')
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
GPU='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
C2='4de6718b484deb0579b22f6aa2b05002d1ef049d30a4e264b76fcf1e583c634d'
NEXT='b300ee98766fd336c94d2c76bf71330e62f71759e6dc982ddf8b60defe6aab55'
MH='b1579d569a96ab3f9cebd90c76db4246ea9ef9dedeb45386dca5bab41be1173b'
OWNER='04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8'
REG='268392968dcac2bd166c2daad269da563fec6fdc3a5b773429ad78f0c87c67d5'
READY='b05445bc83edebc55f64d3eb84fb62bec45a6959e6071d30dd80c14c8daf02d7'
BOOT='a11acd87-d3ec-4314-b818-3d5377592b66'
OP='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
COORD='01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
def sha(x):return hashlib.sha256(x).hexdigest()
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def argv(x):return b''.join(str(v).encode()+b'\0' for v in x)
def need(ok):
    if not ok:raise ValueError()
def emit(k,**fields):
    print(k,json.dumps(fields,sort_keys=True,allow_nan=False,separators=(',',':')),flush=True)
def exists(p):return os.path.lexists(p)
seen={}
def read(p):
    if p in seen:return seen[p][0]
    if not exists(p):return None
    st=p.lstat()
    need(p.resolve(strict=True)==p and st.st_uid==1000090 and st.st_nlink==1 and
         stat.S_ISREG(st.st_mode) and stat.S_IMODE(st.st_mode)==0o600 and 0<=st.st_size<=4194304)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        need(os.path.samestat(st,os.fstat(f.fileno())))
        b=f.read(st.st_size+1)
        need(len(b)==st.st_size and st.st_ctime_ns==os.fstat(f.fileno()).st_ctime_ns==p.lstat().st_ctime_ns)
    seen[p]=(b,sha(b))
    return b
def pin(p):return seen[p][1]
def record(p):
    b=read(p)
    if b is None:return None
    v=json.loads(b)
    need(type(v) is dict and wire(v)==b)
    return v
def cmd(*args):
    return sp.check_output(args,stdin=sp.DEVNULL,stderr=sp.DEVNULL,timeout=10).decode().strip()
def admin():
    need(Path.cwd()==HOME and socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()==BOOT)
    emit('OBSERVED',at_ns=time.time_ns(),local=dt.datetime.now().astimezone().isoformat(),final=FINAL,run=RUN,boot=BOOT)
    locks=[L/'BRIDGE25_HOLD',L/'COORD_HOLD',L/'WF_HOLD',B/'HOLD.json',S/'O.HOLD']
    present=[str(x) for x in locks if exists(x)]
    emit('LOCKS',failures=present,common=exists(L/'REGISTRAR25'),issued=exists(HOME/(RUN+'.issue23')/'ACTIVE.json'),
         occupied=exists(HOME/(RUN+'.occupied24')),transfer=exists(L/'COORD_INTENT'),settled=exists(L/'COORD_SETTLED'),
         returned=exists(L/'RETURN25'))
    fmt='|'.join('#{'+k+'}' for k in 'session_name pid pane_id pane_pid pane_dead pane_dead_status pane_dead_signal pane_dead_time session_created session_windows window_panes'.split())
    raw=cmd('/usr/bin/tmux','-N','-L','WFO1307a01','display-message','-p','-t','%3',fmt)
    print(fmt,raw,sep='\n',flush=True)
    a=record(L/'SCHEDULE25')['leader']
    emit('IDENTITY',pid=a['pid'],tick=a['tick'],boot=a['boot'],schedule=pin(L/'SCHEDULE25'),proc_present=exists(Path('/proc/3289404')))
    need(a['pid']==3289404 and a['tick']==16066735 and a['boot']==BOOT)
    need(raw.split('|')[:4]==[RUN+'-coord26c','503573','%3','3289404'])
admin()
WF_ADMIN_ONLY
