"""28I T3 prototype. One trusted local store per toy cohort. No real-data API."""
import hashlib
import json
import multiprocessing
import os
from pathlib import Path
import stat
import time
import route10 as old

MOCK = Path(__file__).resolve().parent / 'mock'
ROLES = (('N1','0'), ('N1b','0'), ('N2','0'), ('N2','1'))


class Stop(Exception):
    """A closed, non-retryable observation for the caller."""


def need(ok, why):
    if not ok:
        raise Stop(why)


def wire(value):
    return json.dumps(value,sort_keys=True,ensure_ascii=True,allow_nan=False,
                      separators=(',',':')).encode('ascii')


def pin(value):
    return hashlib.sha256(wire(value)).hexdigest()


def _entry(path, directory):
    st=path.lstat()
    need(not getattr(st,'st_file_attributes',0)&1024 and
         (stat.S_ISDIR(st.st_mode) if directory else
          stat.S_ISREG(st.st_mode) and st.st_nlink==1),'kind')
    need(path.resolve(strict=True)==path,'redirect')


def _put(folder, name, value):
    """Create only. Neither an incomplete write nor a missing commit unlocks."""
    _entry(folder,True)
    p=folder/name
    buf=wire(value)
    with p.open('xb') as f:
        need(f.write(buf)==len(buf),'short')
        f.flush()
        os.fsync(f.fileno())
    need(_get(folder,name)==buf,'readback')


def _get(folder, name):
    _entry(folder,True)
    p=folder/name
    _entry(p,False)
    with p.open('rb') as f:
        data=f.read(65537)
    need(0<len(data)<=65536,'size')
    return data


def _expect(folder, name, expected):
    try:
        good=_get(folder,name)==wire(expected)
    except FileNotFoundError:
        raise Stop('missing_'+name) from None
    need(good,'invalid_'+name)


def _worker(folder, issuer, task, request, route, consume):
    """Actual separate receiver. It can return evidence, never acceptance."""
    pid=os.getpid()
    _put(folder,'entered',dict(issuer=issuer,worker=pid,task=task))
    def emit(group,ack):
        need(type(group) is int and 0<=group<4 and type(ack) is dict,'bad_group')
        _put(folder,'arm'+str(group),dict(task=task,worker=pid,slot=group,body=ack))
    reply=consume(request,route,emit)
    _put(folder,'return',dict(task=task,worker=pid,reply=reply))


def _expected(request,route):
    facts=[]
    for j,(method,idx) in enumerate(ROLES):
        product=route.full[0][2][j][0]
        need((product.method,product.index)==(method,idx) and
             product.seed==route.seed,'product')
        facts.append(dict(phase='T3',model=product.model,seed=route.seed,
                          access=route.access,release=request['release'],
                          method=method,index=idx,source=product.source,
                          seal=product.seal,members=product.members,menu=product.menu,
                          rows=[(i,key,len(v[j][1]),pin(v[j][1])) for i,key,v in route.full],
                          heads=([(h.original_window,h.u32_position,pin(u),pin((a,b)[j]))
                                  for h,u,a,b in route.heads] if j<2 else [])))
    reply=('toy:T3:received',route.seed,route.access,
           tuple((g['method'],g['index'],g['seal']) for g in facts))
    return facts,reply


def _path(root,seed):
    need(type(seed) is str and seed in old.ad.SEEDS,'seed')
    _entry(MOCK,True)
    need(root.parent==MOCK and root.name.startswith('lab_'),'home')
    _entry(root,True)
    # No grant ID, attempt suffix, expiry, process or version in spent key.
    return root/('DenseTNT-T3-'+str(old.ad.SEEDS.index(seed)))


def _claim(folder):
    try:
        folder.mkdir(mode=0o700)
    except FileExistsError:
        raise Stop('spent') from None
    _entry(folder,True)


def _groups(folder,task,worker,facts,reply):
    result=[]
    for j,fact in enumerate(facts):
        frame=dict(task=task,worker=worker,slot=j,body=fact)
        _expect(folder,'arm'+str(j),frame)
        result.append(pin(frame))
    _expect(folder,'return',dict(task=task,worker=worker,reply=reply))
    return result


