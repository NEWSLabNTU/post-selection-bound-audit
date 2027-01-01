"""F0-29 mechanism. The holder binds its program versions and pre-attached
workers before intake. This module has no reader, simulation or launch path.
"""
from dataclasses import replace
from pathlib import Path
from hashlib import sha256
from types import SimpleNamespace as NS
import sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[6]
def need(ok, msg):
    if not ok: raise ValueError(msg)

def pinned(path,digest):
    raw=path.read_bytes()
    need(sha256(raw).hexdigest()==digest,'software-'+path.name)
    return raw

NAMES=('NDPNet','DenseTNT')
CELL='DenseTNT'
TEACHER=HERE/'r3/fit_n_r3.py'
TEACHER_PIN='c672d56b934fe67fc722e65087c1d28f1439e8fb98492fba563f01ba41afe8fa'
F=ROOT/'cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/f029.py'
JOB=ROOT/'cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py'
DENSE=ROOT/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/dense_m.py'
CTL=ROOT/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py'
def engine(software):
    pinned(F,software[F.relative_to(ROOT).as_posix()])
    pinned(JOB,software[JOB.relative_to(ROOT).as_posix()])
    sys.path[:0]=[str(JOB.parent),str(F.parent)]
    import job29r2 as job
    need(Path(job.__file__).resolve()==JOB and Path(job.f.__file__).resolve()==F,'common-origin')
    need(job.f.NAMES==NAMES and Path(job.control.__file__).resolve()==CTL,'supervision')
    return job

def load(name,*,software):
    """software maps T5-relative POSIX paths to already approved SHA256s."""
    need(name==CELL,'cell')
    dense=None
    if name=='DenseTNT':
        # Load the custodian's own two R9 modules first, verify both, keep their
        # references in dense_m. Unqualify only those two validated new imports.
        names=('r9_input','primitives')
        need(all(k not in sys.modules for k in (*names,'dense_m','f029')),'fresh-dense-worker')
        pinned(DENSE,software[DENSE.relative_to(ROOT).as_posix()])
        sys.path.insert(0,str(DENSE.parent))
        import dense_m as dense
        need(Path(dense.__file__).resolve()==DENSE,'dense-origin')
        for k,m,(rel,h) in zip(names,(dense.r9,dense.r9.r),dense.SOURCES[:2]):
            need(sys.modules[k] is m and Path(m.__file__).resolve()==ROOT/rel,'dense-origin')
            pinned(ROOT/rel,h)
        for k in names: del sys.modules[k]
    job=engine(software)
    if dense is not None:
        need(dense.r9 is not job.f.ndp.r9 and dense.r9.r is not job.f.ndp.r and
             dense.intake is job.f.intake_h and dense.world is job.f.w,'software-isolation')
    measured=sys.modules['measured_next']
    need(job.link is measured.link and job.link.paired_h.TEAM_SIZE==6,'common-29')
    need(job.readback is job.pkt.readback and callable(job.mechanism),'mechanism')
    for key in ('profile','train','packet','ledger','menu','s4base','s4prod'):
        path,h=measured.MECHANISM[key]
        need(Path(sys.modules[Path(path).stem].__file__).resolve()==ROOT/path,'module-origin')
    pinned(TEACHER,TEACHER_PIN)
    sys.path.insert(0,str(TEACHER.parent))
    import fit_n_r3
    need(Path(fit_n_r3.__file__).resolve()==TEACHER,'teacher-origin')
    return NS(name=name,job=job,reader=dense or job.f.ndp,
              teacher=fit_n_r3.teacher,Engine31H2=measured.Engine31H2)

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

def mechanism(ctx,proj,view,ids,prior,origin,eng,*,write_readback):
    """Use the single owner projection and bank. Only the protected projection
    goes to the holder's writer, which returns its authenticated readback.
    The owner already holds the original six attached channels and draw IDs.
    """
    job=ctx.job
    job.link.paired_h.require_team()
    need(type(eng) is ctx.Engine31H2 and callable(write_readback),'owner-ports')
    proj,view=adapt(ctx,proj,view)
    src=job.f.prepare(proj,view,ctx.name)
    out,reports=job.mechanism(src,ids,prior,origin,eng,teacher=ctx.teacher)
    stored=write_readback(out.protected)
    job.readback(out.protected,stored,out.tolerances_mm)
    return reports
