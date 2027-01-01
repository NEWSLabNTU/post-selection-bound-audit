"""F0-29 same-batch mechanism and original simulation. No input reader."""
from pathlib import Path
from hashlib import sha256
import sys
import json
import os
import subprocess

D=Path(__file__).resolve().parent.parent
def pin(p,h):
    if sha256(p.read_bytes()).hexdigest()!=h: raise ValueError('source-'+p.name)
pin(D/'f029.py','61022891375dc8b3aee2acc6db01066d60dc1d28f121f12cae9e714a37b40547')
import f029 as f
from f029 import need, NS
from f029 import np, link, control
# The f029 and measured_next pins stay per cell. Keep the W6 calculation
# root and the actual 29+60+1 draw. These are staged software paths only.
_29={
    '6a96159b7be33c1935883c5cf4df189d1561ebae8dd2c487b83efd1e1c3d91c3':
        ('NDPNet','b3d705478827fa738a2ec973c59e2193522d80ab608843e5992bb6c69ab18bf7'),
    '7a45a3648521b730144c7e34d033c751d035d11c691cf693b4dee809a56dfb98':
        ('DenseTNT','c672d56b934fe67fc722e65087c1d28f1439e8fb98492fba563f01ba41afe8fa')}
_model,_teacher_sha=_29[f.PINS[f.I/'next/measured_next.py']]
_teacher_file=f.I/'29k/29n/r3/fit_n_r3.py'
pin(_teacher_file,_teacher_sha)
_common=f.ROOT/'cl1329_keyan11/mechanism_common_r16_synth_1228'
_s4=f.ROOT/'cl_supp04_paired_futures_20261229'
_core=f.ROOT/'cl1329_keyan11/b2_1226'
_sources={
    f.J/'profile_fields_j.py':'ba0c64d21de016ad235da8c3a70114edff254d90b72905b19b7c90169c6808e1',
    _s4/'cpu31/paired_cpu.py':'6d919f859935cc5bccb2bac26944d987a3a813875280b9b717946c233f3bab91',
    f.J/'packet_fields_j.py':'2566e525fea340c2e40d15edd4802ee840f90ebc6e9e39a05e1e14377bfb7e0c',
    f.J/'ledger_fields_j.py':'fc261ba513ac88bfa45d7504f72e362222249f9ca74b176dab77d3c038420d7a',
    f.J/'menu_fields_j.py':'29bfaaef1c2b4bb186205f17c43f033e545ddd74e90d6ba48cb74e87d2116d02',
    _core/'null_core.py':'0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6',
    _common/'account16.py':'0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde',
    _common/'book16.py':'6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83',
    _common/'exact16.py':'377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc',
    _s4/'base.py':'c9f7af7aad8e3eed421cd7161712e1ac8a922a3c71917ad1314c18cf2816f6fa',
    _s4/'paired_b3.py':'cb0d23536200fe19f2fa9edd98993e274b43ea0fdfb5447b2d362d21524fdb4f',
    _s4/'records/fit.tsv':'6b996a7f022fd3481c5f6b9a192783a285b1a1b73d4520a7a6b17952f9c68f63'}
for path,h in _sources.items():pin(path,h)
sys.path[:0]=[str(p) for p in (f.J,_s4,_common,_core)]
import measured_next
need(measured_next is control.meter and Path(measured_next.__file__).resolve()==f.I/'next/measured_next.py','measured-origin')
import packet_fields_j as pkt
import ledger_fields_j as ledger
for mod,base in [(f,D),(pkt,f.J),(ledger,f.J)]:
    need(Path(mod.__file__).resolve()==base/(mod.__name__+'.py'),'origin')
need(pkt.c is f.packet.c and pkt.link is link,'identity')

for path in _sources:
    if path.suffix=='.py':
        need(Path(sys.modules['cpu31.paired_cpu' if path.name=='paired_cpu.py' else path.stem].__file__).resolve()==path,'common-origin')

