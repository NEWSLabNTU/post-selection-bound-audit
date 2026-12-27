"""PC candidate. Caller supplies verified host bindings, a unique claim root, and fresh
same-domain snapshots. Private volatile relay and durable administrative evidence only."""
from dataclasses import dataclass,asdict
from pathlib import Path
from time import monotonic_ns,time_ns
import multiprocessing as mp
from multiprocessing.connection import wait
import os,json
import lane
from first_bucket import Claim,headroom,need,BUCKETS,READER

FIRST='ce49d7c872fca11c44f000dcaa4d7d74fc809bf3ea7843eb8e24ac7f6f434ffb'
ORDER=(1,2,3,*range(4,20),0)
RECHECK_NS=30*10**9
@dataclass(frozen=True)
class Ticket:
    context:str
    attempt:str
    cpu_set:tuple
    parallel:int
    eps:float
    worker_bytes:int
    max_p0_ns:int
    factor_permille:int
    end_ns:int
    reserve_ns:int
    cpu_budget_ns:int
    first_pin:str

@dataclass(frozen=True)
class Snapshot:
    available:int
    external:tuple    # active Claim instances only, excluding this run
    credits:dict      # own PID -> (verified anonymous identity, reflected bytes)
    cpus:tuple        # already excludes protected work
    priority:bool
    io:bool
    swap_free:bool
    disk:bool
    sampled_ns:int

def room(t,x,live,new,now):
    need(0<=now-x.sampled_ns<=10_000_000_000)
    need(all(type(v) is bool for v in (x.priority,x.io,x.swap_free,x.disk)))
    need(type(x.available) is int and x.available>=0)
    claims=list(x.external)
    for j,a in live.items():
        pid=a['p'].pid
        part=x.credits.get(pid)
        claims.append(Claim('s5.'+str(j),t.worker_bytes,() if part is None else (part,)))
    if new is not None:claims.append(Claim('s5.'+str(new),t.worker_bytes))
    free,pending=headroom(x.available,claims)
    ok=all(v is True for v in (x.priority,x.io,x.swap_free,x.disk))
    allowed=[c for c in t.cpu_set if c in x.cpus]
    ok=ok and all(a['cpu'] in allowed for a in live.values())
    slots=[c for c in allowed if all(a['cpu']!=c for a in live.values())]
    return free,pending,slots,ok and free>=0 and (new is None or bool(slots))

def forecast(t,stage,width,now):
    # Longest projected lane under the actual fixed queue. First P0 has already run.
    need(1<=width<=t.parallel and 0<stage['group_ns']<=stage['total_ns'])
    step=(stage['group_ns']*t.factor_permille+999)//1000
    setup=stage['total_ns']-stage['group_ns']
    lanes=[11*step]+[0]*(width-1)
    for j in ORDER[1:]:
        i=lanes.index(min(lanes))
        lanes[i]+=setup+step*(7 if j==0 else 12 if j<=3 else 4)
    return dict(width=width,step_ns=step,remaining_wall=max(lanes)+t.reserve_ns,
                projected_cpu=stage['total_ns']+sum(lanes)+t.reserve_ns,
                wall_left=t.end_ns-now)

