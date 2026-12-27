"""PC draft. Original authority supplies verified site data and durable staging.
No CLI, grant constructors, host access, synthetic invocation or fallback.
"""
from types import SimpleNamespace as NS
from hashlib import sha256
from math import fsum, isfinite
from itertools import combinations
import numpy as np
from . import item7
from . import contrast
from .receipt import Units
from .item7 import need,close,SEEDS

def matrix_proof(m,a,roster,draws):
    n=len(roster.ids)
    need(n==5858 and draws.dtype==np.dtype('<i8') and draws.flags.c_contiguous)
    m.core.independent.compare_indices(draws,n)
    fresh=np.random.Generator(np.random.PCG64(20261115)).integers(0,n,(2000,n))
    need(np.array_equal(fresh,draws[:2000]))
    def digest(v):return sha256(memoryview(v).cast('B')).hexdigest()
    need(a.match_draw_receipt(roster,np.__version__,digest(draws),digest(draws[:2000]),digest(fresh)) is True)

class Worker:
    def __init__(self,issuer,s):
        self.issuer,self.seed=issuer,s
        self.state='initial'
        self.profile=False
        self.admin=False
    def verify_all_prelabel_and_seed(self,s,roster,unopened,orders,draws,tol):
        need(self.state=='initial' and self.seed==s)
        need(self.issuer.verify_all_prelabel_and_seed(s,roster,unopened,orders,draws,tol) is True)
        self.sources=(roster,unopened,orders,draws)
        self.state='checked'
        return True
    def bind_original_and_profile(self,s,original,view):
        need(self.state=='checked' and s==self.seed and original is self.sources[1])
        self.view=view
        self.state='view'
        return True
    def bind_seed_views(self,sink,wrapped,primary,mirror):
        need(self.state=='view' and wrapped is self.view and sink.seed==self.seed)
        self.sink,self.primary,self.mirror=sink,primary,mirror
        self.state='bound'
        return self.issuer.bind_chain(self.seed,self.sources,self.view,primary,mirror)
    def authenticate_originals(self,scope,keys):
        need(self.state=='bound')
        return self.issuer.authenticate_originals(scope,keys)
    def authenticated_pair(self,exit_pin,owner):
        return self.issuer.authenticated_pair(exit_pin,owner)
    def authenticated_progress(self,scope,ev):
        return self.issuer.authenticated_progress(scope,ev)
    def reserve_or_join_exact_unit(self,scope,ev):
        need(self.state=='bound')
        self.state='reserved'
        return self.issuer.reserve_or_join_exact_unit(scope,ev)
    def confirm_in_memory_sources(self,ev,seed,model,orders,primary,draws,independent,claim):
        need(self.state=='reserved' and seed==self.seed and orders is self.sources[2]
             and draws is self.sources[3] and primary is self.primary and independent is self.mirror)
        self.state='reading'
        return self.issuer.confirm_in_memory_sources(ev,seed,model,orders,primary,draws,independent,claim)
    def in_seed_profile_only(self,seed,profile):
        need(seed==self.seed and self.state=='reading' and not self.profile)
        self.profile=True
        return self.issuer.in_seed_profile_only(seed,profile)
    def finish_in_seed_only(self,seed,result,loss,direction):
        need(self.state=='reading' and result.gate['pass'] is self.profile and seed==self.seed)
        self.state='reduced'
        self.arms=contrast.keep(result)
        self.b7=result.item4 if self.profile else None
        return self.sink.finish_in_seed_only(seed,result,loss,direction)
    def retain_admin(self,b):
        need(self.state=='reduced' and not self.admin)
        self.admin=True
        return self.issuer.retain_admin(b)
    def close_private_reduction(self,s,reduced,profile,frames,description):
        need(self.state=='reduced' and self.admin and s==self.seed and reduced is self.sink.reduced)
        need(self.profile==(frames is not None))
        original=self.sources[1]
        need(original.state=='exhausted' and original.eligibility['passed'] is True)
        need(self.issuer.check_seed_eligibility_receipt(s,original,self.sources[0]) is True)
        self.state='closed'
        # Keep the evaluation #12b profile inside its original seed boundary.
        receipt=self.issuer.local_profile_receipt(s,profile)
        need((receipt is not None)==self.profile)
        need(set(description)=={'n','annotated_count','unit','minADE6','Top-1 FDE','minFDE6'})
        need(description['n']==len(self.sources[0].ids) and description['unit']=='mm')
        # Issuer must bind this separate restricted table to seed/run and its private receipt.
        return self.issuer.stage_private_once(s,reduced,receipt,frames,self.arms,self.b7,description)

