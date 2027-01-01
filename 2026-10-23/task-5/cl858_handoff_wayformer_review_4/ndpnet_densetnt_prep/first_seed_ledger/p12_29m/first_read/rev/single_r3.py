"""NDPNet-only entry for an independently approved custodian and launcher.
No credentials, identity table, site opener, new authorization or synthetic flag here."""
import sys
from pathlib import Path
from hashlib import sha256
from dataclasses import dataclass

D=Path(__file__).resolve().parent.parent
R=D.parent/'29n2'
L=D.parents[4]/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n'
NAME='NDPNet'
LOCKS={
 'owner_n2':(R,'2ea961c3608e42a4c8664740838bbb13599dab3e794e695a6747e5701c82bfc5'),
 'link_n':(L,'ce92515c29ca0adfce7945787f9325ffbe553a283792fbe77004ee4b627b314d'),
 'fit_n_r3':(L/'r3','9c3e4c4f7de37e5f5273475444467bdd9b69d07788227fc1776136717843b04a')}

def need(ok,code):
    if not ok:raise ValueError(code)
def pinned(loaded):
    for name,(root,sha) in LOCKS.items():
        path=root/(name+'.py')
        need(sha256(path.read_bytes()).hexdigest()==sha,'source')
        if loaded:need(Path(sys.modules[name].__file__).resolve()==path,'origin')
        else:need(name not in sys.modules,'fresh-owner')

def load():
    need(sys.flags.isolated and sys.dont_write_bytecode,'interpreter')
    pinned(False)
    sys.path[:0]=[str(R),str(L)]
    import owner_n2 as owner
    import link_n
    software={(root/(name+'.py')).relative_to(link_n.ROOT).as_posix():digest
              for name,(root,digest) in owner.load_n2.SOURCES.items()}
    ctx=link_n.load(NAME,software=software)
    sys.path.insert(0,str(L/'r3'))
    import fit_n_r3 as fit
    pinned(True)
    need(ctx.teacher is fit.teacher,'common-teacher')
    owner.load_n2.origin()
    need(ctx.job is owner.job and ctx.reader is owner.q.old and ctx.name==NAME,'linked')
    need(tuple(x for x,_ in ctx.job.f.w.ORDER)==('AB','none','A','B') and
         len(ctx.job.control.LABELS)==19,'meter')
    return owner,link_n,ctx,version(fit.teacher)

def version(fn):
    need(fn is sys.modules['fit_n_r3'].teacher and fn.__module__=='fit_n_r3','teacher-version')
    return fn

@dataclass(frozen=True)
class Budget:
    name:str
    deadline_seconds:int
    tree_rss_bytes:int
    workers:int=1
    math_threads:int=1

def resources(b):
    need(type(b) is Budget and b.name==NAME and
         all(type(v) is int and v>0 for v in (b.deadline_seconds,b.tree_rss_bytes,b.workers,b.math_threads))
         and b.workers==b.math_threads==1,'resource-budget')

class ReadOnce:
    def __init__(self,obtain):
        self.obtain=obtain
    def __call__(self):
        f=self.obtain
        need(f is not None,'one-read')
        self.obtain=None
        return f()

def owner_call(o,ctx,teacher,acquire,budget):
    version(teacher)
    resources(budget)
    def owner(run):
        # Only the protected parent supplies this context. No data come from argv or stdin.
        with acquire(budget) as src:
            need(src.enforced_budget==budget,'resource-scope')
            fit=o.Fit(NAME,'F0-29',o.KEYS,src.train_sha,teacher)
            o.fit_check(fit,o.REF)
            refs,entries=o.pair(src.reference_bytes,src.landing_bytes,o.PIN,o.REF)
            expected=src.expected_view
            need(type(expected) is ctx.job.f.link.View and expected.cell==NAME,'expected-view')
            members=o.bind(src.first,refs,entries,expected,src.proof)
            audit=o.Opens(members,src)
            def obtain():
                projection,_=o.project(refs,entries,expected,audit,src.proof['support_sha'])
                return projection,expected
            read=ReadOnce(obtain)
            result=run(read)
            need(read.obtain is None,'not-read')
            audit.check()
            need(tuple(result)==('AB','none','A','B'),'worlds')
            o.load_n2.origin()
            pinned(True)
            # Results never become an administrative response.
            src.retain_in_domain(result)
    return owner

def worker(acquire,budget):
    """Called by the reviewed owner script inside the supervised child only."""
    need(sys.argv[1:]==['--p12-meter-worker',NAME],'worker-only')
    o,link,ctx,teacher=load()
    return link.worker(ctx,owner_call(o,ctx,teacher,acquire,budget),teacher)

def supervise(entry,entry_digest):
    """Parent and child are separate fresh interpreters. Entry is supplied by the custodian."""
    _,link,_,_=load()
    return link.supervise(NAME,entry,entry_digest)
