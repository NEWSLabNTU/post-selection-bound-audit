set -eu
cd /home/thsxw
/usr/bin/python3 -I -B -S - <<'PANE2_ONLY'
import os,sys,re,time,stat,hashlib,socket,subprocess,json,resource
from pathlib import Path
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
H=Path('/home/thsxw')
R='WF-O-CL1307-a01'
L=H/'WF_O_LINK24/state'
S=H/'WF_CL1324/state'
def need(x):
    if not x:raise ValueError()
def emit(label,v):
    print(label,json.dumps(v,separators=(',',':')),flush=True)
def tm(*args):
    return subprocess.check_output(['/usr/bin/tmux','-N','-L','WFO1307a01',*args],stderr=subprocess.DEVNULL,
         stdin=subprocess.DEVNULL,timeout=10).decode('utf-8','replace')
def pane(i,s,pid,dead):
    row=tm('display-message','-p','-t',i,'#{session_name}|#{pid}|#{pane_id}|#{pane_pid}|#{pane_dead}|#{pane_dead_status}|#{pane_dead_signal}|#{pane_dead_time}').strip().split('|')
    need(len(row)==8 and row[:5]==[s,'503573',i,str(pid),str(dead)])
    def num(x):
        return int(x) if re.fullmatch(r'[0-9]{1,16}',x) else None
    status,sig,ts=row[5:]
    if re.fullmatch(r'(?:SIG)?(?:HUP|INT|QUIT|ABRT|SEGV|BUS|TERM|PIPE|KILL|XCPU|XFSZ|ILL|FPE)',sig):sv=sig
    else:sv=num(sig)
    emit(i,dict(pid=pid,dead=dead,status=num(status),signal=sv,dead_time=num(ts)))
def pinned(p,h):
    st=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==1000090)
    need(stat.S_IMODE(st.st_mode)==0o600 and 0<st.st_size<16384)
    need(hashlib.sha256(p.read_bytes()).hexdigest()==h and p.lstat().st_ctime_ns==st.st_ctime_ns)
def locks():
    names='REGISTRAR25 SCHEDULE25 BRIDGE25 BRIDGE25_HOLD RETURN25 COORD_INTENT COORD_HOLD WF_HOLD COMMITMENT DELIVERY WF_RETURN COORD_RETURN COORD_WAIT COORD_SIGNED COORD_ALLOCATION COORD_ENDORSED COORD_SETTLED'.split()
    p=[L/k for k in names]+[S/k for k in ['O.HOLD','O.event','O.handover.json']]+[H/(R+k) for k in ('.issue23','.occupied24','.grant.json','.server23','.entry','')]
    found=[]
    for path in p:
        try:path.lstat()
        except FileNotFoundError:continue
        found.append(path.name)
    emit('LOCKS',dict(checked=len(p),present=found))
def traces():
    buf=tm('capture-pane','-p','-J','-S','-','-t','%2')
    safe=set('registrar.py bridge26.py contract26.py send24.py site24.py issuer24.py server23.py server26.py event26.py bind_pc.py receipts.py event23.py cpu23.py subprocess.py pathlib.py __init__.py posixpath.py genericpath.py socket.py zipfile.py decoder.py threading.py selectors.py'.split())
    def cls(x):
        return x if re.fullmatch(r'[A-Z][A-Za-z0-9_]{0,60}(?:Error|Exception|Exit|Interrupt|Expired|Warning)',x) else 'UNCLASSIFIED'
    def row(name,n):
        b=Path(name).name
        return [b if b in safe else 'OTHER',n] if type(n) is int and 0<n<=100000 else ['OTHER',None]
    out=[]
    for ln in buf.splitlines():
        v=ln.strip()
        if v.startswith('WF26B_ADMIN_FAULT '):
            try:
                _,typ,body=v.split(' ',2)
                loc=[row(n,i) for n,_,i in json.loads(body)[:24]]
                out.append(['ADMIN',cls(typ),loc])
            except Exception:out.append(['ADMIN_UNPARSED'])
        elif re.match(r'^File "[^"]+", line [0-9]+',v):
            m=re.match(r'^File "([^"]+)", line ([0-9]{1,6})\b',v)
            if m:out.append(['FRAME',row(m[1],int(m[2]))])
        elif cls(v.split(':',1)[0])!='UNCLASSIFIED':
            out.append(['EXCEPTION',cls(v.split(':',1)[0])])
    emit('NORMALIZED',out[:32])
phase='IDENTITY'
try:
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()=='a11acd87-d3ec-4314-b818-3d5377592b66')
    emit('AT_NS',time.time_ns())
    phase='PANE2'
    pane('%2',R+'-coord26',2979329,1)
    phase='NORMALIZE'
    traces()
    phase='LOCKS'
    locks()
    phase='ORIGINAL'
    pane('%1',R+'-coord',2548266,1)
    pane('%0',R,503574,0)
    pinned(S/'O.registration.json','268392968dcac2bd166c2daad269da563fec6fdc3a5b773429ad78f0c87c67d5')
    pinned(L/'READY','b05445bc83edebc55f64d3eb84fb62bec45a6959e6071d30dd80c14c8daf02d7')
    emit('ORIGINAL_PINS',True)
except BaseException:
    emit('UNCONFIRMED',phase)
    sys.exit(3)
PANE2_ONLY
