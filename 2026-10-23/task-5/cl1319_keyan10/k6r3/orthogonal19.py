"""In-memory same-draw comparator for synthetic E9. No file APIs or truth input."""
import numpy as np
from .fixed19 import same,check

class Check:
    def __init__(self,main,coverage_evidence):
        self.m=main
        self.evidence=coverage_evidence
        self.pending={}
        self.ratios={}
        self.cv=set()
        self.seen=set()
    def seed(self,key,s,ordered,db,meta,p,xs,moves,parts):
        check(s not in self.pending and key not in self.seen and p['seed']==s==db.seed)
        j,a,k,b=key
        check(p['scope']=='E9' and p['model']=='DenseTNT')
        si=tuple(self.m.SEEDS).index(s)
        src,counts=db.source(si,j,a,k,b)
        check(counts==moves and len(p['scenes'])==len(ordered))
        diffs=[]
        for row,m in zip(p['scenes'],ordered):
            w=row['id']
            check(w==m['id'] and row['fold']==self.m.common.fold_of(w))
            _,_,valid,y=src.read(s,w)
            x=db.raw[w]
            raw=x.bank.get(x.index)[0]
            top=int(np.argmax(raw[360:366]))
            best=raw[:360].reshape(6,30,2)[top]
            check(valid.all() and top==row['top1'][0])
            def cost(v):return 1000*np.hypot(v[:,0]-y[:,0],v[:,1]-y[:,1]).mean()
            same(cost(best),row['action_ade'][0])
            diffs.append(np.nan if m['cv'] is None else cost(best)-cost(m['cv']))
        check(not src.y)
        cv=np.asarray(diffs)
        n=int(np.isfinite(cv).sum())
        check(n==p['gate']['n'])
        passed=False
        if n>4:
            rng=np.random.Generator(np.random.PCG64(self.m.common.MATRIX_SEED))
            ix=rng.integers(0,len(cv),size=(2000,len(cv)))
            draw=np.nanmean(cv[ix],axis=1)
            ci=np.nanquantile(draw,[.025,.975])
            same(ci,[p['gate']['low'],p['gate']['high']])
            same(float(np.nanmean(cv)),p['gate']['point'])
            passed=bool(np.isfinite(ci[1]) and ci[1]<0)
        check(passed==p['gate']['pass'])
        from .placebo19 import seed_ratios
        self.ratios[s]=seed_ratios(self.m,p,parts)
        self.cv.add(passed)
        self.pending[s]=(key,passed,{v:xs[s,v][:,:,2].copy() for v in self.m.VIEWS})
        return True
    def joint(self,key,summary,cells):
        check(tuple(self.pending)==tuple(self.m.SEEDS))
        check(all(v[0]==key for v in self.pending.values()))
        good=tuple(s for s,x in self.pending.items() if x[1])
        check(list(good)==summary['passing'])
        for subset in [(s,) for s in good]+([good] if len(good)>=2 else []):
            ref=summary if len(subset)>1 else summary['per_seed'][str(subset[0])]
            for v in self.m.VIEWS:
                x=np.mean([self.pending[s][2][v] for s in subset],axis=0)
                rng=np.random.Generator(np.random.PCG64(self.m.common.MATRIX_SEED))
                draws=[]
                for i in range(0,20000,100):
                    ix=rng.integers(0,len(x),size=(100,len(x)))
                    draws.append(x[ix].mean(axis=1))
                bounds=np.quantile(np.concatenate(draws),[.025,.975],axis=0)
                for i,name in enumerate(('W4','W2')):
                    z=ref['views'][v][name]
                    check(z['undefined']==0)
                    same(float(x[:,i].mean()),z['point'])
                    same(bounds[:,i],z['A95'])
                    if (subset,v) in cells: same(cells[subset,v][name].U,z['point'])
        from .placebo19 import check_pool
        check_pool(self.ratios,good,summary)
        self.ratios.clear()
        self.pending.clear()
        self.seen.add(key)
        return True
    def coverage(self):
        check(len(self.seen)==107 and not self.pending)
        # External evidence for deliberately induced faults and both CV branch fixtures.
        return dict(oracle_agrees=True,faults_covered=self.evidence.faults() is True,
                    cv_both=self.evidence.cv_both() is True)
