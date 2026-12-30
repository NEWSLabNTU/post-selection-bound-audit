"""DenseTNT T3. Callable by the trusted holder only. No standalone CLI or default grant.
The holder pins this file and the runtime and guards the existing unique root for
the entire invocation. A review and an independent private readback are mandatory.
"""
from pathlib import Path
import importlib,inspect,json,multiprocessing,os,stat,sys,time
import route_30h as R
from route_30h import MODEL, ARMS, Stop, admission, digest, need, pin, wire

HERE=Path(__file__).resolve().parent
REPO=HERE.parents[2]
ROUTE='c3adaaeaa7c1a372856a5e7f17a1388dec9cc4e18651fa1112f8366675f6e298'
WR='04d531e3a355d53c6ecfadad2eb30b43ee927c420c34db949b7f5cfcc15b1783'
MODULES={
    'shared_j':('aux_dt_28j','81c8150c3e85995b9471211db2c39877a520c8821882825bc4eb98fe540c85bb'),
    'w11_j':('aux_dt_28j','32324de7464770f506fc11a859f29dd5f6588cb66b067efb368338677193955a'),
    'ports_j':('aux_dt_28j','c84dd3448341aff8e2e82c0e038fe0b6b9ae3ef6ab6d7d41147b08913929120f'),
    'members_k':('aux_dt_28k','c885ec6576d16ade896bd7d0a15a4021d96a8a9c67562dd7571e185e2407489b'),
    'subset_k':('aux_dt_28k','b8ffc5c0d6f229cf1e998eac883dff98180d4de5d2a9900dab19cf5d882668c4'),
}


def _programs(attach,p):
    # Attach is a trusted, import-safe entry point, not an object carrying inputs.
    need(inspect.isfunction(attach) and attach.__qualname__==attach.__name__
         and attach.__module__ not in ('__main__','__mp_main__'),'factory')
    m=sys.modules[attach.__module__]
    need(getattr(m,attach.__name__) is attach
         and Path(attach.__code__.co_filename).resolve()==Path(m.__file__).resolve()
         and digest(Path(m.__file__).read_bytes())==p.provider_sha,'factory-file')
    need(Path(R.__file__).resolve()==HERE/'route_30h.py' and
         digest(Path(R.__file__).read_bytes())==ROUTE,'route-file')
    for name,(directory,sha) in MODULES.items():
        path=REPO/directory/(name+'.py')
        need(path.resolve()==path and digest(path.read_bytes())==sha,'receiver-file')
    return digest(wire((digest(Path(__file__).read_bytes()),ROUTE,MODULES,WR,
                        p.provider_sha,attach.__module__,attach.__name__)))


def _receiver():
    old=sys.path[:]
    try:
        sys.path[:0]=list(dict.fromkeys(str(REPO/v[0]) for v in MODULES.values()))
        mods={name:importlib.import_module(name) for name in MODULES}
        for name,mod in mods.items():
            need(Path(mod.__file__).resolve()==REPO/MODULES[name][0]/(name+'.py'),'module')
        need(mods['shared_j'].T3==ARMS,'roles')
        return mods['subset_k'].Receiver,mods['members_k'].Inputs,mods['shared_j'].equal
    finally:
        sys.path[:]=old


def _root(root):
    root=Path(root)
    s=root.lstat()
    need(root.is_absolute() and root.resolve()==root and stat.S_ISDIR(s.st_mode)
         and not getattr(s,'st_file_attributes',0)&1024,'root')
    if os.name=='posix':
        need(s.st_uid==os.geteuid() and not s.st_mode&0o077,'protection')
    return [s.st_dev,s.st_ino]


