"""Inside the isolated E9 worker. Only trusted private pipes between children of this parent.
No host login, issuance, filesystem data lookup, scientific export or T1 branch."""
import os,time,pickle,hashlib
from dataclasses import asdict
from first_bucket import first,Limits,Hold,need
import s5_buckets_pc as buckets

def digest(blob):
    return hashlib.sha256(blob).hexdigest()

def verify_rows(e,j,packet):
    tag,rows,desc=packet
    need(tag==j and tuple(rows)==buckets.partition(e)[j] and tuple(desc)==e.SEEDS)
    zero=rows[j,'P0',0,0]
    for g,row in rows.items():
        good=row['passing']
        need(good==tuple(s for s in e.SEEDS if s in good))
        joint=len(good)>=2 and good==zero['passing']
        need(row['matched_joint']==joint and row['views']==6)
        need(row['eligible']=={s:s in good and s in zero['passing'] for s in e.SEEDS})
        supports=[(s,) for s in e.SEEDS]+([good] if joint else [])
        need(set(row['cells'])=={(u,v) for u in supports for v in e.VIEWS})
        for k,cell in row['cells'].items():
            need(set(cell)=={'W2','W4'})
            for key,val in cell.items():need(val.W0==zero['cells'][k][key].U)

def make_group(e,bound,g):
    from retained107.binding5 import Group
    main=bound.series.main
    plant=dict(e.SPEC,group=list(g))
    pin=main.identity(plant)
    cfg=dict(bound.fixed,plant=plant,scientific_approval=pin,positive_control=pin)
    return Group(bound,g,main.identity(cfg)),cfg

class Gate:
    """Uniform check just before each original one(), including j1 after its P0 decision."""
    def __init__(self,engine,ticket,stop,step_ns):
        self.engine,self.ticket,self.stop,self.step_ns=engine,ticket,stop,step_ns
    def __getattr__(self,k):return getattr(self.engine,k)
    def check(self):
        need(not self.stop.is_set() and self.ticket.end_ns-time.time_ns()>self.ticket.reserve_ns+self.step_ns)
    def one(self,main,boundary,runtime,*args,**kw):
        from bridge import staged_inputs
        self.check()
        main,runtime=staged_inputs(main,runtime)
        return self.engine.one(main,boundary,runtime,*args,**kw)

class Stages:
    def __init__(self,ticket,j,cpu,pid,pipe,stop,peak):
        self.ticket,self.j,self.cpu,self.pid=ticket,j,cpu,pid
        self.pipe,self.stop,self.peak=pipe,stop,peak
        self.serial=0
    def check(self):
        need(not self.stop.is_set() and self.ticket.end_ns-time.time_ns()>self.ticket.reserve_ns)
    def __call__(self,g,name,seed):
        self.check()
        high=self.peak()
        need(type(high) is int and 0<high<=self.ticket.worker_bytes)
        self.serial+=1
        key=(self.ticket.context,self.pid,self.j,self.serial)
        self.pipe.send(('stage',self.pid,self.ticket.context,self.j,self.cpu,self.serial,g,name,seed,high))
        ack=self.pipe.recv()
        need(type(ack) is tuple and ack==key+(True,) and ack[-1] is True
             and all(type(x) is int for x in ack[1:4]))
        self.check()

def work(ticket,j,cpu,pipe,stop,provider):
    """Spawned in single-thread mode. No study bind before the durable per-bucket grant."""
    start=time.monotonic_ns()
    pid=os.getpid()
    try:
        env=provider.preflight(ticket,j,cpu)
        need(env.context==ticket.context and env.cpu==cpu and env.scope=='E9')
        pipe.send(('ready',pid,ticket.context,j,cpu))
        grant=pipe.recv()
        need(grant[:4]==('open',ticket.context,j,pid) and len(grant)==5)
        need(type(grant[4]) is int and (grant[4]==0 if j==1 else grant[4]>0))
        e=Gate(env.engine,ticket,stop,grant[4])
        e.check()
        stages=Stages(ticket,j,cpu,pid,pipe,stop,env.peak_bytes)
        env.stage=stages
        with env.bound() as bound:
            s=bound.series
            need(bound.host.scope=='E9' and s.eps==ticket.eps)
            block=buckets.partition(e)[j]
            def at_zero(stage):
                pipe.send(('zero',asdict(stage)))
                ack=pipe.recv()
                if ack[-1] is True:
                    e.step_ns=(stage.group_ns*ticket.factor_permille+999)//1000
                return ack
            if j==1:
                lim=Limits(ticket.context,'integrated',start,ticket.max_p0_ns,ticket.worker_bytes)
                packet=first(e,buckets,bound,lim,env.peak_bytes,at_zero)
            else:
                def make(g):
                    need(not stop.is_set())
                    return make_group(e,bound,g)
                packet=buckets.run_bucket(e,s,j,make)
            need(not stop.is_set() and stages.serial==1+16*len(block))
            verify_rows(e,j,packet)
            if j:
                # Opaque transport of aggregates only. Never send s, base, arrays of
                # trajectories or the private j0 verifier. No external byte source.
                payload=pickle.dumps((ticket.context,packet),protocol=5)
                pipe.send(('packet',j,len(block),digest(payload)))
                pipe.send_bytes(payload)
            else:
                need(s.evidence.finished and s.evidence.faults() and s.evidence.cv_both())
                need(packet[1] is s.results)
                pipe.send(('collect',0,len(block)))
                packets=[]
                for peer in range(1,20):
                    label,sha=pipe.recv()
                    need(label==peer and not stop.is_set())
                    raw=pipe.recv_bytes()
                    need(digest(raw)==sha)
                    tag,part=pickle.loads(raw)
                    need(tag==ticket.context)
                    verify_rows(e,peer,part)
                    packets.append(part)
                packets.append(packet)
                rows,summary=buckets.reduce_buckets(e,packets,s)
                need(tuple(rows)==tuple(e.groups()) and not summary['release']
                     and not summary['zero_proven'] and summary['scope']=='E9')
                need(all(rows[k] is r for k,r in s.results.items()))
                need(summary['faults_by_seed'] is s.evidence.by_seed
                     and summary['joint_faults'] is s.evidence.detected)
                # Bound, private staging only. Parent may accept only after all real exits.
                seal=env.stage_private(rows,summary,s.evidence)
                need(isinstance(seal,str) and len(seal)==64 and len(bytes.fromhex(seal))==32)
                pipe.send(('reduced',107,seal))
        high=env.peak_bytes()
        need(0<high<=ticket.worker_bytes)
        pipe.send(('done',pid,j,high,time.monotonic_ns()-start,time.process_time_ns()))
    except BaseException as exc:
        stop.set()
        try:pipe.send(('error',pid,j,type(exc).__name__))
        except (BrokenPipeError,EOFError,OSError):pass
        raise SystemExit(2 if isinstance(exc,Hold) else 1) from None
    finally:
        pipe.close()