def _no_hold(folder):
    try:
        (folder/'hold').lstat()
    except FileNotFoundError:
        return
    raise Stop('held')


def _confirm(folder,request,facts,reply,outer):
    task=pin(request)
    pid=outer['worker']
    need(type(pid) is int and pid>0 and pid!=request['issuer'],'pid')
    _no_hold(folder)
    _expect(folder,'intent',request)
    _expect(folder,'entered',dict(issuer=request['issuer'],worker=pid,task=task))
    _expect(folder,'outer',outer)
    need(outer['task']==task and outer['issuer']==request['issuer'],'binding')
    need(outer['late'] is False and 0<=outer['elapsed_ns']<=request['budget_ns'],'late')
    need(type(outer['exit']) is int and outer['exit']==0,'exit')
    groups=_groups(folder,task,pid,facts,reply)
    return dict(task=task,worker=pid,exit_pin=pin(outer),groups=groups,
                reply_pin=pin(reply),state='TOY_T3_ACCEPTED')


def issue(root,scope,packet,consume,*,budget_ns,drain_s=15):
    """Blocking, one-shot, trusted caller. Durable intent precedes any receiver."""
    need(type(budget_ns) is int and budget_ns>0 and type(drain_s) is int
         and 0<=drain_s<=60 and callable(consume),'arguments')
    need(type(scope) is old.Scope,'scope')
    folder=_path(root,scope.target)
    claimed=False
    request=facts=reply=outer=None
    def supervise(route):
        nonlocal claimed,request,facts,reply,outer
        request=dict(version='toy:28I',phase='T3',model=old.ad.MODEL,seed=route.seed,
                     release=scope.release,access=route.access,issuer=os.getpid(),
                     packet=pin((scope,packet)),budget_ns=budget_ns)
        task=pin(request)
        facts,reply=_expected(request,route)
        _claim(folder)
        claimed=True
        _put(folder,'intent',request)
        ctx=multiprocessing.get_context('spawn')
        proc=ctx.Process(target=_worker,args=(folder,request['issuer'],task,request,route,consume))
        t0=time.monotonic_ns()
        proc.start()
        remain=max(0,budget_ns-(time.monotonic_ns()-t0))
        proc.join(remain/1e9)
        late=proc.exitcode is None or time.monotonic_ns()-t0>budget_ns
        if late:
            # A late zero can be recorded but cannot become a timely exit.
            _put(folder,'late',dict(task=task,worker=proc.pid))
            if proc.exitcode is None:
                proc.join(drain_s)
        elapsed=time.monotonic_ns()-t0
        outer=dict(task=task,worker=proc.pid,issuer=os.getpid(),exit=proc.exitcode,
                   elapsed_ns=elapsed,late=(late or elapsed>budget_ns))
        _put(folder,'outer',outer)
        if proc.exitcode is not None:
            proc.close()
        _confirm(folder,request,facts,reply,outer)
        # The inherited acknowledgement is the receiver's verified reply.
        actual=json.loads(_get(folder,'return'))['reply']
        return tuple(actual[:3])+(tuple(tuple(g) for g in actual[3]),)
    try:
        need(old.ToyT3().once(scope,packet,supervise)=='TOY_ROUTE_ONLY','route')
        final=_confirm(folder,request,facts,reply,outer)
        _put(folder,'accepted',final)
        return final
    except BaseException as err:
        if claimed:
            reason=str(err) if isinstance(err,Stop) else type(err).__name__
            _put(folder,'hold',dict(task=pin(request),reason=reason))
        raise


def verify(root,scope,packet):
    """Check an existing local positive against independent toy inputs, no consumer."""
    folder=_path(root,scope.target)
    _no_hold(folder)
    route=old.link(scope,packet)
    r=json.loads(_get(folder,'intent'))
    need(r['version']=='toy:28I' and r['phase']=='T3' and r['model']==old.ad.MODEL and
         (r['seed'],r['release'],r['access'])==(scope.target,scope.release,scope.access)
         and r['packet']==pin((scope,packet)),'binding')
    facts,reply=_expected(r,route)
    outer=json.loads(_get(folder,'outer'))
    final=_confirm(folder,r,facts,reply,outer)
    _expect(folder,'accepted',final)
    return final