def save(root,name,record):
    raw=(json.dumps(record,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
    with (root/name).open('xb') as f:
        f.write(raw);f.flush();os.fsync(f.fileno())
    if os.name=='posix':
        fd=os.open(root,os.O_DIRECTORY)
        try:os.fsync(fd)
        finally:os.close(fd)
    return lane.digest(raw)

def run(t,root,site,provider):
    """The issuer fixes t, root, the provider, sources, code and the exclusivity domain.
    site.snapshot returns currently valid unreflected commitments. site.precheck
    verifies code and authority without opening scientific inputs. No restart."""
    need(0<t.eps<=1e-6 and t.factor_permille>=1000 and t.reserve_ns>=0)
    need(1<=t.parallel<=min(20,len(set(t.cpu_set))) and t.worker_bytes>0 and t.max_p0_ns>0)
    need(t.end_ns>time_ns() and t.cpu_budget_ns>0 and t.attempt and t.context)
    root=Path(root)
    need(site.precheck(t,root,provider,(FIRST,BUCKETS,READER)) is True)
    ctx=mp.get_context('spawn')
    stop=ctx.Event()
    q=list(ORDER)
    live={}; closed={}; relays={}
    qualified=False; checkpoint=False; reduced=None; collecting=False
    cpu_cost=0; next_sample=0; step_ns=0
    def before_limit():
        need(not stop.is_set() and t.end_ns-time_ns()>t.reserve_ns+step_ns)
    def defer():
        return min(time_ns()+RECHECK_NS,t.end_ns-t.reserve_ns-step_ns)
    for key in ('MKL_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
        os.environ[key]='1'
    os.environ['CUDA_VISIBLE_DEVICES']=''
    os.environ['PYTHONDONTWRITEBYTECODE']='1'
    def record(name,**kv):
        return save(root,name+'.json',dict(context=t.context,attempt=t.attempt,at_ns=time_ns(),**kv))
    def snapshot(new):
        x=site.snapshot({j:a['p'].pid for j,a in live.items()})
        return x,room(t,x,live,new,time_ns())
    def check_start(j):
        # Freshly launched child is already included in live, never deducted twice.
        x,(free,pending,slots,ok)=snapshot(None)
        before_limit()
        a=live[j]
        need(a['p'].is_alive() and a['state']=='waiting')
        if not ok:
            a['retry_ns']=defer()
            return
        if j==1:
            record('used',pid=a['p'].pid,ticket=asdict(t),cpu=a['cpu'],
                   sample=x.sampled_ns,available=x.available,free=free,pending=pending,bucket=1)
        else:
            need(qualified)
            record('b%02d.used'%j,pid=a['p'].pid,cpu=a['cpu'],bucket=j,
                   sample=x.sampled_ns,available=x.available,free=free,pending=pending)
        a['state']='running'
        a['pipe'].send(('open',t.context,j,a['p'].pid,step_ns))
    def checkpoint_zero(a,z):
        nonlocal qualified,checkpoint,step_ns
        need(not checkpoint and not qualified and tuple(live)==(1,))
        need((z['pid'],z['context'],z['first_pin'],z['seeds'],z['views'])==
             (a['p'].pid,t.context,t.first_pin,3,6))
        checkpoint=True
        record('p0',**{'stage':z})
        x,(free,pending,slots,ok)=snapshot(None)
        width=min(t.parallel,len(slots)+1,1+max(0,free)//t.worker_bytes)
        f=forecast(t,z,width,time_ns())
        go=(ok and 0<z['group_ns']<=t.max_p0_ns and 0<z['peak_bytes']<=t.worker_bytes
            and f['remaining_wall']<=f['wall_left'] and f['projected_cpu']<=t.cpu_budget_ns
            and not stop.is_set())
        record('decision',pid=z['pid'],first_pin=t.first_pin,pending=pending,
               sample=x.sampled_ns,available=x.available,room=free,forecast=f,proceed=go)
        a['pipe'].send((t.context,z['pid'],t.first_pin,free,go))
        if go:step_ns=f['step_ns']
        qualified=go
        if not go:stop.set()
    def finish(j):
        nonlocal cpu_cost
        a=live[j]
        p=a['p']
        p.join()
        record('b%02d.exit'%j,pid=p.pid,bucket=j,rc=p.exitcode,state=a['state'],
               done=a.get('done'),error=a.get('error'),packet_sha=a.get('sha'))
        a['pipe'].close()
        del live[j]
        need(p.exitcode==0 and a['state']=='complete')
        cpu_cost+=a['done'][-1]
        closed[j]=p.exitcode
        need(cpu_cost<=t.cpu_budget_ns)
    def handle(j):
        nonlocal collecting,reduced
        a=live[j]; con=a['pipe']; pid=a['p'].pid
        try:msg=con.recv()
        except EOFError:
            finish(j)
            return
        kind=msg[0]
        if kind=='ready':
            need(a['state']=='created' and msg[1:]==(pid,t.context,j,a['cpu']))
            a.update(state='waiting',retry_ns=0)
            check_start(j)
        elif kind=='zero':
            need(j==1 and a['state']=='running')
            checkpoint_zero(a,msg[1])
        elif kind=='packet':
            need(qualified and j!=0 and a['state']=='running' and msg[1:3]==(j,12 if j<=3 else 4))
            raw=con.recv_bytes()
            need(lane.digest(raw)==msg[3] and j not in relays)
            relays[j]=(msg[3],raw)
            a.update(state='received',sha=msg[3])
        elif kind=='collect':
            need(j==0 and qualified and msg==(kind,0,7) and a['state']=='running')
            collecting=True
            a['state']='collecting'
        elif kind=='reduced':
            need(j==0 and a['state']=='reducing' and msg[1]==107 and len(msg[2])==64)
            reduced=msg[2]
            a.update(state='received',sha=reduced)
        elif kind=='done':
            need(a['state']=='received' and msg[1:3]==(pid,j) and 0<msg[3]<=t.worker_bytes)
            a.update(state='complete',done=msg[3:])
        elif kind=='error':
            a['error']=msg[3]
            stop.set()
        else:raise ValueError('unknown worker stage')
    try:
        while q or live:
            now=time_ns()
            need(now<t.end_ns and not stop.is_set())
            if collecting and len(closed)==19:
                need(set(closed)==set(relays)==set(range(1,20)))
                a=live[0]
                need(a['state']=='collecting')
                for peer in range(1,20):
                    sha,buf=relays.pop(peer)
                    a['pipe'].send((peer,sha))
                    a['pipe'].send_bytes(buf)
                a['state']='reducing'
                collecting=False
            # A ready but unregistered worker waits on its existing private pipe.
            # Recheck its identity and the entire snapshot before writing the only use.
            for j,a in tuple(live.items()):
                if a['state']=='waiting':
                    before_limit()
                    need(a['p'].is_alive())
                    if now>=a['retry_ns']:check_start(j)
            pending_child=any(a['state'] in ('created','waiting') for a in live.values())
            if q and not pending_child and (qualified or q[0]==1) and len(live)<t.parallel and now>=next_sample:
                before_limit()
                j=q[0]
                x,(free,pending,slots,ok)=snapshot(j)
                before_limit()
                if ok:
                    cpu=slots[0]
                    parent,child=ctx.Pipe()
                    p=ctx.Process(target=lane.work,args=(t,j,cpu,child,stop,provider))
                    p.start()
                    child.close()
                    live[j]=dict(p=p,pipe=parent,cpu=cpu,state='created')
                    q.pop(0)
                else:
                    next_sample=defer()
            if not live:
                need(q and (qualified or q[0]==1))
                before_limit()
                # No child exists to wake wait(). Only transient headroom can enter here.
                stop.wait(max(0,next_sample-time_ns())/1e9)
                continue
            ready=wait([a['pipe'] for a in live.values()],timeout=1)
            for j in tuple(live):
                if live[j]['pipe'] in ready:handle(j)
        need(qualified and len(closed)==20 and not relays and reduced)
        record('closed',buckets=20,groups=107,exits=closed,private_sha=reduced,cpu_ns=cpu_cost)
        return reduced
    except BaseException as exc:
        stop.set()
        # No new read or forced restart. Unblock waiting channels, reap each real process.
        for a in live.values():a['pipe'].close()
        for j,a in live.items():
            p=a['p'];p.join()
            record('b%02d.exit'%j,pid=p.pid,bucket=j,rc=p.exitcode,state=a['state'],
                   error=a.get('error'),done=a.get('done'))
        unstarted=[j for j,a in live.items() if a['state'] in ('created','waiting')]+q
        record('stopped',reason=type(exc).__name__,finished=sorted(closed),unstarted=unstarted)
        raise
