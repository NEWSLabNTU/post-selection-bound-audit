"""WF 241 original operator only. No CLI, no standalone grant.
Call inside a verified single-threaded handler, after separate first-read and
aggregate approval. The independent coordinator retains the slot through wait.
"""
import json,os,socket,time,math,base64,hashlib,stat,sys,types
from pathlib import Path
HOME=Path('/home/thsxw')
BASE=HOME/'WF_CPU_CL1327'
STATE=BASE/'state'
RUN='WF-MAIN-CL1313-a01'
ROOT=HOME/RUN
RECORD=HOME/(RUN+'.server23')
MAN='fdb2170a523ddc22dd1e39cefb5443a7e1097f1e1a28708202142feeb66ceb28'
SEEDS=[20261006,20261007,20261008]
KEYS=['B','W3','B_minus_W3','W4','N6_S0','W2','W1','S_S0']
def need(v):
    if not v:raise ValueError('hold')
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(d):return (json.dumps(d,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def num(v):return type(v) in (float,int) and math.isfinite(v)
def read(p,h):
    s=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(s.st_mode) and s.st_uid==1000090 and
         stat.S_IMODE(s.st_mode)==0o600 and s.st_nlink==1)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        b=f.read()
        a=os.fstat(f.fileno())
        need((a.st_dev,a.st_ino,a.st_ctime_ns,len(b))==(s.st_dev,s.st_ino,s.st_ctime_ns,s.st_size))
    need(sha(b)==h)
    return b
def parsed(p,h):return json.loads(read(p,h))
def save(name,data):
    p=STATE/name
    raw=wire(data)
    with p.open('xb') as f:
        need(f.write(raw)==len(raw))
        f.flush()
        os.fsync(f.fileno())
    fd=os.open(STATE,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
    read(p,sha(raw))
    return sha(raw)
def pairs(a):
    d=dict(a)
    need(len(d)==len(a))
    return d
def project(wait_pin,plan):
    for p in (ROOT/'HOLD.json',RECORD/'HOLD.json',STATE/'CPU.HOLD'):
        need(not os.path.lexists(p))
    r=parsed(RECORD/'internal_wait.json',wait_pin)
    need(r['downstream_release'] is False and r['waits']['shell_rc']==r['waits']['outer_rc']==0)
    a=parsed(ROOT/'internal.json',r['internal'])
    need(a['plan']==plan and a['downstream_release'] is False and len(set(a['exits']))==len(a['exits'])==5)
    peaks=[]
    prior=plan
    for i,seed in enumerate([None,*SEEDS,None]):
        role='seed' if seed else ('pool' if i else 'prelabel')
        path=ROOT/('WF-MAIN-CL1313-%02d-a01'%(seed%100) if seed else role)
        x=parsed(path/'exit.json',a['exits'][i])
        w=parsed(path/'wait.json',x['wait'])
        c=parsed(path/'commit.json',x['commit'])
        st=parsed(path/'start.json',c['start'])
        need(st['index']==i and st['previous']==c['previous']==prior and st['plan']==c['plan']==plan)
        need(w['rc']==x['rc']==0 and w['start']==c['start'] and w['pid']==x['pid']==c['pid'])
        need(st['parent']==w['parent']==c['parent'] and st['at']<=c['at']<=w['at'])
        need(c['role']==role and c['seed']==seed)
        v=c['hwm_kib_at_commit']
        need(type(v) is int and v>0)
        peaks.append(v)
        prior=a['exits'][i]
    def item(label):
        name=label+'.json'
        return parsed(path/'private'/name,c['files'][name])
    cen=item('CENSUS')
    need([cen[k] for k in ('eligible','exceptions','scored')]==[5867,9,5858])
    cov=[]
    for s in SEEDS:
        v=cen['counts'][str(s)]
        need(len(v)==4 and all(type(n) is int and 0<=n<=5858 for n in v) and sum(v[:2])==5858)
        cov.append(v)
    need(cov[0]==cov[1]==cov[2])
    _,(ok,delta,ref,mm),mu,gg=item('THRESHOLD_PRIVATE')
    rows,g,_=item('CORE_PRIVATE')
    gates={k:pairs(v) for k,v in pairs(g).items()}
    need(gg==g and set(gates)==set(SEEDS))
    for d in gates.values():
        need(set(d)=={'n','point','low','high','pass'} and type(d['n']) is int)
        need(all(d[k] is None or num(d[k]) for k in ('point','low','high')))
        need(d['pass'] is (num(d['high']) and d['high']<0))
    need(ok==[s for s in SEEDS if gates[s]['pass']] and ref==(20261007 if not ok or 20261007 in ok else min(ok)))
    need(num(mu) and mm==mu*.01 and (num(delta) if len(ok)>1 else delta is None))
    groups=[[s] for s in ok]+([ok] if len(ok)>1 else [])
    need(len(rows)==8*len(groups))
    for i,row in enumerate(rows):
        need(len(row)==10 and row[:5]==['WF','F0-36','mm',groups[i//8],KEYS[i%8]])
        need(all(num(v) for v in row[5:8]) and row[6]<=row[7] and row[9]==(delta if len(row[3])>1 else None))
        need(row[8] is None or (type(row[8]) is str and len(row[8])<=100))
    native=item('NATIVE_DESCRIPTIVE')
    supp=native['support']
    need([s for s,_ in supp]==SEEDS)
    for s,v in supp:
        need(v is None or (len(v)==3 and all(type(n) is int and n>=0 for n in v) and sum(v)==5858))
    arms=native['rows']
    need([[r[0],r[1]] for r in arms]==[[s,k] for s in SEEDS+(['eligible_mean'] if len(ok)>1 else []) for k in ('S0','S_ADE_native')])
    for row in arms:
        need(len(row)==7 and row[2] in ('ok','failed_gate','native_check','selection_check','incomplete'))
        need((row[3]==5858 and all(num(v) and v>=0 for v in row[4:])) if row[2]=='ok' else row[3:]==[None]*4)
    extra=pairs(pairs(item('SUPPLEMENT_PRIVATE'))['gain21_tables'])
    side=extra['W2_side_mm']
    app=extra['gain_appendix_mm']
    for table,n in [(side,6),(app,10)]:
        need(len(table)==len(groups))
        for ix,row in enumerate(table):
            need(len(row)==n and row[:3]==['WF36',groups[ix],'mm'] and all(num(v) or v is None for v in row[3:]))
    return dict(coverage=cov,gates=gates,threshold=[ok,delta,ref,mm,mu],core=rows,
                native=arms,support=supp,W2_side_mm=side,gain_appendix_mm=app,commit_hwm_kib=peaks)

PREP='5ceaff8860179b92b8044040bb2223fdee55ca8de63b0f6fc7c85d6808b69dcb'
def send(sock,b):
    need(0<len(b)<=16777216)
    sock.sendall(len(b).to_bytes(4,'big')+b)
def take(sock,n):
    need(0<n<=16777216)
    out=bytearray()
    while len(out)<n:
        piece=sock.recv(n-len(out))
        need(piece)
        out+=piece
    return bytes(out)
def recv(sock):return take(sock,int.from_bytes(take(sock,4),'big'))
def child(sock,ppid,handler):
    need(os.getppid()==ppid)
    m=parsed(BASE/'MANIFEST.json',MAN)
    hook=types.ModuleType('original_hook')
    src=read(BASE/'wf24/hook24.py',m['wf24/hook24.py'])
    exec(compile(src,'hook24.py','exec'),hook.__dict__)
    reg=hook.register_parent('CPU',MAN,PREP,handler)
    send(sock,reg.encode())
    msg=json.loads(recv(sock))
    raw=base64.b64decode(msg['decision'],validate=True)
    proofs={k:base64.b64decode(v,validate=True) for k,v in msg['proofs'].items()}
    need(os.getppid()==ppid)
    result=hook.dispatch('CPU',MAN,PREP,reg,msg['pin'],raw,proofs)
    need(result['downstream_release'] is False)
    send(sock,result['internal_wait'].encode())

def on_owned_event(handler,receiver,authorize,aggregate_use,approval_pin):
    """In the original single-threaded 241 issuer only. Caller verifies both
    releases before registration, retains its exclusive lease and supplies
    an independent live adjudicator. No authority via arguments to a shell."""
    import resource
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(len(list(Path('/proc/self/task').iterdir()))==1)
    need(not any(k.split('.')[0] in ('wf24','wf16') for k in sys.modules))
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    read(Path(__file__),receiver)
    read(Path(sys.modules['__main__'].__file__),handler)
    need(sha(aggregate_use)==approval_pin)
    use=json.loads(aggregate_use)
    need(use['scope']=='WF_SUMMARY_ONLY' and use['run']==RUN and use['prepared']==PREP and
         use['manifest']==MAN and use['receiver']==receiver and use['handler']==handler)
    need(use['expiry_ns']>time.time_ns())
    ppid=os.getpid()
    parsed(STATE/'prepared.json',PREP)
    save('CPU.parent27',dict(handler=handler,receiver=receiver,use=approval_pin,pid=ppid))
    left,right=socket.socketpair()
    pid=os.fork()
    if pid==0:
        try:
            left.close()
            with right:child(right,ppid,handler)
        except BaseException:os._exit(47)
        os._exit(0)
    right.close()
    try:
        with left:
            reg=recv(left).decode('ascii')
            facts=parsed(STATE/'CPU.registration.json',reg)
            need(facts['pid']==pid and facts['handler_sha']==handler)
            raw,pin,proofs=authorize(pid,reg,facts)
            a=json.loads(raw)
            need(sha(raw)==pin and a['registration']==reg and a['summary_use']==approval_pin)
            need(use['first_read']==sha(proofs['first_read']) and use['expiry_ns']>=a['until_ns'])
            grant=json.loads(proofs['grant'])
            save('CPU.accept27',dict(registration=reg,decision=pin,use=approval_pin,at=time.time_ns()))
            enc=lambda v:base64.b64encode(v).decode('ascii')
            send(left,wire(dict(decision=enc(raw),pin=pin,proofs={k:enc(v) for k,v in proofs.items()})))
            wait=recv(left).decode('ascii')
            need(not left.recv(1))
    finally:
        seen,status,usage=os.wait4(pid,0)
        save('CPU.exit27',dict(pid=seen,rc=os.waitstatus_to_exitcode(status),hwm_kib=usage.ru_maxrss,at=time.time_ns()))
    need(seen==pid and status==0 and use['expiry_ns']>time.time_ns())
    summary=project(wait,grant['plan_sha'])
    need(use['expiry_ns']>time.time_ns())
    return save('CPU.recipient27',dict(summary=summary,use=approval_pin,internal_wait=wait,
                decision=pin,downstream_release=False,at=time.time_ns()))
