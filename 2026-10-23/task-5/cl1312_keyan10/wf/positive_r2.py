"""Candidate adapter for signed artificial inputs only. No defaults or real streams.
Runs the approved null/signal/broken triple in the two directions independently.
No effect-size criterion is inferred from a successful code check.
"""
import numpy as np
from types import SimpleNamespace as NS

def need(x):
    if not x:raise ValueError('positive control hold')

def run(r2,core,three,inputs,approval,fixture):
    need(approval.authorized_synthetic_only() is True)
    need(approval.check_artificial_fixture(fixture) is True)
    n=len(fixture.ids)
    need(n>4 and len(set(fixture.ids))==n and fixture.seed in three.SEEDS)
    need(len(fixture.origin)==n and tuple(sorted(set(fixture.origin)))==tuple(fixture.origin))
    need(len(fixture.train)==2 and np.any(np.asarray(fixture.train[1])!=0))
    core.independent.compare_indices(fixture.draws,n)
    seed=fixture.seed
    seen=[]
    def records(task,y,mode):
        need((task,mode) not in seen)
        seen.append((task,mode))
        k=0
        for m,f,cv,o in fixture.new_artificial_rows():
            need(m.sid==fixture.ids[k] and m.superset_index==fixture.origin[k])
            yield m,f,y[k],cv,o
            k+=1
        need(k==n)
    def primary(task,y):
        mirror=inputs.Mirror(fixture.ids)
        try:
            pending=[]
            def split():
                for m,f,target,cv,o in records(task,y,'main'):
                    need(not pending)
                    pending.append((m.sid,o))
                    yield m,f,target,cv
                need(not pending)
            def restore():
                for m,f,target,cv in mirror.capture(split()):
                    sid,o=pending.pop()
                    need(sid==m.sid)
                    yield m,f,target,cv,o
            rows=restore()
            z,loss=three.one(core,'WF',seed,fixture.ids,fixture.origin,fixture.cuts,fixture.train,
                             fixture.draws,rows,mirror,fixture.tolerance)
            out=dict(gate=z.gate,loss=loss)
            if z.gate['pass']:
                x,ref,tol=three.dual.one(z,n,fixture.tolerance[0])
                out.update(matrix=x,fit=z.fit,donor=z.donor)
            return out
        finally:mirror.discard()
    def alternate(task,y):
        ind=core.independent
        X=[];base=[];speeds=[];R=[];cv_diff=[]
        for m,f,target,cv,o in records(task,y,'alternate'):
            ctx,v=inputs.independent_context(m)
            head,x,menu=ind.rebuild(m,f,ctx,v)
            X.append(x);base.append(head);speeds.append(v);R.append(menu)
            h=m.history
            cv_diff.append(ind.check_cv(np.asarray(h['s0_obj_trajs'][0,:,:2],np.float64),
                                        h['s0_obj_trajs_mask'][0],head,target))
        gate=ind.cv_gate(cv_diff,fixture.draws)
        Y=np.stack(base);out=dict(gate=gate,loss=ind.length(Y-y))
        if gate[1]:
            ref=ind.fit_view(fixture.ids,speeds,X,Y,y,R.__getitem__)
            cut,med=fixture.train
            a=np.array([med[sum(c<=v for c in cut)] if v>=.5 else np.zeros((30,2)) for v in speeds])
            w3=ind.length(Y-y)-ind.length(Y-y-a)
            c,w4,w2,w1=[ref[k] for k in ('C','W4','W2','W1')]
            out.update(matrix=np.column_stack((c,w3,w4,c+w4,w2,w1,c+w1,c-w3)),fit=ref)
        return out
    return r2.positive(core,NS(from_fresh_state=primary),NS(from_fresh_state=alternate),
                       approval,fixture.background,fixture.increment,fixture.permutation)
