"""Synthetic owner only. No credential, path to data, real reader or fit."""
import os
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parent))
import supervise_p12_open as s

WORLDS = ['AB','none','A','B']
STAGES = ['total','read','project-and-draw'] + [x+'/'+y for x in WORLDS
           for y in ('generate','fit-combine','fixed','profile')]
MARK = 'SYNTHETIC-PRIVATE-FIELD'
class Result:
    def __reduce__(self):raise ValueError(MARK)
    def __repr__(self):raise ValueError(MARK)

if __name__ == '__main__':
    cell = sys.argv[-1]
    mode = os.environ['P12_SUPERVISION_CASE']
    original = s._entry(cell)
    expected = {'Wayformer':('measured_next','wayformer'),'AutoBot':('autobot_next_r2','autobot')}[cell]
    if (original.__module__,original.__name__) != expected:raise SystemExit(30)
    own = object()
    reads = []
    kept = []
    def stub(reader,report):
        if reader is not own or reads or report:raise SystemExit(31)
        reads.append(1)
        rows = {k:dict(seconds=2,tree_peak_rss_bytes=4096,status='ok',misses=0,samples=2,
                       detail=MARK) for k in STAGES}
        if mode=='missing':rows['read']['seconds']=None
        report.update(completed=WORLDS,terminal='pending-external-exit',failure_class=None,
                      stages=rows,resource_error=None,failed_stages=[],unmeasured=[],sample_misses=0,
                      science=MARK,path=MARK,identity=MARK)
        print(MARK,flush=True)
        print(MARK,file=sys.stderr,flush=True)
        return Result()
    # Replace only the callable in this child, after resolving the actual import.
    setattr(sys.modules[original.__module__],original.__name__,stub)
    def owner(run):
        kept.append(run(own))
        if mode=='repeat':
            try:run(own)
            except RuntimeError as exc:
                if exc.args!=('consumed',):raise
                kept.append('blocked')
        if mode=='failure':raise ValueError(MARK)
    code=s.worker(cell,owner)
    if reads!=[1] or not kept or type(kept[0]) is not Result:raise SystemExit(32)
    if mode=='repeat' and kept[1:]!=['blocked']:raise SystemExit(33)
    raise SystemExit(17 if mode=='late' and code==0 else code)
