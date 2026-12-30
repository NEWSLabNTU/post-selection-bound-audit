from pathlib import Path
from hashlib import sha256
import sys,types,ast,os,subprocess,time,contextlib
OUT=Path(__file__).resolve().parent
D=OUT.parent
T=D.parents[11]
def eq(k,v,w):
    print(k,'observed',v,'expected',w,flush=True)
    if v!=w:raise AssertionError(k)
def digest(b):return sha256(b).hexdigest()
def read(p,pin):
    v=p.read_bytes()
    if digest(v)!=pin:raise AssertionError(p.name)
    return v
def mod(p,b):
    m=types.ModuleType(p.stem)
    m.__file__=str(p)
    sys.modules[m.__name__]=m
    exec(compile(b,str(p),'exec'),vars(m))
    return m
def local(n,pin):return mod(D/n,read(D/n,pin))
z=read(D/'records/zero.txt','dfcdb49eeb018908739994a73aa4b5bb641da86aefa211e436d1c0fd268b3674').decode('utf-8-sig').splitlines()
def source(i):
    row,=[x for x in z if x.startswith('C%d | sha | '%i)]
    _,_,rel,pin=row.split(' | ')
    p=T/rel[3:]
    return p,read(p,pin)
def raw(i):return source(i)[1]
M=local('control_joint.py','c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e')
plan=read(D/'PLAN.txt','a0c8a97d005fde9c7175245f912bba37f26a33aec53b836972c2a423060f7cef')
EPOCH='pipe-fixture'
N=2933
def sample(k):return bytes([k+1])*N
def child():
    # Only the two actual anonymous handles inherited by this fresh process.
    if os.name=='nt':
        import msvcrt
        for name,flags in [('P12Q_SEND',os.O_WRONLY),('P12Q_RECEIVE',os.O_RDONLY)]:
            fd=msvcrt.open_osfhandle(int(os.environ[name]),flags|os.O_BINARY)
            os.environ[name]=str(fd)
    B=mod(*source(7307))
    body,=[f for f in ast.parse(raw(4847)).body if getattr(f,'name','')=='_blocks']
    ns={'need':B.need}
    exec(compile(ast.Module(body=[body],type_ignores=[]),'reader_n.py','exec'),ns)
    # Loaded client is the actual pinned embedded copy. No grant or lease.
    C=M.Bound(raw(7268),M.CLIENT,raw(7269))
    I=mod(D/'issuer_n.py',C.render('/transport-fixture',digest(plan),EPOCH))
    g=dict(epoch=EPOCH,request_sha=I.REQUEST,admitted_ns=time.time_ns(),valid_until_ns=2**63-1,
           proofs={},files={},reference=str(D/'PLAN.txt'),reference_sha=digest(plan),
           landing=str(D/'zero.py'),landing_sha=digest((D/'zero.py').read_bytes()))
    g['proofs']=g['files']={r:{'sha256':digest(sample(k))} for k,r in enumerate(I.ROLES)}
    client=I.from_parent(EPOCH,I.REQUEST)
    try:
        with I.session(client):
            cap=I.Issued(g,client)
            c=object.__new__(B.Custody)
            c.cap,c.epoch,c.active,c.failed,c.saved=cap,EPOCH,True,False,False
            c.started,c.closed=set(),set()
            c.pins={r:v['sha256'] for r,v in g['files'].items()}
            previous=cap.seq
            ob=c.audit()
            shadow=object.__new__(I.Issued)
            shadow.g,shadow.epoch,shadow.seq=dict(g,admitted_ns=0),cap.epoch,previous
            print('admission',g['admitted_ns'],'snapshot',ob['at_ns'],'zero deadline',86400*10**9,flush=True)
            try:shadow.check(ob)
            except ValueError as exc:observed=str(exc)
            else:observed='accepted'
            eq('zero admission',observed,'observer')
            streams=[]
            for k,r in enumerate(I.ROLES):
                if r.startswith('stream/'):
                    streams.append((k,r,ns['_blocks'](c.open_member,r,c.pins[r],[('k',0,1,None,None)],N)))
                    continue
                # No synthetic manifest validation or business semantics here.
                c.audit()
                with cap.open_readonly(r,c.pins[r]) as f:
                    c.started.add(r)
                    eq('admin-free fixture bytes',f.read()==sample(k),True)
                c.closed.add(r)
                c.audit()
            eq('lazy at construction',len(client.started),6)
            for k,r,it in streams:
                eq('first block',next(it)==('k',sample(k)),True)
                eq('client live',r in client.started and r not in client.closed,True)
                eq('exhaustion',next(it,None),None)
            c.retain_in_domain(dict.fromkeys(B.ORDER))
            c.counts(last=True)
            eq('final',(cap.final,client.stopped,len(client.closed)),(True,True,9))
    except (BrokenPipeError,EOFError,OSError) as exc:
        eq('failure before last',(client.stopped,cap.active,cap.final,c.failed,len(client.closed)),(True,False,False,True,8))
        print('pipe failure',type(exc).__name__,flush=True)
        return 23
    return 0

