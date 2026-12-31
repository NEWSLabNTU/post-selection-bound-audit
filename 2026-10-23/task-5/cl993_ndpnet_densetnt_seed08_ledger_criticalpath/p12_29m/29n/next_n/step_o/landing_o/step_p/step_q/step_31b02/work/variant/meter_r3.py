"""DenseTNT B, P12. Called by authenticated original-site custody only.
No executable main, no free entry-point argument, no credential, no data locator in env.
"""
from pathlib import Path
from hashlib import sha256
import sys
import json
import os
import time

D=Path(__file__).resolve().parent
J=D.parent
T=D.parents[4]
NAME='DenseTNT'
BASIS='56aa7e79a8c7407ee76b41e0b252f76af5eb692b565482e408fcbdbaa68d55d6'
LOCAL={
 "budget_joint.py": "8f956f8eec71606a522d99afdb155448769e950652e8c09c33c2961f730d1248",
 "project_joint.py": "952cabddfa22a3a4e172adea09554e4f8e737f76bbf4e3c599d3a483d821f828",
 "read_joint.py": "1e2d1a301d6c0c9ee6691f02d4710e2fc3f211a07a56a9ea6110dbcdbaf8241e"
}

def need(value,why):
    if not value:
        raise ValueError(why)

def verify(p,h):
    need(p.resolve()==p and p.is_file(),'origin')
    data=p.read_bytes()
    need(sha256(data).hexdigest()==h,'software')
    return data

def engine():
    refs=json.loads(verify(D/'basis.json',BASIS))
    for role in ('link','fit','supervisor','measure','meter','fields','job','consumer','reader','primitive','r9','anchor'):
        rel,h=refs[role]
        verify(T/rel,h)
    for k,v in LOCAL.items():
        verify(J/k,v)
    program=T/refs['link'][0]
    sys.path.insert(0,str(program.parent))
    import link_n
    need(Path(link_n.__file__).resolve()==program and link_n.ROOT==T,'executor')
    return link_n

def load_worker(link):
    # Only in the worker, never after the parent has loaded the other model's R9.
    ctx=link.load(NAME)
    sys.path[:0]=[str(J),str(J.parent),str(Path(link.__file__).parent/'r3')]
    import read_joint as reader
    import fit_n_r3 as fit
    import numpy.ma
    import numpy.random
    for m,path in [(reader,J/'read_joint.py'),(reader.core,J/'project_joint.py'),
                   (reader.budget_joint,J/'budget_joint.py'),(reader.a,J.parent/'anchor_n.py'),
                   (fit,Path(link.__file__).parent/'r3'/'fit_n_r3.py')]:
        need(Path(m.__file__).resolve()==path,'module')
    need(ctx.name==NAME and ctx.reader is reader.core.m and
         ctx.reader.world.link is ctx.job.link and
         ctx.reader.r9 is not ctx.job.f.ndp.r9 and ctx.reader.r9.r is not ctx.job.f.ndp.r,
         'module-isolation')
    need('fit_n_final' not in sys.modules and fit.teacher.__module__=='fit_n_r3'
         and fit.orig.Grid.grid_thresholds.__globals__['math'] is fit.math,'r3')
    return ctx,reader,fit.teacher

def owner(ctx,reader,keeper):
    def apply(run):
        # Script import and guard setup precede this. No metadata or product read
        # outside the common meter. Expected identity must have an external root.
        view=keeper.expected_view(ctx.job.link.View,NAME,ctx.reader.VIEW,ctx.reader.COLUMNS)
        call=reader.bind(keeper,view)
        result=run(call)
        # The complete simulation stays in this process under original custody.
        need(keeper.finish_local(result) is True,'custodian-return')
    return apply

def worker(keeper):
    """Only the second half of the reviewed same-role executable uses this call."""
    link=engine()
    need(sys.argv[1:]==[link.FLAG,NAME],'worker-argv')
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='' and all(os.environ.get(v)=='1'
         for v in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS')),'cpu-only')
    ctx,r,teacher=load_worker(link)
    r._site()
    need(keeper.attach_observer() is True,'access-control')
    return link.worker(ctx,owner(ctx,r,keeper),teacher)

def reconcile(parent,receipt,elapsed_ns):
    need(set(receipt)=={'terminal','worker_exit','stages','sample_misses','unmeasured','failed_stages'},
         'administrative-only')
    seen=parent.actual_exit(receipt['worker_exit'],elapsed_ns)
    # Independent supervisor must include children and failures. Never infer opening
    # from the reader's own list or from the return code.
    need(seen is True and parent.counters_unchanged() is True,'exit-audit')
    need(receipt['terminal']=='ok' and type(receipt['worker_exit']) is int
         and receipt['worker_exit']==0 and receipt['sample_misses']==0
         and not receipt['unmeasured'] and not receipt['failed_stages'],'terminal')
    need(len(receipt['stages'])==19 and all(stage['status']=='ok' and stage['misses']==0
         and stage['tree_peak_rss_bytes']>0 and stage['seconds']>=0 for stage in receipt['stages'].values()),'meter')
    need(parent.seal_admin(receipt) is True,'custody')
    return receipt

def supervise(parent):
    """Original parent validates its one reviewed child entry and consumes its generation.
    No CLI or hypothetical key. Parent must retain the true wait code even on failure.
    """
    link=engine()
    digest=sha256(Path(__file__).read_bytes()).hexdigest()
    entry,pin=parent.entry_for(NAME,digest,BASIS)
    need(parent.authorized(entry,pin) is True and parent.confined() is True,'authority')
    need(parent.reserve_budget_once() is True,'resource-generation')
    started=time.perf_counter_ns()
    receipt=None
    try:
        receipt=link.supervise(NAME,entry,pin)
        return reconcile(parent,receipt,time.perf_counter_ns()-started)
    except BaseException:
        parent.preserve_failure(receipt)
        raise
