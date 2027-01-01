"""NDPNet only. The original custodian supplies acquisition and the reviewed entry.
The admitted first read and simulation are separate entry points."""
import io,json,math,sys
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
D=Path(__file__).resolve().parent
R=D.parent/'runtime_n'
def need(ok,why):
    if not ok: raise ValueError(why)
def check_source():
    need(sha256((R/'runtime_n.py').read_bytes()).hexdigest()=='46060226d3e7066e71c6c7b597efa8653fe306d7eb87741b48a5e7869b9274f9','runtime')
need('runtime_n' not in sys.modules,'fresh')
check_source()
sys.path.insert(0,str(R))
import runtime_n as rt
need(Path(rt.__file__).resolve()==R/'runtime_n.py','origin')
s=rt.s

def registered(o,raw,ref):
    """Parse independently of the reader. No references to its output or real masks."""
    def index(role):
        data=raw[role]
        need(type(data) is bytes and sha256(data).hexdigest()==ref['INPUTS'][o.BASE[role]],'buffer')
        result={}
        for line in data.splitlines():
            m=json.loads(line,object_pairs_hook=o.q._unique)
            key=m['window_id']
            need(type(key) is str and key and key not in result and m['scenario_id']==key,'duplicate-key')
            result[key]=m
        return result
    n=index('native')
    c=index('cache')
    need(n.keys()==c.keys() and len(n)==ref['windows'],'registered')
    numbers={w:c[w]['superset_index'] for w in n}
    need(all(type(v) is int and v>=0 for v in numbers.values()) and len(set(numbers.values()))==len(n),'index')
    axis=tuple(sorted(n,key=numbers.__getitem__))
    lex={w:i for i,w in enumerate(sorted(n,key=lambda w:w.encode('utf8')))}
    need(o.identity([[w,numbers[w],lex[w]] for w in axis])==ref['INPUTS']['order_sha'],'order')
    pins=[]
    for w in axis:
        v=n[w]
        pose=v['pose']
        need(type(v['sdc_id']) is int and v['sdc_id']==v['roster'][0] and
             type(v['anchor']) is int and v['anchor']==20 and c[w]['status']=='cached' and
             type(pose) is list and len(pose)==3 and all(type(x) in (int,float) and math.isfinite(x) for x in pose),'physical-anchor')
        pins.append((w,o.identity([w,v['sdc_id'],20,pose])))
    return tuple(pins)

class Buffers:
    """Only two immutable buffers for the two independent parsing passes."""
    def __init__(self,audit):
        self.audit=audit
        self.members=audit.members
        self.raw={}
        for role in ('native','cache'):
            with audit.open(role,self.members[role]) as f:
                raw=f.read()
            need(type(raw) is bytes,'immutable')
            self.raw[role]=raw
    @contextmanager
    def open(self,role,pin):
        if role in ('native','cache'):
            need(role in self.raw and self.members[role]==pin,'replay')
            with io.BytesIO(self.raw.pop(role)) as buf:
                yield buf
        else:
            with self.audit.open(role,pin) as stream:
                yield stream
    def check(self):
        need(not self.raw,'unconsumed')
        self.audit.check()

def project(o,ctx,refs,entries,audit):
    reuse=Buffers(audit)
    view=rt.expected(ctx,registered(o,reuse.raw,o.REF))
    binding=o.identity(list(zip(view.axis,view.pins)))
    proj,_=o.project(refs,entries,view,reuse,binding,o.REF)
    need(view is not proj.view and proj.view==view and len(proj.cell.keys)==o.REF['windows']
         and len(proj.cell.live)==o.REF['live'],'projection')
    return proj,view

def simulation_teacher(fn):
    # All thirty simulated frames, never filter on a real-data field.
    import numpy as np
    def full(src,bank):
        need(len(bank)==len(src.cell.keys),'target-count')
        for _,_,y in bank:
            need(type(y) is np.ndarray and y.shape==(30,2) and y.dtype==np.float64
                 and np.isfinite(y).all(axis=1).all(),'simulated-validity')
        return fn(src,bank)
    return full

