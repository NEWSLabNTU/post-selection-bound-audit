"""Candidate restricted, in-memory, no I/O. One SeedSink per authorized seed worker.
No label stream, profile, raw object or fitted model crosses the seed boundary.
Within the pre-bound private aggregator, route REDUCED outputs only after all
original worker exits, receipt checks and permission to aggregate.
"""
from types import SimpleNamespace as NS
from math import fsum,isfinite
import numpy as np

SEEDS=(20261006,20261007,20261008)
N=5858
def need(x):
    if not x:raise ValueError('WF stop')
def cell(n,key,v):
    need(type(n) is int and n>=0)
    if n<=4:return {'n':n}
    need(isfinite(v))
    return {'n':n,key:float(v)}

class SeedSink:
    def __init__(self,three,seed,roster,epsilon):
        need(seed in SEEDS and tuple(three.SEEDS)==SEEDS and len(roster.ids)==N)
        self.three,self.seed,self.ids,self.eps=three,seed,roster.ids,epsilon
        self.stage='new'
    def primary(self,records):
        # Supply this iterator as entry.seed_worker's primary. Parent binds its
        # original records and this single wrapper before label access.
        need(self.stage=='new')
        self.stage='reading'
        total=0;residual=[]
        for i,(m,f,y,cv) in enumerate(records):
            need(m.sid==self.ids[i])
            h=m.history
            need(h['s0_obj_trajs_mask'][0,20])
            v=np.hypot(*np.asarray(h['s0_obj_trajs'][0,20,35:37],np.float64))
            need(np.isfinite(v))
            if v>=5:
                top=int(f['top1'][0])
                need(0<=top<6 and top==np.argmax(f['probability'][0]))
                e=float(f['trajectory'][0,top,29,0])-float(y[29,0])
                need(isfinite(e))
                residual.append(e)
            total+=1
            yield m,f,y,cv
        need(total==N)
        n=len(residual)
        self.e=cell(n,'E_m',fsum(residual)/n if n>4 else None)
        self.stage='observed'
    def finish_in_seed_only(self,seed,result,loss,direction):
        need(self.stage=='observed' and seed==self.seed)
        self.stage='lock'
        need(loss.shape==(N,) and np.isfinite(loss).all())
        passed=result.gate['pass']
        if passed:
            t=cell(direction['n'],'T_m',direction.get('T_m'))
            need(t==direction)
            pair=(self.e,t)
        else:
            need(direction is None)
            pair=None
        part=self.three.compact(result,N,self.eps)
        # Break array base references to seed-local workspaces. No residuals
        # or failed-seed ADE vector are returned to the aggregate.
        if passed:
            for key in ('W1','W2','W3','W4'):
                setattr(part,key,getattr(part,key).copy())
            part.placebo=({k:v.copy() for k,v in part.placebo[0].items()},)
        stats=result.stats if passed else result.archive
        # Keep the original gate summaries and just the necessary scalar
        # for the zero-passer 07 archive. No failed-seed error vector.
        mu=fsum(loss)/N if passed or seed==20261007 else None
        self.reduced=(seed,part,loss.copy() if passed else None,pair,stats,mu)
        self.stage='reduced'
        return True

def direction_of(pairs):
    per={}
    for s,(e,t) in pairs.items():
        need(e==cell(e['n'],'E_m',e.get('E_m')) and t==cell(t['n'],'T_m',t.get('T_m')))
        per[s]=(e,t,t['T_m']/e['E_m'] if 'T_m' in t and e.get('E_m',0)>0 else None)
    if len(per)<2 or any(min(e['n'],t['n'])<=4 for e,t,_ in per.values()):
        return per,None
    E=fsum(e['E_m'] for e,t,_ in per.values())/len(per)
    T=fsum(t['T_m'] for e,t,_ in per.values())/len(per)
    branch=('E_nonpositive' if E<=0 else 'T_nonpositive' if T<=0 else
            'same_at_least_half' if T/E>=.5 else 'same_below_half')
    return per,(E,T,T/E if E>0 else None,branch)

def combine(r2,three,core,roster,draws,accepted,recipient):
    # accepted.take_once binds all three closures to the same original roster,
    # seed-specific authorizations, prelabel checks and draw matrix.
    core.independent.compare_indices(draws,N)
    seq=tuple(accepted.take_once(roster,draws))
    need(tuple(i[0] for i in seq)==SEEDS)
    products={};errors={};pairs={}
    gates={};means={}
    for s,z,loss,pair,stats,mu in seq:
        gates[s]=stats
        if z.gate['pass'] or s==20261007:
            need(isfinite(mu) and mu>=0)
            means[s]=mu
        else:need(mu is None)
        products[s]=z
        errors[s]=loss
        if z.gate['pass']:
            need(pair is not None and loss.shape==(N,))
            need(fsum(loss)/N==mu)
            pairs[s]=pair
        else:need(loss is None and pair is None)
    ids=roster.ids
    ok=tuple(pairs)
    d=fsum(means[s] for s in ok)/len(ok)*.01 if len(ok)>=2 else None
    ref=20261007 if 20261007 in ok or not ok else min(ok)
    threshold=(ok,d,ref,means[ref]*.01)
    report=core.joint.summarize(products,{s:ids for s in SEEDS},errors,draws)
    need(ok==report['passers'] and d==report['Delta'])
    need(report['m']==(threshold[3] if ok else None))
    report['decomposition']=three.dual.summarize(products,report,draws,core.joint.band)
    report['direction']=direction_of(pairs)
    # Enter the same r2 paper projection using precomputed reductions. Never
    # call three.collect/three.one here or send a stream to this process.
    called=[]
    def reduced_only(c,m,keys,src,views,M,*,eligibility,certificate):
        need(not called and c is core and m=='WF' and views is None and M is draws)
        need(keys==ids and src==roster.source and eligibility==roster.eligibility and certificate is None)
        called.append(True)
        return NS(internal=report,gates=gates,threshold=threshold,frozen_C={})
    bridge=NS(SEEDS=three.SEEDS,dual=three.dual,collect=reduced_only)
    result=r2.wf_mtr(bridge,core,'WF',ids,roster.source,None,draws,recipient,roster=roster)
    need(called==[True])
    return result
