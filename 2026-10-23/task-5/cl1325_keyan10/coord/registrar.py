"""Run only as Research 10's original 241 exclusive scheduler, in a private
tmux pane at actual handoff. No PC channel or background listener.
The scheduler receives the independently authenticated order hash in its
launch environment, outside the 0600 event, and keeps its real GPU reservation
until it reconciles the synchronous return. Failure retains that reservation.
Only the assigned pane PID is late-bound. The worker cannot choose the grant.
"""
import os,sys,stat,hashlib,types,json,base64,time,socket,resource
from pathlib import Path
ROOT=Path('/home/thsxw/WF_COORD25')
BRIDGE='a1fffe05100f8fd2ccc3f51d24735f65be520707beb9cbb3e93c744166a1cddd'
def need(ok):
    if not ok:raise RuntimeError('retain WF-O order')
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def read(p,h):
    s=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(s.st_mode) and stat.S_IMODE(s.st_mode)==0o600)
    need(s.st_uid==1000090 and s.st_nlink==1 and 0<s.st_size<=96*1024**2)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        need(os.path.samestat(s,os.fstat(f.fileno())))
        b=f.read()
        need(os.fstat(f.fileno()).st_ctime_ns==s.st_ctime_ns==p.lstat().st_ctime_ns)
    need(sha(b)==h and len(b)==s.st_size)
    return b
def main():
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    need(sys.flags.isolated and sys.dont_write_bytecode and __debug__ and os.getenv('TMUX_PANE'))
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    st=ROOT.lstat()
    need(ROOT.resolve(strict=True)==ROOT and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o700)
    need(sys.argv==[str(ROOT/'registrar.py')])
    order=os.environ.pop('WFO241_AUTHENTICATED_ORDER')
    raw=read(ROOT/'event25.json',order)
    ev=json.loads(raw)
    need(wire(ev)==raw and set(ev)=={'layout','anchor','decision','originals','allocation'})
    layout=ev['layout']
    pins=json.loads(read(ROOT/'LAYOUT.json',layout))
    need(pins['bridge25.py']==BRIDGE)
    read(ROOT/'registrar.py',pins['registrar.py'])
    p=ROOT/'bridge25.py'
    b=types.ModuleType('wf_bridge25')
    b.__file__=str(p)
    exec(compile(read(p,BRIDGE),str(p),'exec'),vars(b))
    m=b.load(b.SOURCE,b.SEND)
    m.harden()
    op=b.load(ROOT/'original24.py',b.ORIGINAL)
    supply=b.load(ROOT/'supply25.py',b.SUPPLY)
    anchor=wire(ev['anchor'])
    d=ev['decision']
    decision=wire(d)
    original={k:base64.b64decode(v,validate=True) for k,v in ev['originals'].items()}
    need(op.project({k:d[k] for k in op.FIELDS},original)==decision)
    need({k:sha(v) for k,v in original.items()}==d['proofs'])
    a=ev['allocation']
    need(set(a)==set('authority boot owner run anchor decision start until site slot'.split()))
    need((a['authority'],a['boot'],a['owner'],a['run'])==(op.COORD,m.BOOT,op.OWNER,op.RUN))
    need((a['anchor'],a['decision'],a['site'],a['slot'])==(sha(anchor),sha(decision),sha(original['site']),sha(original['slot'])))
    need(type(a['start']) is int and type(a['until']) is int and a['start']<=d['from_ns']<=time.time_ns()<d['until_ns']<=a['until'])
    def authenticate(kind,x,y,z):
        if kind=='MTR06':
            return x==op.GPU and y=={k:original[k] for k in op.MTR} and z==d['arm_receipts']
        return kind=='WF-O' and (x,y,z)==(anchor,decision,original)
    def assign(leader,x,y):
        need((x,y)==(anchor,decision) and read(ROOT/'event25.json',order)==raw)
        need(leader['boot']==a['boot'] and leader['tick']>0 and m.pane(False)==leader['pid'])
        need(time.time_ns()+d['budget']['seconds']*10**9<d['until_ns'])
        assignment=wire(dict(a,pid=leader['pid']))
        h=m.publish('SCHEDULE25',dict(order=order,leader=leader,assignment=sha(assignment)))
        witness=m.parse(m.exact(m.STATE/'SCHEDULE25',h))
        need(witness==dict(order=order,leader=leader,assignment=sha(assignment)))
        return witness['assignment'],assignment
    for k in ('BRIDGE25','REGISTRAR25','SCHEDULE25','RETURN25'):
        need(not os.path.lexists(m.STATE/k))
    intent=m.publish('REGISTRAR25',dict(order=order,parent=os.getpid(),at=time.time_ns()))
    body,reply,pin=b.on_slot(layout=layout,terminal=supply.terminal(),
        decisions={k:original[k] for k in ('full_accept','accept32','release')},
        authenticate=authenticate,other={k:v for k,v in original.items() if k not in op.MTR},
        decision=decision,anchor=anchor,assign=assign)
    receipt=m.parse(m.exact(m.STATE/'RETURN25',pin))
    need(receipt['result']==reply and receipt['parent']['pid']==os.getpid())
    need(reply['body']==sha(wire(body)) and time.time_ns()<d['until_ns'])
    print('O_RECEIVED_ONLY',order,intent,pin,flush=True)
if __name__=='__main__':
    try:main()
    except BaseException:sys.exit(47)
