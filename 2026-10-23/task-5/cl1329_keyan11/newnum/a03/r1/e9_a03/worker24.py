"""Detached original worker, only for a separately authenticated E9 invocation."""
import sys,os,time,stat,hashlib,resource,signal,json,traceback
from pathlib import Path
from contextlib import contextmanager
BASE=Path(__file__).resolve().parent
ROOT=BASE.parent
sys.path.insert(0,str(BASE))
from leg24 import mark,wait,read,ident,here,link,need,sha
import activation24 as ac
ACTIVE='d8c5308d5bdbe838d547615d78c3e148864661fa21217be7cc6749453ca8bacb'
KIT='226815e53afcc73f20b171b9be0e05a497e851afe078311e4958c9bce7835e0a'
INTERPRETERS={
 '118':('/home/thsxw/cl820/cl823/venv/bin/python','badbe6a9bedb0a7c3ac0effa50119a7b55c20437fb921c67f871052f5d6467b9'),
 '241':('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python','181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')}
def interpreter(host,u):
    path,h=INTERPRETERS[host]
    need((u['python'],u['python_sha'])==(path,h))
    p=Path(path).resolve(strict=True)
    need(stat.S_ISREG(p.lstat().st_mode) and sha(p.read_bytes())==h)
def digest(path):
    st=path.lstat()
    need(path.resolve(strict=True)==path and stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and st.st_nlink==1)
    return sha(path.read_bytes())
def verify_tree(root,pin):
    need(digest(root/'FILES.json')==pin)
    members=json.loads((root/'FILES.json').read_bytes())
    need({p.relative_to(root).as_posix() for p in root.rglob('*') if not p.is_dir()}==set(members)|{'FILES.json'})
    for n,h in members.items():
        p=root/n
        need(root in p.parents and digest(p)==h)
    return members
def restrict(deadline):
    left=deadline-time.time()
    need(left>0)
    signal.signal(signal.SIGALRM,signal.SIG_DFL)
    signal.setitimer(signal.ITIMER_REAL,left)
