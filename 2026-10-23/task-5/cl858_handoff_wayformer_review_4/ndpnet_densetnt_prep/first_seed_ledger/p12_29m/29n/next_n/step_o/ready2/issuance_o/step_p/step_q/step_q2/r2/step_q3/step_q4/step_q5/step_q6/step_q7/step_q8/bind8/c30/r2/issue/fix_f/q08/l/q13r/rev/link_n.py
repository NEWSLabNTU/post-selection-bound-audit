"""P12 29N. Local software only. Call load once in a fresh owner process before installing its read guard."""
from dataclasses import replace
import json
import os
import subprocess
from pathlib import Path
from hashlib import sha256
from types import SimpleNamespace as NS
import sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[6]
def need(ok, msg):
    if not ok:
        exc=ValueError(msg)
        if msg=='winner-or-gate-mismatch': exc.nd_gate=True
        raise exc

def pinned(path,digest):
    raw=path.read_bytes()
    need(sha256(raw).hexdigest()==digest,'software-'+path.name)
    return raw

NAMES=('NDPNet','DenseTNT')
FLAG='--p12-meter-worker'
F=ROOT/'cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/f029.py'
JOB=ROOT/'cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py'
DENSE=ROOT/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/dense_m.py'
CTL=ROOT/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py'
def engine():
    pinned(F,'f564117c72fff25dc48e569c778173671986cfddecbcc7478285c20ec5a24553')
    pinned(JOB,'538336fcc2878491d8c312e6f6d32fffd6793fe574d9597ac27b762d87a8d3c9')
    sys.path[:0]=[str(JOB.parent),str(F.parent)]
    import job29r2 as job
    need(Path(job.__file__).resolve()==JOB and Path(job.f.__file__).resolve()==F,'common-origin')
    need(job.f.NAMES==NAMES and Path(job.control.__file__).resolve()==CTL,'supervision')
    return job

def load(name):
    need(name in NAMES,'cell')
    dense=None
    if name=='DenseTNT':
        # Load the custodian's own two R9 modules first, verify both, keep their
        # references in dense_m. Unqualify only those two validated new imports.
        names=('r9_input','primitives')
        need(all(k not in sys.modules for k in (*names,'dense_m','f029')),'fresh-dense-worker')
        pinned(DENSE,'321e4e9f39f56277e6257879ef34fb59b58f156c53a6a0c1cef950ef67cbe422')
        sys.path.insert(0,str(DENSE.parent))
        import dense_m as dense
        need(Path(dense.__file__).resolve()==DENSE,'dense-origin')
        for k,m,(rel,h) in zip(names,(dense.r9,dense.r9.r),dense.SOURCES[:2]):
            need(sys.modules[k] is m and Path(m.__file__).resolve()==ROOT/rel,'dense-origin')
            pinned(ROOT/rel,h)
        for k in names: del sys.modules[k]
    job=engine()
    if dense is not None:
        need(dense.r9 is not job.f.ndp.r9 and dense.r9.r is not job.f.ndp.r and
             dense.intake is job.f.intake_h and dense.world is job.f.w,'software-isolation')
    return NS(name=name,job=job,reader=dense or job.f.ndp)

def adapt(ctx,proj,view):
    f=ctx.job.f
    need(type(proj) is ctx.reader.Projection and type(view) is f.link.View,'projection')
    need(view==proj.view and view.cell==proj.cell.name==ctx.name and view.name=='F0-29'
         and view.axis==proj.cell.keys and view.columns==proj.cell.columns==ctx.reader.COLUMNS,'view')
    if ctx.name=='DenseTNT':
        # Positional aliases only. Never transform coordinates or change units.
        v=replace(view,columns=f.ndp.COLUMNS)
        c=replace(proj.cell,columns=f.ndp.COLUMNS)
        return replace(proj,cell=c,view=v),v
    return proj,view

def execute(ctx,owner,teacher,report,*,progress=None):
    need(callable(owner) and callable(teacher) and type(report) is dict and not report,'scope')
    calls=reads=0
    returned=False
    def run(read):
        nonlocal calls,returned
        calls+=1
        need(calls==1 and callable(read),'consumed')
        def take():
            nonlocal reads
            reads+=1
            need(reads==1,'read-once')
            return adapt(ctx,*read())
        result=ctx.job.workload(ctx.name,take,teacher,report,progress=progress)
        returned=True
        return result
    owner(run)
    need(returned and calls==reads==1,'incomplete-owner')

def worker(ctx,owner,teacher,*,channels):
    """The original launcher passes only the application ends of six
    pre-created duplex pipes. It retains worker ownership and checks exits.
    """
    if ctx.name not in NAMES or sys.argv[1:]!=[FLAG,ctx.name]: return 1
    with os.fdopen(os.dup(1),'wb') as admin:
        with open(os.devnull,'wb') as sink:
            os.dup2(sink.fileno(),1)
            os.dup2(sink.fileno(),2)
        report={}
        team=None
        try:
            profile=ctx.job.link.paired_h
            endpoints=tuple(channels)
            need(len(endpoints)==profile.TEAM_SIZE,'worker-count')
            with profile.attached(endpoints) as team:
                profile.require_team()
                # Single byte event codes precede the original terminal ASCII JSON.
                events=tuple(ctx.job.control.LABELS[1:])+('block-sent','block-returned','first-world-complete')
                def progress(label):
                    admin.write(bytes((128+events.index(label),)))
                    admin.flush()
                team.progress=progress if ctx.name=='NDPNet' else None
                execute(ctx,owner,teacher,report,progress=team.progress)
            ok=True
        except BaseException as exc:
            ok=False
            kind=next((t.__name__ for t in (ValueError,TypeError,RuntimeError,AssertionError,
                       MemoryError,PermissionError,OSError,EOFError,TimeoutError,KeyError,
                       IndexError,OverflowError,FloatingPointError,BrokenPipeError,SystemExit)
                       if type(exc) is t),'Other')
            if type(exc) is ValueError and getattr(exc,'nd_gate',False) is True:
                kind='ValueErrorGate'
        safe=ctx.job.control._project(report,ok)
        if not ok and ctx.name=='NDPNet':
            failed=safe['failed_stages']
            stage=next((s for s in ctx.job.control.LABELS if s!='total' and s in failed),
                       'total' if 'total' in failed else 'unknown')
            safe['first_failure']=[stage,kind,team is not None and team.received is True]
        admin.write(json.dumps(safe,allow_nan=False,separators=(',',':')).encode('ascii'))
    return 0 if ok else 1

def supervise(name,entry,digest):
    """One reviewed local owner script, one child, no launch retry or results file."""
    path=Path(entry)
    need(name in NAMES and path.is_absolute() and path.suffix=='.py' and path.resolve()==path
         and ROOT in path.parents,'entry')
    pinned(path,digest)
    job=engine()
    try:
        done=subprocess.run([sys.executable,'-IB','-X','utf8',str(path),FLAG,name],
            stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,check=False)
    except OSError:
        return dict(terminal='incomplete',worker_exit=None,stages={},sample_misses=None,
                    unmeasured=list(job.control.LABELS),failed_stages=[])
    return job.control._finish(done.stdout,done.returncode)
