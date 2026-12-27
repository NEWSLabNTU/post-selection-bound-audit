set -eu
export PATH=/usr/bin:/bin LC_ALL=C
/usr/bin/python3 -IBS - <<'PY'
import time,os,socket,datetime,json,subprocess
from pathlib import Path as P
boot='a11acd87-d3ec-4314-b818-3d5377592b66'
jobs={3296663:33203219,3296662:33203207,3296631:33203061}
def require(ok):
    if not ok:raise SystemExit('HOLD identity')
require(socket.gethostname()=='newslab-server-241' and os.geteuid()==1000090)
def stat(d,t):
    s=(d/'stat').read_text().rsplit(')',1)[1].split()
    require(int(s[19])==t and d.stat().st_uid==1000090)
    return s
def read(d,name,keys,mult):
    try:return {k:int(v.split()[0])*mult for k,_,v in (r.partition(':') for r in (d/name).read_text().splitlines()) if k in keys}
    except PermissionError:return {'denied_'+name:True}
def room(mem,d):
    try:
        row,=[s[4:] for s in (d/'cgroup').read_text().splitlines() if s.startswith('0::/')]
        root=P('/sys/fs/cgroup')
        require('..' not in P(row).parts and not P(row).is_absolute())
        p=root/row
        while p!=root:
            for n in ('memory.high','memory.max'):
                if not (p/n).exists():continue
                x=(p/n).read_text().strip()
                if x!='max':mem=min(mem,int(x)-int((p/'memory.current').read_text()))
            p=p.parent
        return mem
    except (OSError,ValueError):return None
def gpu():
    def query(field):
        return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0',field,'--format=csv,noheader,nounits'],stderr=subprocess.DEVNULL,timeout=6,text=True).strip()
    try:
        uuid,free=map(str.strip,query('--query-gpu=uuid,memory.free').split(','))
        require(uuid=='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f')
        rows=query('--query-compute-apps=gpu_uuid').splitlines()
        return [int(free),len(rows) if all(s.strip()==uuid for s in rows) else None]
    except (ValueError,subprocess.SubprocessError,OSError):return None
def sample():
    require(P('/proc/sys/kernel/random/boot_id').read_text().strip()==boot)
    now=datetime.datetime.now().astimezone().isoformat(timespec='milliseconds')
    m=read(P('/proc'),'meminfo',{'MemAvailable','SwapFree'},1024)
    z=dict(at=now,boot=boot,hz=os.sysconf('SC_CLK_TCK'),mem=m,procs={})
    for pid,t in jobs.items():
        d=P('/proc')/str(pid)
        try:
            stat(d,t)
            rec=read(d,'status',{'VmRSS','VmSwap'},1024)
            rec.update(read(d,'io',{'read_bytes','write_bytes','rchar','wchar'},1))
            rec['effective']=room(m['MemAvailable'],d)
            s=stat(d,t)
            rec.update(tick=t,state=s[0],u=int(s[11]),s=int(s[12]))
        except (FileNotFoundError,ProcessLookupError):rec={'gone':True}
        except PermissionError:rec={'denied':True}
        z['procs'][pid]=rec
    z['gpu0_free_MiB_count']=gpu()
    print(json.dumps(z,separators=(',',':')),flush=True)
start=time.monotonic()
sample()
time.sleep(max(0,3-(time.monotonic()-start)))
sample()
PY
