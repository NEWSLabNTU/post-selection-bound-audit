"""In-memory same-draw comparator for synthetic E9. No file APIs or truth input."""
import numpy as np
from .fixed19 import same,check

DIRECTED=(0,'P2',4,0)
FAULTS=('physical','fold','views','sign','arms','native','draw','pool','failed','report')

class Coverage:
    """Fresh instance per E9. No receipt overrides, no I/O, no natural gate edits."""
    def __init__(self,main):
        self.main=main
        self.products=[]
        self.parts={}
        self.detected=set()
        self.by_seed={}
        self.branches=set()
        self.events=[]
        self.endpoints={}
        self.finished=False

    def pair(self,name,verify,positive,negative):
        check(not self.finished and name in FAULTS and name not in self.detected)
        verify(positive)
        try:
            verify(negative)
        except ValueError as exc:
            if exc.args!=('K6 identity/numeric mismatch',): raise
            owner=next((s for s,z in self.by_seed.items() if self.detected is z),'joint')
            trace=exc.__traceback__
            while trace.tb_next is not None:
                trace=trace.tb_next
            self.events.append((DIRECTED,owner,name,'control_accepted','mutation_rejected',
                                trace.tb_frame.f_globals.get('__name__'),trace.tb_lineno))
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
        self.detected=self.by_seed[s]=set()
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
                              z['S_action'],('R',1+z['S_action'][1]%31,z['S_action'][2]))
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
        raw=m.joint('NDPNet',products,self.parts)
        out=m.disclosure(raw)
        from k6_directed_pc import inspect_directed
        check(out['status'] not in self.endpoints)
        self.endpoints[out['status']]=inspect_directed(products,raw,good)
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
            self.detected=set()
            self.directed((-1.,-1.,1.),ratios,pending)
            self.directed((-1.,1.,1.),ratios,pending)
        finally:
            self.products.clear()
            self.parts.clear()
        self.finished=True

    def faults(self):
        entries={(s,n) for _,s,n,*_ in self.events}
        wanted={(s,k) for s in self.main.SEEDS for k in FAULTS[:7]}|{('joint',k) for k in FAULTS[7:]}
        return (entries==wanted and len(self.events)==len(wanted)
                and self.finished and self.detected==set(FAULTS[7:]) and len(self.by_seed)==3
                and all(v==set(FAULTS[:7]) for v in self.by_seed.values()))

    def cv_both(self):
        return self.finished and self.branches=={'joint','seed only'}