def _references(cell,prior):
    # Already authenticated, per model and seed, in the original full order.
    # Never infer a gate from a signed gain or treat a missing record as zero.
    need(set(prior)==set(pkt.TAGS),'first-tags')
    live=set(cell.live)
    axis=tuple((key,int(r.fold),i in live) for i,(key,r) in enumerate(zip(cell.keys,cell.records[0])))
    off=np.array([not v[2] for v in axis])
    gain={k:[] for k in pkt.OLD}
    tol=[]
    for tag,seed in zip(pkt.TAGS,pkt.s4.common.SEEDS):
        item=prior[tag]
        need(item['model']==cell.name and item['seed']==seed==int('202610'+tag)
             and tuple(item['axis'])==cell.keys,'first-identity')
        t=item['tol_mm']
        need(not isinstance(t,(bool,np.bool_)) and np.isfinite(t) and t>=0,'first-tolerance')
        tol.append(float(t))
        for arm in pkt.OLD:
            a=np.asarray(item['gain_mm'][arm])
            need(a.shape==off.shape and a.dtype==np.float64 and np.isfinite(a).all()
                 and not a[off].any(),'first-gains')
            gain[arm].append(a)
    return NS(axis=axis,atol_mm=tuple(tol),gain_mm={k:np.stack(v) for k,v in gain.items()})

def _evidence(cell,prior,out):
    # Optional projections from this same authenticated seed and scope only.
    # 'stored' and 'reconstructed' are full-axis bool masks; counts use the
    # same eligibility and unit. An absent projection triggers no other read.
    sources=[]
    for tag,g in zip(pkt.TAGS,out.held):
        item=prior[tag].get('gates') or {}
        src={'C':'eligibility'}
        for label,field in (('S','m'),('CG','h'),('N6','nh')):
            current=np.zeros(len(cell.keys),bool)
            current[list(cell.live)]=[r.values[field] for r in g]
            src[label]='unavailable'
            for level in ('stored','reconstructed'):
                supplied=item.get(level,{}).get(label)
                if supplied is None:continue
                mask=np.asarray(supplied)
                need(mask.dtype.kind=='b' and np.array_equal(current,mask),'first-gate')
                if src[label]=='unavailable':src[label]=level
            count=item.get('counts',{}).get(label)
            if count is not None:
                need(isinstance(count,(int,np.integer)) and not isinstance(count,(bool,np.bool_))
                     and count==int(current.sum()),'first-count')
                if src[label]=='unavailable':src[label]='count'
        sources.append(src)
    return tuple(sources)

def mechanism(src,ids,prior,origin,eng,*,teacher):
    """Use the holder's already projected F0-29 cell/view, original draw
    prefix, first-read projections and one bank. No simulation workload().
    origin.acts[tag][full_index] carries the bound native M6 and k0 only.
    """
    cell,view,bank=src.cell,src.view,origin.bank
    impl=pkt.s4
    need(type(eng) is measured_next.Engine31H2 and sys.platform=='linux' and
         Path(eng._lib._name)==_s4/'cpu31/libpaired_cpu.so','cpu31-engine')
    bound=sys.modules[teacher.__module__]
    need(teacher is bound.teacher and Path(bound.__file__).resolve()==_teacher_file,'teacher')
    need(cell.name==view.cell==_model and view.name=='F0-29' and view.axis==cell.keys
         and view.columns==cell.columns==f.ndp.COLUMNS and len(cell.records)==3
         and cell.live==tuple(i for i,r in enumerate(cell.records[0]) if r.positions)
         and len(set(cell.keys))==len(cell.keys)==len(bank) and set(origin.acts)==set(pkt.TAGS),
         'T1-origin')
    link.paired_h.require_team()
    need(len(ids)==impl.common.PREFIX_ROWS==2000,'prefix')
    link.paired_h.schedule_ok(ids,len(cell.keys))
    first=_references(cell,prior)
    retain=NS(impl=impl,first=first,acts=origin.acts,eng=eng,cells=[])
    out=collect(src,bank,teacher,retain=retain)
    first.gate_sources=_evidence(cell,prior,out)
    out,reports=pkt.mechanism(NS(cell=cell,bank=bank),ids,out,first,retain.cells)
    need(reports.profiled[4]['draws']==len(reports.ledger.draws)==len(reports.fixed.paired)==len(ids),'draws')
    return out,reports

