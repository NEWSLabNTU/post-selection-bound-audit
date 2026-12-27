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
        evidence=p.pop('_tap24')
        if key==DIRECTED:
            check(type(self.evidence) is Coverage and self.evidence.main is self.m)
            check(n>4)
            self.evidence.seed24(p,parts,db,self.pending[s][2],ix[:2],evidence)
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
        if key==DIRECTED:
            self.evidence.joint24(self.ratios,self.pending)
        self.ratios.clear()
        self.pending.clear()
        self.seen.add(key)
        return True
    def coverage(self):
        check(len(self.seen)==107 and not self.pending)
        check(type(self.evidence) is Coverage and self.evidence.finished)
        # External evidence for deliberately induced faults and both CV branch fixtures.
        return dict(oracle_agrees=True,faults_covered=self.evidence.faults() is True,
                    cv_both=self.evidence.cv_both() is True)

# One existing acceptance group, after full107 authorization only.
DIRECTED=(0,'P2',4,0)
FAULTS=('physical','fold','views','sign','arms','native','draw','pool','failed','report')

class Coverage:
    """Fresh instance per E9. No receipt overrides, no I/O, no natural gate edits."""
    def __init__(self,main):
        self.main=main
        self.products=[]
        self.parts={}
        self.detected=set()
        self.branches=set()
        self.finished=False

    def pair(self,name,verify,positive,negative):
        check(not self.finished and name in FAULTS and name not in self.detected)
        verify(positive)
        try:
            verify(negative)
        except ValueError as exc:
            if exc.args!=('K6 identity/numeric mismatch',): raise
            self.detected.add(name)
        else:
            raise ValueError('undetected E9 fault '+name)

    def numeric(self,name,expected,live,wrong):
        if name in self.detected:return
        same(expected,live)
        check(np.shape(expected)==np.shape(wrong) and np.isfinite(wrong).all())
        if not np.allclose(expected,wrong,rtol=0,atol=1e-6):
            self.pair(name,lambda z:same(expected,z),live,wrong)

    def seed24(self,p,parts,db,ref,ix,evidence):
        s=p['seed']
        check(not self.finished and s==self.main.SEEDS[len(self.products)])
        self.products.append(p)
        self.parts[s]=parts
        rows=p['scenes']
        draw=evidence['draw']
        def verify_draw(z):
            check(z.dtype==ix.dtype and np.array_equal(z,ix))
        if 'draw' not in self.detected:
            wrong=draw.copy()
            wrong[0]=draw[1]
            self.pair('draw',verify_draw,draw,wrong)
        else:
            verify_draw(draw)
        # Independent roster from original cached metadata, not the fit selector.
        meta=[db.raw[r['id']].m for r in rows]
        f=np.array([self.main.common.fold_of(m['id']) for m in meta])
        eligible=np.array([bool(m['outside']) for m in meta])
        expected=eligible & (f!=0) & (f!=1)
        def verify_fit(z):
            check(z.dtype==np.bool_ and np.array_equal(z,expected))
        check(tuple(evidence['masks'])==tuple(self.main.VIEWS))
        for mask in evidence['masks'].values():
            check(isinstance(mask,np.ndarray))
            if 'fold' not in self.detected:
                wrong=mask.copy()
                wrong[eligible & (f==1)]=True
                self.pair('fold',verify_fit,mask,wrong)
            else:
                verify_fit(mask)
        v,w=self.main.VIEWS
        live=np.array([[[r[t]['W4'],r[t]['W2']] for r in rows] for t in (v,w)])
        self.numeric('views',np.stack((ref[v],ref[w])),live,live[::-1])
        for t in (v,w):
            for i,r in enumerate(rows):
                z=r[t]
                u,h=ref[t][i]
                if 'sign' not in self.detected:
                    self.numeric('sign',u,z['W4'],-z['W4'])
                if z['S_abstain']:continue
                j=r['actions'].index(z['S_action'])
                check(j>0 and z['S_action'][0]=='R')
                if 'physical' not in self.detected:
                    menu=db.raw[r['id']].keys
                    self.pair('physical',lambda k:check(tuple(k)==tuple(menu[j])),
                              z['S_action'],menu[0])
                self.numeric('arms',[u,h],[z['W4'],z['W2']],
                             [z['S']-z['C_eval'],z['N6']-z['S']])
                self.numeric('native',u+h,z['W1'],r['action_ade'][0]-r['action_ade'][j])
                if {'arms','native','physical','sign'}<=self.detected:break

    def directed(self,signs,ratios,pending):
        from .placebo19 import check_pool
        m=self.main
        good=tuple(s for s,x in zip(m.SEEDS,signs) if x<0)
        products=[]
        for p,x in zip(self.products,signs):
            # Constant synthetic model-minus-CV differences. Every resample has this mean.
            n=len(p['scenes'])
            gate=m.r.items18.usability_gate({'model_minus_CV':dict(n=n,mean=x,ci95=[x,x])})
            check(gate==dict(n=n,point=x,low=x,high=x,**{'pass':x<0}))
            products.append(dict(p,gate=gate))
        # Original deterministic matrix and digest check. No refit or new source.
        out=m.disclosure(m.joint('DenseTNT',products,self.parts))
        joint=len(good)==2
        check(out['passing']==list(good) and out['n_passing']==len(good))
        check(out['status']==('joint' if joint else 'seed only'))
        check(set(out['per_seed'])==set(map(str,good)) and ('views' in out)==joint)
        check_pool(ratios,good,out)
        for subset in [(s,) for s in good]+([good] if joint else []):
            report=out if len(subset)>1 else out['per_seed'][str(subset[0])]
            for v in m.VIEWS:
                expected=np.mean([pending[s][2][v] for s in subset],axis=0).mean(axis=0)
                rows=report['views'][v]
                values=[rows[k]['point'] for k in ('W4','W2')]
                same(expected,values)
                if len(subset)>1:self.numeric('report',expected,values,values[::-1])
        if joint:
            self.pair('failed',lambda z:check(z==list(good)),out['passing'],
                      out['passing']+[m.SEEDS[-1]])
            table=out['mean_of_ratios']
            for k,row in table.items():
                if row.get('point') is None:continue
                a,c,b,d=sum(self.parts[s][k][0] for s in good)
                if not c or not b or not d:continue
                wrong=float((a/c)/(b/d))
                if not np.isfinite(wrong) or abs(wrong-row['point'])<=2e-6:continue
                mutant=dict(table)
                mutant[k]=dict(row,point=wrong)
                self.pair('pool',lambda z:check_pool(ratios,good,z),out,
                          dict(out,mean_of_ratios=mutant))
                break
        self.branches.add(out['status'])

    def joint24(self,ratios,pending):
        check(not self.finished and tuple(self.parts)==tuple(self.main.SEEDS))
        try:
            self.directed((-1.,-1.,1.),ratios,pending)
            self.directed((-1.,1.,1.),ratios,pending)
        finally:
            self.products.clear()
            self.parts.clear()
        self.finished=True

    def faults(self):
        return self.finished and self.detected==set(FAULTS)

    def cv_both(self):
        return self.finished and self.branches=={'joint','seed only'}
