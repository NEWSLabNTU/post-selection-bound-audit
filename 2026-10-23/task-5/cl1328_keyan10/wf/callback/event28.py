"""In-memory WF CPU dispatch. Only the original 241 operator can deliver
the specific authenticated envelope and code through the one-use launch."""
from pathlib import Path
import os,sys,hashlib,json,base64,stat,time,resource,types,socket
HOME=Path('/home/thsxw')
D=HOME/'WF_CPU_CALLBACK28'
BASE=HOME/'WF_CPU_CL1328'
G=2**30
def need(v):
    if not v:raise ValueError('hold')
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def read(p,pin):
    s=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(s.st_mode) and stat.S_IMODE(s.st_mode)==0o600)
    need(s.st_nlink==1 and s.st_uid==1000090)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        a=os.fstat(f.fileno())
        data=f.read()
        b=os.fstat(f.fileno())
    for v in (a,b):need((v.st_dev,v.st_ino,v.st_size,v.st_ctime_ns)==(s.st_dev,s.st_ino,len(data),s.st_ctime_ns))
    need(sha(data)==pin)
    return data
def save(name,v):
    p=D/name
    raw=wire(v)
    with p.open('xb') as f:
        need(f.write(raw)==len(raw))
        f.flush()
        os.fsync(f.fileno())
    fd=os.open(D,os.O_DIRECTORY|os.O_RDONLY)
    try:os.fsync(fd)
    finally:os.close(fd)
    read(p,sha(raw))
    return sha(raw)
def k6():
    # Only the authenticated original. No mmap credit, no credit for file RSS.
    p=Path('/proc/531296')
    def identity():
        st=(p/'stat').read_bytes().rsplit(b')',1)[1].split()
        need(p.stat().st_uid==1000090 and st[0] not in (b'Z',b'X'))
        need(int(st[1])==531294 and int(st[19])==14688333)
    if not p.exists():
        need(not Path('/proc/531294').exists())
        return dict(active=False,increment=0)
    identity()
    marks={k:int(v.split()[0])*1024 for k,v in (l.split(':',1) for l in (p/'status').read_text().splitlines())
           if k in ('VmRSS','RssAnon','RssShmem','VmSwap')}
    need(0<=marks['RssAnon']<=marks['VmRSS']<=32*G and marks['RssShmem']==marks['VmSwap']==0)
    banks={}
    for f in (p/'fd').iterdir():
        try:
            if os.readlink(f)!='/memfd:k6-rows (deleted)':continue
        except FileNotFoundError:continue
        v=f.stat()
        need(os.readlink(f)=='/memfd:k6-rows (deleted)' and stat.S_ISREG(v.st_mode))
        need(v.st_uid==1000090 and v.st_size==9686609744)
        banks[v.st_dev,v.st_ino]=min(v.st_size,v.st_blocks*512)
    identity()
    need(len(banks)==3)
    credit=sum(banks.values())+marks['RssAnon']
    return dict(active=True,anon=marks['RssAnon'],bank=sum(banks.values()),increment=70*G-credit)
def load(name,filename,pin):
    m=types.ModuleType(name)
    m.__file__=str(D/filename)
    if name=='__main__':
        sys.modules[name]=m
        sys.argv=[m.__file__]
    exec(compile(read(D/filename,pin),m.__file__,'exec'),m.__dict__)
    return m
def handle(envelope,pin):
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    need(sha(envelope)==pin and sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(os.getuid()==os.geteuid()==1000090 and socket.gethostname()=='newslab-server-241')
    need(D.resolve()==D and D.stat().st_uid==1000090 and stat.S_IMODE(D.stat().st_mode)==0o700)
    z=json.loads(envelope)
    d=z['order']
    scope=wire(z['scope'])
    need(z['intent']=='SINGLE_WF_CPU_RECEIVE' and d['summary_use']==sha(scope))
    save('start',dict(at=time.time_ns(),pid=os.getpid(),envelope=pin))
    proofs={k:base64.b64decode(v,validate=True) for k,v in z['inputs'].items()}
    need(d['proofs']=={k:sha(v) for k,v in proofs.items()} and d['C2_ruling']==sha(proofs['first_read']))
    need(d['prepared']=='00b8d4e717b01202306deac76c857bc88f46184bed77b8cf12e9fe9c83b08183')
    m=json.loads(read(BASE/'MANIFEST.json',d['manifest']))
    for k,v in m.items():read(BASE/k,v)
    prep=json.loads(read(BASE/'state/prepared.json',d['prepared']))
    need(prep['manifest']==d['manifest'] and prep['issued'] is False)
    g=load('grant28','grant28.py',z['builder'])
    recv=read(HOME/'WF-O-CL1307-a01.server23/received.json',d['receipt'])
    sig=read(HOME/'WF_O_LINK24/state/COORD_SIGNED',d['settled']['COORD_SIGNED'])
    d['settled']['COORD_ENDORSED']=json.loads(sig)['endorsement']
    need(d['settled']['operator_exit']==0 and d['settled']['exit_for']=='final_admin')
    live=k6()
    need(live['active'] or z['k6_closed'])
    need(live['increment']>=0 and live['increment']+z['other']<=d['budget']['other_ram'])
    need(z['other']>=4*G and d['budget']['memory']>=20*G and d['budget']['reserve']>=4*G)
    need(sha(scope)==sha(proofs['table_use']) and z['scope']['receiver']==z['receiver'])
    need(z['scope']['handler']==z['handler'] and z['scope']['first_read']==d['C2_ruling'])
    proofs=g.build(d,proofs,recv,read(BASE/'wf24/WF21.json',g.MAP),read(BASE/'wf24/WF21_static.json',g.STATIC))
    d['proofs']['grant']=sha(proofs['grant'])
    auth=wire(d)
    ap=dict(handler=z['handler'],aggregate=sha(scope),template=sha(auth),first_read=d['C2_ruling'],
            lease=d['proofs']['slot'],O_final=d['proofs']['final_admin'],disposition='BIND_ONE_LIVE_CPU_CHILD')
    save('bound',dict(approved=ap,commit=pin,k6=live,grant=d['proofs']['grant'],at=time.time_ns()))
    read(D/'receive27.py',z['receiver'])
    handler=load('__main__','handler27.py',z['handler'])
    result=handler.consume(ap,auth,proofs,scope)
    record=json.loads(read(BASE/'state/CPU.recipient27',result))
    need(record['downstream_release'] is False and record['use']==sha(scope))
    save('closed',dict(recipient=result,envelope=pin,use=sha(scope),at=time.time_ns()))
