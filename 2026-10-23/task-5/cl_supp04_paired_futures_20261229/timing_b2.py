import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fixtures import make
from paired_b2 import *
def check(key,x,y):
    say(key,'observed',x,'expected',y)
    if x!=y:raise AssertionError(key)
def compact(v):
    if isinstance(v,(np.integer,np.bool_)):return v.item()
    if isinstance(v,float) and not math.isfinite(v):return str(v)
    if isinstance(v,list):return [compact(t) for t in v]
    if isinstance(v,dict):return {k:compact(t) for k,t in v.items()}
    return v
def run():
    bind(['base.py','fixtures.py','paired_b2.py','Kernel.cs','worker.ps1','timing_b2.py','timeplan_b2.md','records/fit.tsv'])
    start=time.perf_counter()
    cells=[]
    with Engine() as eng:
        for seed in common.SEEDS:
            at=time.perf_counter()
            say('BEGIN seed',seed,'running seconds',at-start)
            z=make(5858,seed,'both',True)
            sizes=np.array([np.count_nonzero(r['kind']==C.A_REP) for r in z.acts.values()])
            wanted=31*(1+np.arange(5858)%3)
            say('seed',seed,'generation sec',time.perf_counter()-at,'X',digest(z.X),'error',digest(z.E),'peak',peak(),'folds',np.bincount(z.d.fold))
            check('full', (z.d.n,len(sizes),z.X.shape,z.E.shape,digest(sizes)),(5858,5858,(5858,36),(5858,30,2),digest(wanted)))
            test=sizes.copy();test[0]-=1
            check('negative lose one swap',digest(test)==digest(wanted),False)
            say('swaps',int(sizes.sum()),'expected',int(wanted.sum()))
            v=calculate(z,eng,True)
            cells.append(v)
            say('END seed',seed,'wall seconds',time.perf_counter()-at,'total',time.perf_counter()-start)
            del z
            gc.collect()
        check('Q,R,D both J',eng.count,3*5858*5*40*2)
        say('certificate max mm observed',eng.gap,'expected <=',.001)
        say('process peak before bands',peak(),eng.high)
    b=bands(cells)
    check('point and draws',len(b.denom),2001)
    data=dict(shared_draws=b.draw,summary=b.summary,allwin=b.all,agreement=b.agreement,rank_digests=[v.ranks for v in cells],
              choices=[dict(QRD=v.main.chosen,odd=v.odd.chosen,point=v.old.chosen,N6=v.n6,keys=v.keys) for v in cells])
    with (REC/'b2/timed.json').open('x',encoding='utf8') as f:json.dump(compact(data),f,ensure_ascii=False,allow_nan=False)
    with (REC/'b2/timed.npz').open('xb') as f:
        np.savez(f,**{'windows_'+k:np.stack([v.stats[k] for v in cells]) for k in b.rep},**{'draws_'+k:x for k,x in b.rep.items()})
    end=time.perf_counter()
    say('FULL COMPLETE','wall_s',end-start,'python_peak_bytes',peak(),'worker_peak_bytes',eng.high,
        'sum_of_peaks_upper_bytes',peak()+eng.high,'seeds',len(cells),'draws',len(b.denom)-1)
if __name__=='__main__':run()