def _sync(folder):
    if os.name=='posix':
        fd=os.open(folder,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def _read(d,key):
    path=d/key
    s=path.lstat()
    need(stat.S_ISREG(s.st_mode) and s.st_nlink==1 and path.resolve()==path
         and 0<s.st_size<=65536,'receipt-file')
    raw=path.read_bytes()
    v=json.loads(raw)
    need(wire(v)==raw,'receipt-encoding')
    return v


def _put(d,key,value):
    raw=wire(value)
    need(len(raw)<=65536,'admin-size')
    with (d/key).open('xb') as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    _sync(d)
    need(wire(_read(d,key))==raw,'readback')


def _intent(p,stamp,software,issuer,start):
    return dict(phase='T3',model=MODEL,seed=p.seed,access=p.access,release=p.release,
                authorization=digest(wire(p)),program=software,root=stamp,issuer=issuer,
                start=start,budget_ns=p.budget_ns)


def _request(intent,pid):
    need(type(pid) is int and pid>0 and pid!=intent['issuer'],'process')
    return dict(intent,worker=pid,task=digest(wire((intent,pid))))


def arm(q,i,product,receipt):
    """Build only from an actual private commit receipt. Not authentication."""
    need(type(i) is int and 0<=i<4 and ARMS[i]==(product.method,product.index)
         and product.seed==q['seed'] and product.model==MODEL and pin(receipt),'group')
    return dict(task=q['task'],worker=q['worker'],slot=i,method=product.method,
                index=product.index,product=digest(wire(product)),receipt=receipt)


def total(q,groups,receipt):
    need(len(groups)==4 and pin(receipt),'aggregate')
    return dict(task=q['task'],worker=q['worker'],groups=[digest(wire(v)) for v in groups],
                receipt=receipt)


def _check(q,named,groups,last):
    need(len(groups)==len(named)==4,'incomplete')
    for i,g in enumerate(groups):
        need(type(g) is dict and wire(g)==wire(arm(q,i,named[i],g.get('receipt'))),'arm-binding')
    need(type(last) is dict and wire(last)==wire(total(q,groups,last.get('receipt'))),'return-binding')


def _dependencies(original):
    source,wr,commit,beside=original.source,original.wr,original.commit,original.beside
    need(all(map(callable,(source,commit,beside))) and wr.K==31 and
         wr.cl168_run.__globals__ is vars(wr) and
         Path(wr.cl168_run.__code__.co_filename).resolve()==Path(wr.__file__).resolve() and
         digest(Path(wr.__file__).read_bytes())==WR,'K31')
    need(callable(original.enter) and callable(original.support),'owner')
    return source,wr,commit,beside


def _callbacks(bound,p,q,exposed,modules):
    """Keep the same original object, inputs, side channel and commit in this worker."""
    Receiver,Inputs,equal=modules
    windows,main,originals=exposed
    routed=R.route(p,windows,main,originals)
    named=admission(p)
    source,wr,commit,beside=bound
    state=[]
    def fetch(req,route):
        need(not state and req is q and route is routed,'source-once')
        state.append('source')
        x,groups,targets,scale=source(dict(q),route)
        need(type(x) is Inputs and x.base.model==MODEL and type(x.base.seed) is int
             and x.base.seed==p.seed and x.base.source==p.main.source
             and len(x.base.windows)==len(route.full),'base')
        for win,(i,key,_) in zip(x.base.windows,route.full):
            w=windows[i]
            need(equal((win.pos,win.name,win.slots,win.outside),
                       (i,key,w.slots,w.outside)),'support')
        need(set(x.assignment)==set(named) and set(targets)==set(named[2:]),'members')
        return x,groups,targets,scale
    def adjacent(seed,refs):
        want=tuple(h[1] for h in routed.heads)
        need(state==['source'] and seed==p.seed and want and len(refs)==len(want)
             and all(a is b for a,b in zip(refs,want)),'beside')
        state.append('beside')
        return beside(seed,refs)
    def save(req,route,result,emit):
        need(req is q and route is routed and
             state==(['source','beside'] if routed.heads else ['source']),'commit-once')
        state.append('commit')
        return commit(dict(q),route,result,emit)
    return Receiver(fetch,wr,save,adjacent),routed,state


def _work(folder,p,attach,intent):
    # A second process cannot enter the same claim, even if it has the same ticket.
    try:
        d=Path(folder)
        need(intent==_intent(p,_root(d.parent),_programs(attach,p),os.getppid(),intent['start'])
             and _read(d,'intent')==intent,'parent')
        _root(d)
        q=_request(intent,os.getpid())
        _put(d,'entered',q)
        named=admission(p)
        modules=_receiver()
        completed=False
        with attach(dict(q)) as original:
            bound=_dependencies(original)
            need(time.monotonic_ns()-q['start']<p.budget_ns,'deadline')
            # External custodian checks original signatures, current release, access,
            # consumption and support binding BEFORE exposing any permitted material.
            need(original.enter(p,dict(q)) is True,'access')
            receiver,routed,state=_callbacks(bound,p,q,original.support(),modules)
            groups=[]
            def emit(i,receipt):
                need(state[-1:] == ['commit'] and type(i) is int and i==len(groups)
                     and i<4 and type(receipt) is dict and
                     wire(receipt)==wire(arm(q,i,named[i],receipt.get('receipt'))),'emit')
                _put(d,'arm'+str(i),receipt)
                groups.append(_read(d,'arm'+str(i)))
            final=receiver(q,routed,emit)
            need(state[-1:]==['commit'],'uncommitted')
            _check(q,named,groups,final)
            _put(d,'summary',final)
            completed=True
        need(completed,'context-suppression')
        # Includes successful closure of the original private context.
        _put(d,'closed',dict(task=q['task'],worker=q['worker'],summary=digest(wire(_read(d,'summary')))))
    except BaseException:
        raise SystemExit(1) from None


def _finish(p,q,named,groups,last,elapsed,code,confirm):
    need(type(code) is int and code==0 and type(elapsed) is int
         and 0<=elapsed<=p.budget_ns,'worker-exit')
    _check(q,named,groups,last)
    # The original registrar independently verifies committed custody, not an echo.
    evidence=digest(wire((q,groups,last)))
    need(confirm(p,dict(q),groups,last) is True and
         digest(wire((q,groups,last)))==evidence,'custody')
    return dict(task=q['task'],worker=q['worker'],evidence=evidence,
                elapsed_ns=elapsed,exit=code)


def issue_once(holder,p,attach):
    """Blocking entry. Invoke only under the original registrar's private root guard.
    No implicit site, ticket, loader, restart, process kill or public research output.
    """
    named=admission(p)
    root=Path(holder.root)
    stamp=_root(root)
    software=_programs(attach,p)
    need(callable(holder.review) and callable(holder.confirm),'reviewer')
    need(holder.review(p,root,tuple(stamp),software) is True,'admission')
    # Same key irrespective of task ID, new grant, PID or executable version.
    d=root/('DenseTNT-T3-'+str(R.SEEDS.index(p.seed)))
    need(_root(root)==stamp,'custody-root')
    d.mkdir(mode=0o700,exist_ok=False)
    try:
        _sync(root)
        _root(d)
        intent=_intent(p,stamp,software,os.getpid(),time.monotonic_ns())
        _put(d,'intent',intent)
        worker=multiprocessing.get_context('spawn').Process(
            target=_work,args=(str(d),p,attach,intent))
        worker.start()
        pid=worker.pid
        worker.join()  # keep the handle through real exit, including late returns
        elapsed=time.monotonic_ns()-intent['start']
        code=worker.exitcode
        worker.close()
        q=_request(intent,pid)
        _put(d,'wait',dict(worker=pid,task=q['task'],exit=code,elapsed_ns=elapsed))
        need(_root(root)==stamp and _read(d,'intent')==intent and code==0
             and _read(d,'entered')==q,'wait-binding')
        groups=tuple(_read(d,'arm'+str(i)) for i in range(4))
        last=_read(d,'summary')
        need(_read(d,'closed')==dict(task=q['task'],worker=pid,summary=digest(wire(last))),
             'not-closed')
        record=_finish(p,q,named,groups,last,elapsed,code,holder.confirm)
        _put(d,'accepted',record)
        return record
    except BaseException:
        _put(d,'hold',dict(seed=p.seed,phase='T3'))
        raise Stop('held') from None
