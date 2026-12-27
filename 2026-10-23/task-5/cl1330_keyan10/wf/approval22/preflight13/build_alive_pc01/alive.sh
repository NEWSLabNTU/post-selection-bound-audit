set -euo pipefail
nvidia-smi --help >/dev/null
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES=''
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'WF_LIVE_ONLY'
import os,sys,socket,time,stat,hashlib,json
from pathlib import Path
UID=1000090
R=Path('/home/thsxw/wf_nuplan_7b_241_a01')
A=R/'authority'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
ORDER='26ffa7bcb4ad0206b18ed043b24a0584a491353e0baa33f6cc928c65cc2bddd8'
PID=3968008
START=1797914864538494804
ISSUE='WF7B241_BUILD_A01'
TX='dfd6f45f26e21eb6319144c2d8ad9896a7edb8e22fb50c2d2426efa9b4bbbdb5'
SPENT='e285a8ba84380249b83e28c068a7dc6e1cdf896164015727079c4cc607ddd6df'
ACCESS='3d775e4c117fd1184c85e698122dc312307cc1dd89d51cc1131e868c953afcdc'
def need(t):
    if not t:raise ValueError()
def pack(z):return json.dumps(z,sort_keys=True,separators=(',',':')).encode('ascii')
def digest(b):return hashlib.sha256(b).hexdigest()
def identity(p):
    a=p.lstat()
    need(stat.S_ISDIR(a.st_mode) and a.st_uid==UID and a.st_dev==2065 and p.resolve(strict=True)==p)
    return a
def admin():
    need(socket.gethostname()=='newslab-server-241' and os.geteuid()==os.getuid()==UID)
    need(sys.executable==PY and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode)
    root=identity(R)
    need(root.st_ino==34294090 and stat.S_IMODE(root.st_mode)==0o700)
    identity(A)
    for p in (A/'build01.hold',A/'first241.build.hold.json',R/'build.stop.json',A/'build01.ready'):
        try:p.lstat()
        except FileNotFoundError:continue
        raise ValueError()
    began=pack(dict(order=ORDER,placement=TX,session=ISSUE,pid=PID,began_ns=START))
    for p,h in ((A/'build01.began',digest(began)),(R/'build.access.json',ACCESS),(A/'first241.build.spent.json',SPENT)):
        st=p.lstat()
        need(stat.S_ISREG(st.st_mode) and st.st_uid==UID and st.st_nlink==1 and st.st_dev==2065)
        with p.open('rb') as f:
            need(os.path.samestat(os.fstat(f.fileno()),st) and digest(f.read())==h)
def unpack(data,pid):
    n,sep,rest=data.partition(b' (')
    need(sep and int(n)==pid)
    a=rest.rsplit(b') ',1)[1].split()
    state=a[0].decode('ascii')
    need(state in ('S','R','D','I','T','t'))
    return (int(a[1]),int(a[3]),int(a[19]),state,int(a[11])+int(a[12]))
def one(pid,parent,minimum,stage=False):
    # Same executable and current directory identity only. No arguments or paths emitted.
    top=Path('/proc')/str(pid)
    need(top.stat().st_uid==UID)
    row=unpack((top/'stat').read_bytes(),pid)
    need(row[1]==PID and row[2]>=minimum and (parent is None or row[0]==parent))
    need(os.path.samefile(top/'exe',PY))
    cur=identity(R/'s14work' if stage else R)
    need(os.path.samestat(cur,(top/'cwd').stat()))
    return row
def children(pid):
    data=(Path('/proc')/str(pid)/'task'/str(pid)/'children').read_bytes()
    return tuple(sorted(int(n) for n in data.split()))
def snapshot(hz):
    admin()
    watch=one(PID,None,1)
    age=time.clock_gettime_ns(time.CLOCK_BOOTTIME)-watch[2]*10**9//hz
    born=time.time_ns()-age
    need(START-90*10**9<=born<=START+10**9)
    meter,=children(PID)
    m=one(meter,PID,watch[2])
    u,v=children(meter)
    need(u!=v)
    branches=[]
    for p in (u,v):
        a=one(p,meter,m[2])
        branches.append((p,a,children(p)))
    branches.sort(key=lambda x:len(x[2]))
    (sampler,s,none),(phase,f,ends)=branches
    need(not none and len(ends)==1)
    writer,=ends
    g=one(writer,phase,f[2],True)
    need(len(set((PID,meter,sampler,phase,writer)))==5)
    need(children(phase)==ends and children(meter)==(u,v) and children(PID)==(meter,))
    return time.time_ns(),((PID,watch),(meter,m),(phase,f),(writer,g)),(sampler,s[:3])
def run():
    hz=os.sysconf('SC_CLK_TCK')
    need(hz>0)
    t,x,s=snapshot(hz)
    time.sleep(2)
    u,y,r=snapshot(hz)
    admin()
    need(s==r and t<u and len(x)==len(y)==4)
    out={}
    for role,(p,a),(q,b) in zip(('watch','meter_parent','phase','S14'),x,y):
        need(p==q and a[:3]==b[:3] and b[4]>=a[4])
        out[role]=dict(states=[a[3],b[3]],cpu_delta_ns=(b[4]-a[4])*10**9//hz)
    return dict(same_chain=True,observed_ns=[t,u],roles=out)
if __name__=='__main__':
    try:answer=run()
    except Exception:
        print(pack(dict(same_chain=False,observed_ns=[time.time_ns()],status='UNKNOWN')).decode())
        raise SystemExit(2)
    print(pack(answer).decode())
WF_LIVE_ONLY