def fresh(p):
    os.mkdir(p,0o700)
    return os.open(p,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
BIND03={'attempt': 'DenseTNT-CL1329-E9-a03', 'remedy': '3e781c1f711d97f24732b716aba4289f1241881d68b0e1faac59fb23f288a90a', 'remedy_request': '184e0b991453f3884cc33ef55555297fd3afb559ad1100730156306d122ea4ab', 'predecessor': 'fcb85c881950e6a5995c40d1697ff88a3dd87d69ba53fffe7888761762ede270', 'numeric': '99fc5b1425ce971abdc4c9126f0d7758ed22fc9ae0b1e2001d26cb612b9594f1', 'scope': 'E9', 'owner': 'cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c', 'request': '618d2362278b5def271313d58e067619b38c0e3c59490024efe0c9a544c8a036', 'B5': '0eb54f95902b62e6deb5e55e04e1a64d5412337b00f7c082edaf3363c2993073', 'activation': 'd8c5308d5bdbe838d547615d78c3e148864661fa21217be7cc6749453ca8bacb', 'links': '11c599a07895c0ffefb5db11d11a41fda7499086f7671cd659bbd5e09e3d82bd', 'coverage_code': '4f85f89c1862f7437b22f661097a64e2bc7b03126a15893dcce918656f65fc69'}

def fault_context(e):
    seed=view=None
    tb=e.__traceback__
    while tb is not None:
        frame=tb.tb_frame
        if (frame.f_code.co_name=='scoring' and
                Path(frame.f_code.co_filename)==ROOT/'numeric/k6r3/capture19.py'):
            s=frame.f_locals.get('seed')
            if type(s) is int and s in (20261006,20261007,20261008):seed=s
            if tb.tb_next and tb.tb_next.tb_frame.f_code.co_name in ('fit','refit'):
                k=frame.f_locals.get('key')
                if type(k) is str and k in ('F0-29','F0-36-weight6'):view=k
        tb=tb.tb_next
    return dict(seed=seed,view=view)

def run(host,tag):
    need(ROOT==here(host) and ident(read(ROOT/'session'))==tag)
    u=read(ROOT/'session')
    need(all(u[k]==v for k,v in BIND03.items()))
    NUM,ORA=u['numeric'],u['coverage_code']
    need(u['host']==host and u['owner']==ac.OWNER24 and u['request']==ac.REQUEST24)
    need(u['activation']==ACTIVE and u['B5']==ac.RESULT and u['scope']=='E9')
    need(os.environ['TMUX'] and os.environ['TMUX_PANE'] and not os.isatty(0))
    need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and os.environ['CUDA_VISIBLE_DEVICES']=='')
    need('SSLKEYLOGFILE' not in os.environ and all(os.environ[k]=='1' for k in
          ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS')))
    interpreter(host,u)
    need(sys.executable==u['python'])
    by=u['handoff_by'];need(time.time()<u['issue_by']<by and type(by) is int)
    restrict(by)
    ab=ROOT.parent/'DenseTNT_CL1312_AB'
    need(digest(ROOT/'KIT24.json')==KIT)
    kit=read(ROOT/'KIT24.json')
    def checked():
        verify_tree(BASE,u['code'])
        for n,h in kit.items():need(digest(ab/n)==h)
        if host=='241':
            verify_tree(ROOT/'numeric',NUM);verify_tree(ROOT/'oracle',ORA)
        return True
    checked()
    import dependencies24
    dependencies24.bind()
    if host=='241':
        sys.path[:0]=[str(ROOT/'numeric'),str(ROOT/'oracle')]
        import authority24 as au,runtime24 as rt,coverage24
        budget,series,main=au.modules()
    sys.path.extend([str(ab/'code')])
    from bridge import parent19,site18_pc,reader
    import pair24 as pair,custody24 as custody
    from registry_ab import folder
    from profile13 import pinned
    need(pair.LINKS==u['links'])
    for mod in (parent19,site18_pc,reader):
        need(Path(mod.__file__).resolve().parent==BASE/'bridge')
    jid=os.open(ab,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    need(ab.resolve(strict=True)==ab and folder(jid)==u['journal'])
    site18_pc.original(host)
    need(set(u['pairs'])==set(pair.KEYS) and len(set(u['pairs'].values()))==3)
    need(u['seconds']<=86400 and time.time()+u['seconds']>=by)
    for k in ('entry','review','host_identity','environment'):pinned(u[k])
    need(u['entry']==digest(Path(__file__)) and u['environment']==ident([u['python_sha'],u['code'],u['journal'],host]))
    need(u['host_identity']==ident([parent19.site18_pc.HOST[host],os.getuid(),u['journal']]))
    fid=fresh(ROOT/'journal')
    for n in ('incoming','outgoing'):os.mkfifo(ROOT/n,0o600)
    if host=='118':
        payload=dict(rows=pair.origin118(jid))
        records={};acks={}
    else:
        event,p,basis,z,records,acks=pair.receiver241(jid,ACTIVE)
        payload=dict(event=event,numeric=NUM,oracle=ORA)
        need(au.available()>=94*(1<<30))
    offers=parent19.offers_for_binding(host,'E9',u['pairs'],u['seconds'])
    fact=dict(payload,**{k:u[k] for k in ('attempt','host','host_identity','activation','pairs','seconds','entry','environment','code')},
              session=tag,issued_at=time.time(),pid=os.getpid(),offers={k:v.public for k,v in offers.items()})
    mark(ROOT/'facts',fact)
    packet=wait(ROOT/'bound',u['issue_by'])
    g=packet['grant'];pin=packet['pin'];facts=packet['facts']
    need(all(g[k]==v for k,v in BIND03.items()) and g['ruling']==u['owner'])
    need(g['pairs']==u['pairs'] and g['bundle']==u['bundle'])
    need(g['facts'][host]==ident(fact) and facts[host]==fact and pin==ident(g))
    need(g['sessions']=={k:facts[k]['session'] for k in ('118','241')})
    need(g['activation']==ACTIVE and g['handoff_by']==by and g['issue_by']==u['issue_by'])
    need(g['review']==u['review'] and g['attempt']==u['attempt'] and g['prior']=='unspent')
    need(time.time_ns()<g['expires_ns']<=time.time_ns()+230400*10**9)
    need(g['numeric']==NUM and g['coverage_code']==ORA and g['expires_ns']<u['terminal_by']*10**9)
    if host=='241':
        cfg=au.build_cfg(g,pin,p,basis,z)
        cfgpin=ident(cfg)
    else:cfgpin=packet['configuration']
    plans=pair.plans(g,pin,facts,cfgpin)
    source,target,reading=plans
    role=source if host=='118' else target
    observed={n:role[n] for n in ('host','host_identity','scope','attempt','authority','review','entry','environment','evidence','code')}
    observed['user']='thsxw'
    if host=='241':
        decision=au.decision(g,pin,reading)
        resultfd=fresh(ROOT/'restricted')
        coverage=coverage24.create(main,series)
        authority=au.create(decision,reading,cfg,series,main,resultfd,grant=g,pin=pin,coverage=coverage)
        need(ident(cfg)==main.identity(cfg) and set(os.sched_getaffinity(0))==set(g['cpus']))
        def room():
            r=authority.resources(os.getpid(),0)
            need(r['valid_until']>=g['expires_ns'] and all(r[k]>=v for k,v in authority.required.items()))
        room()
    def verify():
        need(ident(g)==pin and checked() and not os.listdir(fid))
        need(ident(read(ROOT/'session'))==tag and ident(read(ROOT/'bound'))==ident(packet))
        if host=='241':room()
        return True
    reg=custody.Registry(fid,host,g,plans,observed,records,acks,verify)
    prepared=dict(authorization=pin,plans=list(map(ident,plans)),configuration=cfgpin,sessions=g['sessions'])
    mark(ROOT/'prepared',prepared)
    go=wait(ROOT/'go',g['issue_by'])
    need(go['prepared']==ident(prepared) and go['grant']==pin and go['both']==['118','241'])
    need(set(go['argv'])=={'118','241'} and go['deadline']==by)
    for h in go['argv'].values():pinned(h)
    verify()
    mark(ROOT/'armed',tag)
    legs=link(ROOT,tag,by,True)
    need(wait(ROOT/'connected',g['issue_by'])==ident(go))
    need(time.time()<g['issue_by'] and verify())
    mark(ROOT/'issued',dict(approval=ident(go),pid=os.getpid(),when=time.time_ns()))
    def delivered():
        mark(ROOT/'handoff',dict(event=tag,headers=reg.received(),plans=prepared['plans'],pid=os.getpid()))
    if host=='118':
        result=parent19.provide118('E9',reg,source,target,reading,observed,offers,legs)
        delivered()
    else:
        class Gated(rt.Execution):
            def cache_ready(self,seconds,peak_kib):
                mark(ROOT/'cache-time',dict(pid=self.pid,at_ns=time.time_ns(),
                     init_seconds=seconds,peak_kib=peak_kib))
            def commit_once(self,attempt,x):
                receipt=super().commit_once(attempt,x)
                mark(ROOT/'decision-time',dict(pid=self.pid,receipt=receipt,
                     init_seconds=x['init_seconds'],group_seconds=x['group_seconds'],peak_kib=x['peak_kib'],
                     first_seconds=x['first_seconds'],estimate_seconds=x['estimate_seconds'],
                     choice=x['choice'],at_ns=x['at_ns']))
                return receipt
            @contextmanager
            def reserve(self,key,s,scope):
                # series19 has completed main.bind, all three checks and Parent.complete().
                if not self.opened:
                    delivered()
                    receipt=wait(ROOT/'relay-accepted',by)
                    need(receipt['go']==ident(go) and receipt['grant']==pin and receipt['eof'] is True)
                    need(receipt['argv']==go['argv'] and receipt['codes']==[0,0] and receipt['source_rc']==0)
                    need(receipt['headers']==reg.received() and receipt['leg241']==ident(read(ROOT/'leg-closed')))
                    need(receipt['until']==by and time.time()<by)
                    need(authority.pid==os.getpid() and self.room(key,self.pid,-1))
                    reg.continue_cpu()
                    restrict(g['expires_ns']/1e9)
                    mark(ROOT/'cpu-independent',dict(accept=ident(receipt),pid=os.getpid(),at=time.time_ns()))
                with super().reserve(key,s,scope):yield
        ctx=Gated(series,main,decision,reading,authority,resultfd)
        result=budget.run241(series,reg,source,target,reading,observed,offers,legs,cfg,ctx,main,authority.coverage,
                             decision,ctx.owner,ctx,ctx.room)
        need(ctx.done==list(ctx.seeds) and len(ctx.steps) in (1,107))
        ctx.write('returned',dict(receipt=result,release=False))
        mark(ROOT/'budget-close',dict(groups=len(ctx.steps),choice=ctx.choice,budget=ctx.record,release=False))
    pinned(result)
    mark(ROOT/'returned',dict(stage=host,receipt=result,journal=reg.complete(),parent=os.getpid(),release=False))
if __name__=='__main__':
    try:run(*sys.argv[1:])
    except BaseException as e:
        mark(ROOT/'fault',dict(kind=type(e).__name__,context=fault_context(e),frames=[[Path(t.filename).name,t.name,t.lineno]
                              for t in traceback.extract_tb(e.__traceback__)],at=time.time_ns()))
        raise SystemExit(1)