def run_seed(m,issuer,s,roster,unopened,orders,model_identity,draws,cuts,tolerance):
    matrix_proof(m,issuer,roster,draws)
    a=Worker(issuer,s)
    m.ingress.first_seed(m,a,s,roster,unopened,orders,model_identity,draws,cuts,tolerance)
    need(a.state=='closed')

def reference(m,row):
    # Second, scalar-only T1_B1 and B7 build using native indexed classes.
    sid,slots,out,keys,J=row
    need(list(keys)==m.core.native.menu(slots,out))
    L=len(out)
    occupied=sum(x is not None for x in slots)-1
    gains=J[0]-J
    sw=gains[1+occupied:]
    H=max(0.,max(sw,default=0.))
    hd=max(0.,max(gains[1:1+occupied],default=0.)) if L else 0.
    r2=None
    if L>=2:
        x=sw.reshape(31,L)
        mu=x.mean()
        ss=float(((x-mu)**2).sum())
        residual=x-(x.mean(1)[:,None]+x.mean(0)[None,:]-mu)
        r2=1.-float(np.square(residual).sum())/ss if ss>0 else None
    return sid,float(J[0]),float(H),float(hd),r2

def reconcile_seed(m,roster,part,projection,b7):
    s,z,loss,pair,stats,mu=part
    frames,side=projection
    need(len(frames)==len(roster.ids)==len(loss)==len(side)==len(b7))
    offsets=[0]
    for frame,extra,orig in zip(frames,side,b7):
        sid,slots,out,keys,J=frame
        name,n,pw,mn,mode,s0,p0,m0=extra
        occ=sum(x is not None for x in slots)-1
        need(sid==name==orig[0] and len(out)==orig[1])
        need(len(J)==n==len(keys)==1+occ+31*len(out))
        need(pw.shape==mn.shape==mode.shape==(n,) and mode.dtype.kind in 'iu')
        need(np.isfinite(pw).all() and np.isfinite(mn).all() and ((mode>=0)&(mode<6)).all())
        for x,y in ((s0,J[0]),(s0,orig[2]),(p0,pw[0]),(m0,mn[0])):close(x,y)
        offsets.append(offsets[-1]+n)
    need(offsets[0]==0 and offsets[-1]==3150786)
    
    refs=tuple(reference(m,x) for x in frames)
    need(tuple(x[0] for x in refs)==roster.ids)
    for a,b in zip(refs,loss):close(a[1],b)
    for calc,raw in zip(refs,b7):
        for x,y in zip(calc[1:4],raw[2:5]):close(x,y)
        need((raw[5] is None)==(calc[4] is None))
        if raw[5] is not None:close(raw[5],calc[4])
    # The reference for CL176 comes from the actual item-4 producer, never the recomputed fit.
    refs=tuple((sid,e,h,hd,fit) for sid,L,e,h,hd,fit in b7)
    fit=[x[-1] for x in refs if x[-1] is not None]
    if fit:
        need(len(fit)==stats['R2']['n'])
        close(stats['R2']['mean'],fsum(fit)/len(fit))
    else:need(stats.get('R2',{}).get('n',0)==0)
    return NS(seed=s,ids=roster.ids,passed=True,rows=frames,refs=refs,stats=stats)

