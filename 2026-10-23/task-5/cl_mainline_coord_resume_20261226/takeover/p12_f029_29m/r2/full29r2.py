from pathlib import Path
import sys
D=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(D))
sys.path.insert(0,str(D/'r2'))
import job29r2 as j
j.pin(D/'verify29.py','1942021c935b9b058ba5d0ccb68e0ef6c11910e6d20fff1e94065a545887d60c')
import importlib.util
spec=importlib.util.spec_from_file_location('p12_f029_local_verify',D/'verify29.py')
t=importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)
j.need(Path(t.__file__).resolve()==D/'verify29.py','local-verify')

def synthetic_owner(run):
    # Fresh artificial calls. No original station load or protected inputs.
    result=run(t.project,t.stream)
    j.need(tuple(result)==j.control.WORLDS,'worlds')
    for obj in result.values():
        out=obj.combined
        j.need(len(out.traces)==15 and len(out.rows)==15 and not out.unresolved,'reduction')
        j.need(all(len(y.student)==5 for y in out.traces.values()),'student-trace')
        j.need(all(v.loss['W3']==v.loss['W'] and v.loss['fine_W']==v.loss['B']
            for g in out.held for v in g),'closed-action')
        j.need(obj.terms.unresolved==out.unresolved,'unresolved')
        j.need(obj.profile[4]['draws']==2000,'schedule')

def main():
    t.reject('no fine',lambda:j.distinct({'W3':1.}),'two-W-fields')
    t.reject('schedule',lambda:j.link.paired_h.schedule_ok(j.np.zeros((12,6),dtype=j.np.int64),6),'draw-axis')
    rep={}
    t.reject('Dense missing teacher',lambda:j.workload('DenseTNT',t.dense,None,rep),'T1-teacher')
    t.ck('failed stage',rep['failed_stages'],['total','read'])
    t.ck('none completed',rep['completed'],[])
    t.ck('absent report',j.control._finish(b'',0)['terminal'],'incomplete')
    t.ck('nonzero status',j.control._finish(b'',1)['worker_exit'],1)
    receipt=j.wait_fixture('NDPNet')
    print('admin',receipt,flush=True)
    t.ck('actual child exit',receipt['worker_exit'],0)
    t.ck('stages',len(receipt['stages']),19)
    t.ck('misses',receipt['sample_misses'],0)
    t.ck('PC synthetic only',receipt['terminal'],'ok')
    print('RESULT: PASS')
if __name__=='__main__':
    if not sys.argv[1:]:main()
    elif sys.argv[1:]==['--synthetic-only','NDPNet']:sys.exit(j.child('NDPNet',synthetic_owner))
    else:raise ValueError('synthetic-only')

