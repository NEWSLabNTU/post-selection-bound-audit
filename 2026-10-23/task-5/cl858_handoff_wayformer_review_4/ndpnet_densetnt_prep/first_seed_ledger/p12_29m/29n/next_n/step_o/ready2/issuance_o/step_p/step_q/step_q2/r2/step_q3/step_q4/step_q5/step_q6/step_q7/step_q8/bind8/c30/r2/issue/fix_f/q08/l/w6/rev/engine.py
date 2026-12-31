"""NDPNet only. The original custodian supplies acquisition and the reviewed entry.
No real validity provider. All axis work, de-duplication and reading inside read()."""
import io,json,math,sys
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
D=Path(__file__).resolve().parent
R=D.parent/'runtime_n'
def need(ok,why):
    if not ok: raise ValueError(why)
def check_source():
    need(sha256((R/'runtime_n.py').read_bytes()).hexdigest()=='df7ea8a7eac569d6730b36f5487bf4053cc60e1753256331b7eeb0524a83930d','runtime')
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
    # Only the six preloaded peers' inherited application endpoints.
    from multiprocessing.connection import Connection
    import os
    from contextlib import ExitStack
    n=ctx.job.link.paired_h.TEAM_SIZE
    data=sys.stdin.buffer.read(n*4+1)
    need(n==6 and len(data)==4*n,'team-handoff')
    fds=tuple(int.from_bytes(data[i:i+4],'big') for i in range(0,len(data),4))
    need(len(set(fds))==n and min(fds)>2,'team-endpoints')
    with ExitStack() as stack:
        for fd in fds:
            os.set_inheritable(fd,False)
        channels=tuple(stack.enter_context(Connection(fd)) for fd in fds)
        return link.worker(ctx,owner(o,ctx,acquire),simulation_teacher(s.version(fn)),
                           channels=channels)

def supervise(entry,digest):
    """Call inside the original admitted control boundary, once."""
    return rt.supervise(entry,digest)