def run(bad):
    parent=mod(*source(7269))
    wire=mod(*source(7268))
    events=mod(*source(4708))
    case='changed' if bad else 'good'
    room=OUT/'records'/case
    room.mkdir()
    files={}
    for k,r in enumerate(wire.ROLES):
        p=room/str(k)
        with p.open('xb') as f:f.write(sample(k))
        with p.open('rb') as f:ident=parent.physical_id(f.fileno())
        files[r]=dict(path=str(p),sha256=digest(sample(k)),id=list(ident))
    journal=[]
    def keep(*xs):
        journal.append(xs)
        print(case,*xs,flush=True)
        if bad and xs==('request','close',wire.ROLES[-1]):
            with (room/'8').open('ab') as f:f.write(b'+')
        return True
    pool=parent.Handles(events,wire,files,(os.getpid(),time.time_ns()),keep)
    fault=None
    log=room/'child.txt'
    with contextlib.ExitStack() as stack:
        rx,ctx=parent._channel(stack)
        crx,tx=parent._channel(stack)
        ends=ctx.fileno(),crx.fileno()
        kwargs={}
        if os.name=='nt':
            import msvcrt
            exposed=[msvcrt.get_osfhandle(fd) for fd in ends]
            si=subprocess.STARTUPINFO()
            si.lpAttributeList={'handle_list':exposed}
            kwargs.update(startupinfo=si,creationflags=subprocess.CREATE_NO_WINDOW)
            for handle in exposed:os.set_handle_inheritable(handle,True)
        else:
            exposed=ends
            kwargs.update(pass_fds=ends)
        env=dict(os.environ,P12Q_SEND=str(exposed[0]),P12Q_RECEIVE=str(exposed[1]))
        with log.open('xb') as out:
            try:
                proc=subprocess.Popen([sys.executable,'-IB','-X','utf8',__file__,'child'],
                    stdin=subprocess.DEVNULL,stdout=out,stderr=subprocess.STDOUT,env=env,
                    close_fds=True,**kwargs)
            finally:
                ctx.close()
                crx.close()
        try:
            session=parent.Session(pool,proc.pid,EPOCH,parent.REQUEST)
            def snapshot(i,last):
                # Transport fixture from live synthetic ledger. No authority emulation.
                now=time.time_ns()
                return dict(epoch=EPOCH,request_sha=parent.REQUEST,pid=proc.pid,current=True,
                        includes_children=True,sequence=i,at_ns=now,expires_ns=now+60*10**9,
                        members=dict(pool.log.members),closed=dict(pool.log.closed),
                        **dict.fromkeys(wire.COUNTS,0))
            while not session.last:
                session.reply(rx.fileno(),tx.fileno(),snapshot)
        except Exception as exc:
            fault=(type(exc).__name__,str(exc))
            print('transport exception',fault,flush=True)
        finally:
            stack.close()
            if pool.active:pool.discard()
            rc=proc.wait(timeout=20)
            print(case,'child pid',proc.pid,'status',rc,log.read_text(encoding='utf8'),flush=True)
    eq(case+' exit',rc,23 if bad else 0)
    eq('fault',fault,('ValueError','failed-close') if bad else None)
    eq('open/close/active',(len(pool.log.members),len(pool.log.closed),len(pool.active)),(9,8 if bad else 9,0))
    eq('parent stop',(session.failed,session.last),(bad,not bad))
    eq('last',sum(x[0]=='worker' and x[2]=='last' for x in journal),int(not bad))
    eq('actual close error',sum(x[0]=='physical' and x[1].kind=='close' and x[1].error!=0 for x in journal),int(bad))
    eq('rejection',sum(x[0]=='rejected' for x in journal),int(bad))
    if not bad:pool.log.complete()

def main():
    eq('zero',z[-1],'RESULT: PASS')
    print('platform',sys.platform,sys.version)
    I=local('issuer_joint.py',M.BASE)
    class Marker:
        stopped=False
        def stop(self):self.stopped=True
    m=Marker()
    try:
        with I.session(m):raise RuntimeError('before-object')
    except RuntimeError as e:eq('pre-object',str(e),'before-object')
    eq('cleanup',m.stopped,True)
    B=local('bundle.py','b871482ba72390718a60907699072d66fbca3ae85d892422eb6522c71cc97e48')
    parts=dict(software=raw(1214),kit=raw(1575),join=raw(6714),control=Path(M.__file__).read_bytes())
    outer=B.build(parts)
    eq('original outer',digest(outer),'1728793e5e766df2b39c1456cfca0354e596de6cfac8ac884e2735696f932f69')
    O=mod(D/'outer.py',read(D/'outer.py',digest(outer)))
    eq('installer',callable(O.install),True)
    eq('installed split',tuple(map(len,O.load(O.D/'software.py',O.SOFT)['split'](raw(1211)))),(55,5))
    eq('exact software',O.PARTS['software']==raw(1214),True)
    try:B.build(dict(parts,software=parts['software']+b'!'))
    except ValueError as exc:reason=str(exc)
    else:reason='accepted'
    eq('helper mutation',reason,'software')
    for k,b in [*parts.items(),('outer',outer),('client',raw(7268)),('parent',raw(7269)),('issuer_template',(D/'issuer_joint.py').read_bytes())]:
        print('ordinary bytes',k,len(b),digest(b))
    run(False)
    run(True)
    print('RESULT: PASS')
if __name__=='__main__':
    if sys.argv[1:]==['child']:raise SystemExit(child())
    main()