def release_stats(stats):
    # Only the CL197 scalar fields. Drop nested payloads, keys and unrecognized data.
    out={}
    for name,row in stats.items():
        if name=='resampling':
            need(row['replicates']==2000 and row['scenarios']==5858)
            continue
        n=row['n']
        need(type(n) is int and 0<=n<=5858)
        item=out[name]=dict(n=n)
        for tag in ('mean','value','median','q25','q75','ci95','median_ci95','top_scenarios'):
            if tag not in row:continue
            if n<=4 and tag not in ('mean','value'):continue
            v=row[tag]
            if v is None: item[tag]=None
            elif tag.endswith('ci95'):
                need(len(v)==2 and all(map(isfinite,v)) and v[0]<=v[1])
                item[tag]=tuple(map(float,v))
            else:
                need(isfinite(v))
                item[tag]=float(v)
    return out

def combine(m,issuer,roster,idx,eps):
    matrix_proof(m,issuer,roster,idx)
    need(issuer.check_three_exits_before_pool(SEEDS,roster,idx) is True)
    accepted=tuple(issuer.take_private_once(roster,idx))
    need(tuple(a[0][0] for a in accepted)==SEEDS)
    need(issuer.check_all_seed_eligibility_receipts(SEEDS,roster) is True)
    parts=[];workers={};frozen={};gates={};arms={}
    for part,profile,frames,vectors,b7 in accepted:
        s,z,loss,pair,stats,mu=part
        need(stats['resampling']['indices_sha256']==sha256(memoryview(idx[:2000]).cast('B')).hexdigest())
        need(z.gate==m.core.items18_k31.usability_gate(stats))
        gates[s]=z.gate
        if z.gate['pass']:
            need(vectors is not None and profile is not None)
            arms[s]=vectors
            need(issuer.check_profile_receipt(s,profile) is True)
            workers[s]=reconcile_seed(m,roster,part,frames,b7)
            frozen[s]=release_stats(stats)
        else:need(frames is None and loss is None and vectors is None and profile is None and b7 is None)
        parts.append(part)
    ok=tuple(workers)
    ref=20261007 if not ok or 20261007 in ok else min(ok)
    means={s:mu for s,_,_,_,_,mu in parts}
    delta=fsum(means[s] for s in ok)/len(ok)*.01 if len(ok)>=2 else None
    mm=means[ref]*.01
    threshold=(ok,delta,ref,mm)
    need(issuer.record_thresholds_once(roster,threshold,gates,means[ref]) is True)
    rows=[]
    def capture(model,members,paper):
        need(not rows and model=='WF' and members==ok)
        rows.append(paper)
        return True
    def take(r,d):
        need(r is roster and d is idx and len(parts)==3)
        ordered=tuple(parts)
        parts.clear()
        return ordered
    z=m.paper.combine(m.r2,m.three,m.core,roster,idx,NS(take_once=take),capture)
    need(z.threshold==threshold and len(rows)==1 and not parts)
    # Seal the unaffected part before attempting a dependent pair. Never publish on error.
    need(issuer.retain_core_once(rows[0],gates,frozen) is True)
    comparisons=contrast.comparison(arms,idx)
    need(m.fit is m.core.statistics_core.ADD)
    pairs=item7.all_pairs(m,workers,idx,mm,eps,Units(issuer,roster.ids))
    need(set(pairs)==set(combinations(SEEDS,2)))
    conditional={(i,j):contrast.conditional(workers[i],workers[j],p[0]['T1']['replaceable'])
                 for (i,j),p in pairs.items() if p is not None}
    archive=contrast.history(frozen,pairs)
    ratios={}
    for key,group in z.internal['ratio'].items():
        per=group['per']
        ratios[key]=dict(per={s:(v if v['used']>4 else {'used':v['used']}) for s,v in per.items()},
                         mean=group['mean_of_ratios'] if all(v['used']>4 for v in per.values()) else None)
    # Profiles stay in the authorized seed-specific path. No arbitrary result object exits.
    need(issuer.accept_aggregates_once(rows[0],gates,frozen,pairs,ratios,z.internal['direction'],
                                       comparisons,conditional,archive) is True)