readback=pkt.readback

def distinct(loss):
    need('fine_W' in loss and 'W3' in loss,'two-W-fields')

def collect(src,bank,teacher,*,retain=None):
    # Equivalent stream assembly to packet_fields_j.consume, using the T1 checks
    # and a width derived from the actual 29-column view. No AB/WF masquerade.
    need(callable(teacher),'T1-teacher')
    cell=src.cell
    rows=[{} for _ in range(3)]
    trace={}
    draw=f.draw29()
    stream=teacher(src,bank) if retain is None else teacher(src,bank,retain=retain)
    for j,a,p in f.stream(cell,bank,stream):
        if retain is not None:
            need(p.z is retain.z and p.first is retain.first and p.impl is retain.impl,'T1-fold')
            ix=p.test
            need(np.array_equal(p.arms['C'].act[ix],p.z.d.repl[ix]),'C-eligibility')
            for arm in pkt.OLD:
                need(np.all(np.abs(p.arms[arm].gain_mm[ix]-p.first.gain_mm[arm][j,ix])<=p.atol_mm),
                     'first-fold-gain')
        group,trace[j,a]=pkt.fold_records(cell,bank,p,j,a,draw,f.check)
        need(not rows[j].keys() & group.keys(),'repeat')
        for v in group.values(): distinct(v.loss)
        rows[j].update(group)
        if retain is not None and a==4:
            # Use the live calibration inputs once, before the generator moves
            # to the next seed. Keep only the S4 fields consumed downstream.
            impl=retain.impl
            seed=impl.common.SEEDS[j]
            result=impl.calculate(retain.z,retain.eng,retain_qr=('WOMD',cell.name,seed))
            kappa=tuple(tuple(row['kappa'] for row in fold) for fold in result.main.chosen)
            retain.cells.append(NS(stats=result.stats,keys=result.keys,repl=result.repl,qr=result.qr,kappa=kappa))
            del result,retain.z
    if retain is not None:return pkt.finish(cell,rows,trace)
    need(all(set(g)==set(cell.live) for g in rows),'support')
    held=tuple(tuple(g[i] for i in cell.live) for g in rows)
    fields=tuple(v.row for g in held for v in g)
    link.entry.bind(cell,bank,fields,tuple(tuple(v.window for v in g) for g in held))
    errors=np.array([[v.errors for v in g] for g in held])
    unresolved=tuple((j,a,k,arm) for (j,a),t in trace.items() for k,arm in t.unresolved)
    return NS(rows=fields,held=held,traces=trace,groups=link.entry.groups(fields,errors),unresolved=unresolved)

def workload(name,read,teacher,report):
    need(name in f.NAMES and type(report) is dict and not report,'start')
    link.paired_h.require_team()
    m=link.Meter()
    result={}
    report.update(completed=[],terminal='pending-external-exit',failure_class=None)
    try:
        with m.measure(report):
            with m.stage('read'):
                need(callable(teacher),'T1-teacher')
                proj,view=read()
            with m.stage('project-and-draw'):
                src=f.prepare(proj,view,name)
                del proj
                ids=link.paired_h.schedule(len(src.cell.keys))
                ids.setflags(write=False)
            for code,_ in f.w.ORDER:
                with m.stage(code+'/generate'):
                    bank=f.bank_for(src,code)
                with m.stage(code+'/fit-combine'):
                    out=collect(src,bank,teacher)
                with m.stage(code+'/fixed'):
                    fixed=pkt.c.fixed_bands(src.cell,out,ids)
                    terms=ledger.series(src.cell,out,ids)
                with m.stage(code+'/profile'):
                    profile=link.paired_h.paired(src.cell,out.rows,ids)
                    need(profile[4]['draws']==len(terms.draws)==len(fixed.paired)==len(ids)==2000,'draws')
                result[code]=NS(combined=out,fixed=fixed,terms=terms,profile=profile)
                report['completed'].append(code)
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

