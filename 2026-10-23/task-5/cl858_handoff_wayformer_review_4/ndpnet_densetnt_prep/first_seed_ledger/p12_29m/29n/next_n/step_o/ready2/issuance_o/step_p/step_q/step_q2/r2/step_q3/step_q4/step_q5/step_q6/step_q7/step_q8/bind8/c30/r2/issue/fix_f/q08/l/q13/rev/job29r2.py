"""F0-29 synthetic-only job seam. No launcher for a site or real-input reader."""
from pathlib import Path
from hashlib import sha256
import sys
import json
import os
import subprocess

D=Path(__file__).resolve().parent.parent
def pin(p,h):
    if sha256(p.read_bytes()).hexdigest()!=h: raise ValueError('source-'+p.name)
pin(D/'f029.py','f564117c72fff25dc48e569c778173671986cfddecbcc7478285c20ec5a24553')
import f029 as f
from f029 import need, NS
from f029 import np, link, control
pin(f.J/'packet_fields_j.py','7f0c7291d1697621e5db6f1c19267ea63cd415e1cab0d0cf005021d637b54219')
pin(f.J/'ledger_fields_j.py','0ce46d6d774e7a65616c31216834ee89346104037bdd7a6e49219a560759aae1')
import packet_fields_j as pkt
import ledger_fields_j as ledger
for mod,base in [(f,D),(pkt,f.J),(ledger,f.J)]:
    need(Path(mod.__file__).resolve()==base/(mod.__name__+'.py'),'origin')
need(pkt.c is f.packet.c and pkt.link is link,'identity')

def distinct(loss):
    need('fine_W' in loss and 'W3' in loss,'two-W-fields')

def collect(src,bank,teacher):
    # Equivalent stream assembly to packet_fields_j.consume, using the T1 checks
    # and a width derived from the actual 29-column view. No AB/WF masquerade.
    need(callable(teacher),'T1-teacher')
    cell=src.cell
    rows=[{} for _ in range(3)]
    trace={}
    draw=f.draw29()
    for j,a,p in f.stream(cell,bank,teacher(src,bank)):
        group,trace[j,a]=pkt.fold_records(cell,bank,p,j,a,draw,f.check)
        need(not rows[j].keys() & group.keys(),'repeat')
        for v in group.values(): distinct(v.loss)
        rows[j].update(group)
    need(all(set(g)==set(cell.live) for g in rows),'support')
    held=tuple(tuple(g[i] for i in cell.live) for g in rows)
    fields=tuple(v.row for g in held for v in g)
    link.entry.bind(cell,bank,fields,tuple(tuple(v.window for v in g) for g in held))
    errors=np.array([[v.errors for v in g] for g in held])
    unresolved=tuple((j,a,k,arm) for (j,a),t in trace.items() for k,arm in t.unresolved)
    return NS(rows=fields,held=held,traces=trace,groups=link.entry.groups(fields,errors),unresolved=unresolved)

def workload(name,read,teacher,report,*,progress=None):
    need(name in f.NAMES and type(report) is dict and not report,'start')
    link.paired_h.require_team()
    m=link.Meter()
    result={}
    report.update(completed=[],terminal='pending-external-exit',failure_class=None)
    try:
        with m.measure(report):
            with m.stage('read'):
                if progress: progress('read')
                need(callable(teacher),'T1-teacher')
                proj,view=read()
            with m.stage('project-and-draw'):
                if progress: progress('project-and-draw')
                src=f.prepare(proj,view,name)
                del proj
                ids=link.paired_h.schedule(len(src.cell.keys))
                ids.setflags(write=False)
            for code,_ in f.w.ORDER:
                with m.stage(code+'/generate'):
                    if progress: progress(code+'/generate')
                    bank=f.bank_for(src,code)
                with m.stage(code+'/fit-combine'):
                    if progress: progress(code+'/fit-combine')
                    out=collect(src,bank,teacher)
                with m.stage(code+'/fixed'):
                    if progress: progress(code+'/fixed')
                    fixed=pkt.c.fixed_bands(src.cell,out,ids)
                    terms=ledger.series(src.cell,out,ids)
                with m.stage(code+'/profile'):
                    if progress: progress(code+'/profile')
                    profile=link.paired_h.paired(src.cell,out.rows,ids)
                    need(profile[4]['draws']==len(terms.draws)==len(fixed.paired)==len(ids)==2000,'draws')
                result[code]=NS(combined=out,fixed=fixed,terms=terms,profile=profile)
                report['completed'].append(code)
                if progress and len(report['completed'])==1: progress('first-world-complete')
        return result
    except BaseException as exc:
        report['failure_class']=type(exc).__name__
        raise
    finally:
        stages=report.get('stages',m.rows)
        report['failed_stages']=[k for k,r in stages.items() if r['status']!='ok']
        report['unmeasured']=[k for k,r in stages.items() if not r['samples'] or r['seconds'] is None]
        report['sample_misses']=stages['total']['misses'] if 'total' in stages else None

def child(name,owner):
    # The original supervisor's entry branches are limited to AB/WF.
    # Use its restricted projection and parent reconciliation without changing either registry.
    need(name in f.NAMES and sys.argv[1:]==['--synthetic-only',name],'owner')
    fd=os.dup(1)
    with open(os.devnull,'wb') as sink:
        os.dup2(sink.fileno(),1)
        os.dup2(sink.fileno(),2)
    report={}
    called=0
    returned=False
    ok=False
    def run(read,teacher):
        nonlocal called,returned
        called+=1
        need(called==1,'consumed')
        result=workload(name,read,teacher,report)
        returned=True
        return result
    try:
        owner(run)
        ok=called==1 and returned
    except BaseException:
        ok=False
    with os.fdopen(fd,'wb') as admin:
        admin.write(json.dumps(control._project(report,ok),allow_nan=False,separators=(',',':')).encode('ascii'))
    return 0 if ok else 1

def wait_fixture(name):
    need(name in f.NAMES,'cell')
    # Only this local all-synthetic child, never an arbitrary worker path.
    proc=subprocess.run([sys.executable,'-IB','-X','utf8',str(D/'r2/full29r2.py'),'--synthetic-only',name],
         stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,check=False)
    return control._finish(proc.stdout,proc.returncode)

