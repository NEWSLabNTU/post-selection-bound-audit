"""Memory-only consumer for pre-bound NDPNet S5 inputs. No issuance, count, serialisation or host.
Upstream provides verified key order, a second bounded R9 iterator and authenticated E9 evidence.
"""
from types import SimpleNamespace as NS
import numpy as np
from . import independent5 as ref
from .plants import Plants,independent_stream
from .reference5 import independent,crossed,verify_parts
from .schedule import groups,diagnose,PLAN
from .scoring5 import _scoring
from .fixed19 import check,same
from .k6_method18 import Response,DOSE,SCALE
from .coverage5 import Coverage,DIRECTED
from .placebo19 import seed_ratios,check_pool
from s5_timing import S5,SEEDS,VIEWS,key as identity

SPEC=dict(model='NDPNet',site='S5',scope='E9',entropy=125705,grid=PLAN,controls=['S0','R_swap','H_cv_zero','H_cv','K1','K2','K7'],training='pending_control',
          support='historical within-seed, same physical menu and window',zero='unproven',
          extremes='screen only',grant=False)

class Check(S5):
    def capture(self,seed,view,mask,D,result,scenes,actions,targets):
        check(view not in self.fixed and tuple(self.fixed)==VIEWS[:VIEWS.index(view)])
        self.masks[view]=mask
        y=np.stack(targets)
        delta=np.zeros_like(y)
        check(np.array_equal(D['act6'],result.acted['N6|F0']) and not D['c6_out'][~D['act6']].any())
        for i,(row,a) in enumerate(zip(scenes,actions)):
            j=int(result.s_choice[i])
            rr=np.flatnonzero(a['kind']==2)
            check(-1<=j<len(rr) and bool(result.acted['S|F0'][i])==(j>=0))
            if j>=0:
                check(tuple(row['actions'][rr[j]])==self.keys_now.raw[row['id']].keys[rr[j]])
                delta[i]=a['Y'][rr[j]]-a['Y'][0]
        n=result.totals['N6|F0']
        diag=np.column_stack((n-result.baseline,result.totals['S|F0']-n))
        ident=(seed,view,self.group[0],tuple((identity(m),m['index'],m['lexical']) for m in scenes))
        obj=NS(identity=ident,y=y,err=D['Rout'].copy(),n6=D['c6_out'].copy(),swap=delta,
               reference=self.refs[seed][2][view],diag=diag,acted=int(result.acted['S|F0'].sum()))
        same(obj.err+y,obj.reference['arms'][0])
        same(obj.err+y-obj.n6,obj.reference['arms'][1])
        same(obj.err+y+delta,obj.reference['arms'][2])
        self.fixed[view]=obj

    def seed(self,seed,ordered,db,meta,target):
        check(db.seed==seed and db.name=='NDPNet' and len(self.checked)==2*SEEDS.index(seed))
        check(self.runtime.source_matches(self.pin,seed,target,'synthetic_only') is True)
        check(tuple(self.refs)==SEEDS and [identity(m) for m in ordered]==self.keys)
        check(meta['training_status']=='pending_control' and meta.get('calibration') is None)
        check(meta['training_profile']=='not applicable to K6' and target.synthetic is True)
        self.fixed,self.masks={},{}
        p,z=_scoring(self,seed,ordered,db,meta,target)
        p.update(scope='E9',binding=self.pin)
        check(not target.y and p['checked']==sum(m['actions'] for m in ordered))
        return p,z

def reduce(arrays):
    a=np.mean(arrays,axis=0)
    check(a.shape[1:]==(2,6))
    v=a.mean(axis=0)
    same(v[:,0],v[:,2]);same(v[:,1],v[:,5])
    return {name:Response(*map(float,x)) for name,x in zip(('W4','W2'),v)}