def owner(o,ctx,acquire):
    def call(run):
        with acquire() as src:
            refs,entries=o.pair(src.reference_bytes,src.landing_bytes,o.PIN,o.REF)
            members=rt.allowed(o,refs,entries,src.members)
            audit=o.Opens(members,src)
            read=s.ReadOnce(lambda:project(o,ctx,refs,entries,audit))
            out=run(read)
            need(read.obtain is None and tuple(out)==('AB','none','A','B'),'worlds')
            audit.check()
            o.load_n2.origin()
            s.pinned(True)
            rt.origin()
            check_source()
            src.retain_in_domain(out)
    return call

def worker(acquire):
    need(sys.argv[1:]==['--p12-meter-worker',s.NAME],'worker-only')
    o,link,ctx,fn=s.load()
    need(o.REF['windows']==5858 and o.REF['live']==3247 and o.REF['rows']==3299254,'registered')
    team=tuple(vars(sys.modules['__main__']).pop('_nd_team'))
    need(len(team)==ctx.job.link.paired_h.TEAM_SIZE==6,'team-handoff')
    return link.worker(ctx,owner(o,ctx,acquire),simulation_teacher(s.version(fn)),
                       channels=team)

def supervise(entry,digest):
    """Call inside the original admitted control boundary, once."""
    return rt.supervise(entry,digest)

def mechanism(acquire,admission,*,channels):
    """One admitted call in the protected application process. No simulation bank."""
    o,link,ctx,fn=s.load()
    job=ctx.job
    profile=job.link.paired_h
    endpoints=tuple(channels)
    batch=admission.batch
    need(type(batch) is str and batch and len(endpoints)==profile.TEAM_SIZE==6,'handoff')
    protected_writer=admission.protected_writer
    need(callable(protected_writer) and callable(job.pkt.receive_summary),'summary-port')
    first,proof=admission.first,admission.proof
    fit=o.Fit(s.NAME,'F0-29',o.KEYS,first['train_sha'],s.version(fn))
    o.fit_check(fit,o.REF)
    measured_next=job.control.meter
    with profile.attached(endpoints),measured_next.Engine31H2() as eng,acquire() as src:
        profile.require_team()
        refs,entries=o.pair(src.reference_bytes,src.landing_bytes,o.PIN,o.REF)
        members=rt.allowed(o,refs,entries,src.members)
        need(o.q.admin.check(first,entries,proof)==members,'first-source')
        # The nine isolated inputs have their own counters. Only first_read
        # supplies admitted targets, seed projections and the frozen draw prefix.
        audit=o.Opens(members,src)
        reuse=Buffers(audit)
        full=registered(o,reuse.raw,o.REF)
        with admission.first_read(batch,full,job.pkt.s4.common,o.identity,o.q.old.r.fold) as reading:
            need(reading.batch==batch,'first-batch')
            view=rt.expected(ctx,reading.final_pairs)
            pairs=tuple(zip(view.axis,view.pins))
            keep=set(view.axis)
            need(tuple(p for p in full if p[0] in keep)==pairs,'registered-support')
            need(o.bind(first,refs,entries,view,proof)==members,'first-support')
            acts={}
            proj,_=o.project(refs,entries,view,reuse,proof['support_sha'],
                             acts=acts,world=reading.targets(reuse.raw))
            bank=proj.bank
            np=job.np
            need(tuple((k,p) for k,p,y in bank)==pairs and all(
                type(y) is np.ndarray and y.shape==(30,2) and y.dtype==np.float64
                and not y.flags.writeable and np.isfinite(y).all() for _,_,y in bank),'first-bank-mm')
            origin=job.NS(bank=bank,acts=acts)
            receipt=None
            def write_readback(protected):
                nonlocal receipt
                need(receipt is None,'duplicate-write')
                audit.check()
                o.load_n2.origin()
                s.pinned(True)
                rt.origin()
                check_source()
                receipt=admission.retain(batch,protected)
                need(receipt is not None,'protected-write')
                stored=admission.readback(batch,receipt)
                need(stored is not protected and len(stored)==len(protected)==3 and
                     all(a is not b for a,b in zip(protected,stored)),'protected-read')
                return stored
            reports=link.mechanism(ctx,proj,view,reading.ids,reading.prior,origin,eng,
                                   write_readback=write_readback)
            need(receipt is not None,'write-required')
            # link.mechanism has verified the same-batch per-window readback.
            job.pkt.receive_summary(reports,protected_writer)
    return receipt