def one(main,boundary,runtime,cfg,ordered,dbs,plants,group,base,evidence,eps):
    pin=main.identity(cfg)
    check(cfg['plant']==dict(SPEC,group=list(group)) and runtime.group==group)
    check(cfg['scientific_approval']==main.identity(cfg['plant'])==cfg['positive_control'])
    v=Check(main,boundary,ref,runtime,cfg,pin,eps=eps)
    v.group=group
    bg=group[1]=='P0'
    if bg:base.clear()
    else:check(base['draw']==group[0])
    moves={}; targets={}; details={}; keys={}; parts={}; products=[]; x={}; choices={}; ratios={}; pending={}
    for seed in SEEDS:
        target,assignment,moves[seed]=plants[seed].make(group)
        targets[seed]=target
        check(runtime.bind_synthetic(pin,seed,target) is True)
        raw=runtime.independent_records(pin,seed)
        stream=independent_stream(raw,ordered,seed,group,target,assignment,plants[seed])
        ids,v.refs[seed],details[seed],keys[seed]=independent(seed,stream)
        if seed==SEEDS[0]:v.keys=ids
        check(ids==v.keys)
    for seed,(db,meta) in dbs.items():
        v.keys_now=keys.pop(seed)
        b=dict(meta,training_status=cfg['training_status'][str(seed)],training_profile=boundary.consume_training(
            runtime,pin,seed,db.checkpoint,'E9'))
        p,z=v.seed(seed,ordered,db,b,targets[seed])
        products.append(p)
        parts[seed]=z
        verify_parts(p,z,details.pop(seed))
        ratios[seed]=seed_ratios(main,p,z)
        expected={}
        for view,policy in v.fixed.items():
            if bg:base[seed,view]=policy
            x[seed,view]=crossed(base[seed,view],policy)
            choices[seed,view]=policy.acted
            same(x[seed,view][:,:,0],[[m[view]['W4'],m[view]['W2']] for m in p['scenes']])
            expected[view]=np.column_stack([policy.reference[f] for f in ('W4','W2')])
        pending[seed]=(group,p['gate']['pass'],expected)
        if group==DIRECTED:
            draws=np.random.default_rng(20261115).integers(0,len(ordered),size=(2,len(ordered)))
            evidence.seed24(p,z,v.keys_now,expected,draws,dict(masks=v.masks,draw=v.draw))
        for row in p['scenes']:
            del row['top1']
        del v.keys_now
    result=v.joint(products,parts)
    check(v.finished and result['extension']['projection']['status']!='failed')
    passed=tuple(result['passing'])
    check_pool(ratios,passed,result)
    from k6_projection_r2 import inspect_joint
    tables=inspect_joint(v,products,result)
    if group==DIRECTED:evidence.joint24(ratios,pending)
    if bg:base.update(draw=group[0],passing=passed)
    common=len(passed)>=2 and passed==base['passing']
    cells={}
    for subset in [(s,) for s in SEEDS]+([passed] if common else []):
        for view in VIEWS:
            agg=cells[subset,view]=reduce([x[s,view] for s in subset])
            if all(s in passed for s in subset):
                r=result if len(subset)>1 else result['per_seed'][str(subset[0])]
                for metric,a in agg.items():same(a.U,r['views'][view][metric]['point'])
    return dict(table_check=tables,cells=cells,choices=choices,passing=passed,moves=moves,
                retained={p['seed']:p['controls'] for p in products},
                eligible={s:s in passed and s in base['passing'] for s in SEEDS},
                matched_joint=common,views=len(v.checked))

def finish(results,plants,evidence):
    check(tuple(results)==tuple(groups()))
    cohorts={r['passing'] for r in results.values()}
    joint=len(cohorts)==1 and len(next(iter(cohorts)))>=2
    check(all(r['views']==6 for r in results.values()))
    proof=dict(oracle_agrees=True,cv_both=evidence.cv_both(),faults_covered=evidence.faults())
    out={}
    for subset in [(s,) for s in SEEDS]+(list(cohorts) if joint else []):
        amp=sum(plants[s].desc['mean'] for s in subset)/len(subset)
        eligible=all(r['eligible'][s] for r in results.values() for s in subset)
        for view in VIEWS:
            if not eligible or amp<=0:
                out[subset,view]=dict(unresolved=True,eligible=eligible,positive_amplitude=amp>0,release=False)
                continue
            amounts={'P1':[d*31/60 for d in DOSE],'P2':[a*amp for a in SCALE]}
            out[subset,view]=diagnose(results,subset,view,amounts,proof)
    checks={g:r['table_check'] for g,r in results.items()}
    check(all(c['primary']['group']==g and c['primary']['passing']==results[g]['passing']
              and c['primary']['scope']=='E9' for g,c in checks.items()))
    check(set(evidence.endpoints)=={'joint','seed only'})
    return dict(table_checks=checks,directed_endpoints=evidence.endpoints,
                fault_events=tuple(evidence.events),diagnostics=out,joint_support=joint,proof=proof,zero_proven=False,
                amplitudes={s:plant.desc for s,plant in plants.items()},
                eligibility={g:r['passing'] for g,r in results.items()},
                moves={g:r['moves'] for g,r in results.items() if g[-1]},
                faults_by_seed=evidence.by_seed,joint_faults=evidence.detected,
                extremes='screen only',release=False,scope='E9',training='pending_control')

class Series:
    """A caller may request the next group only. No authority, I/O, resume or T1 branch."""
    def __init__(self,main,boundary,ordered,dbs,*,eps):
        check(tuple(dbs)==SEEDS and 0<=eps<=1e-6)
        check(len({m['id'] for m in ordered})==len(ordered)>4)
        self.main,self.boundary,self.ordered,self.dbs,self.eps=main,boundary,ordered,dbs,eps
        self.plan=groups()
        self.results,self.base={},{}
        self.evidence=Coverage(main)
        self.plants={s:Plants(main,ordered,db) for s,(db,_) in dbs.items()}
        self.failed=False

    def next(self,runtime,cfg):
        check(not self.failed and len(self.results)<107)
        group=self.plan[len(self.results)]
        self.failed=True
        r=one(self.main,self.boundary,runtime,cfg,self.ordered,self.dbs,self.plants,
              group,self.base,self.evidence,self.eps)
        self.results[group]=r
        self.failed=False
        return group,r

    def summary(self):
        check(not self.failed and len(self.results)==107)
        return finish(self.results,self.plants,self.evidence)
