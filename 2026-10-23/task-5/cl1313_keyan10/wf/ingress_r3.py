"""Proposed WF v0.6 entry points. No launcher, real grants, openers or default approval."""
import numpy as np
from types import SimpleNamespace as NS
SEEDS=(20261006,20261007,20261008)
SYNTH=(1e-7,1e-10)

def need(ok):
    if not ok:raise ValueError('WF hold')

def positive_control(m,authorization):
    # Only a prebound synthetic runner may grant this. No empirical input interface.
    need(authorization.claim_once('WF-PC-CL1313-a01',SYNTH) is True)
    f=m.artificial.build(SYNTH)
    q=np.arange(1000)
    order=q//20*20+(q+5)%20
    need(len(f.ids)==1000 and np.array_equal(f.permutation,order))
    def verify(a,b):
        def same(u,v):
            need(np.shape(u)==np.shape(v) and np.isfinite(u).all() and np.isfinite(v).all())
            need(np.allclose(u,v,rtol=0,atol=SYNTH[0]))
        g=a['gate']
        n,ok,details=b['gate']
        need(g['n']==n and g['pass']==ok and n==1000 and details is not None)
        same([g['point'],g['low'],g['high']],details)
        same(a['loss'],b['loss'])
        if ok:
            m.core.independent.compare_fold(a['fit'],b['fit'],SYNTH[0])
            same(a['matrix'],b['matrix'])
        else:need('matrix' not in a and 'matrix' not in b)
        return True
    def check(z,d):
        return (np.array_equal(z,f.background) and np.array_equal(d[:,:,0],np.broadcast_to(
            np.where(q%20<10,-.08,.08)[:,None],(1000,30))) and not d[:,:,1].any())
    def deliver(out,count):
        need(len(out)==3 and count==500)
        rows=[]
        for k,obj in zip(('null','signal','broken'),out):
            z=obj.get('matrix')
            if z is not None:need(z.shape==(1000,8))
            rows.append((k,obj['gate'],None if z is None else tuple(z.mean(axis=0).tolist())))
        return authorization.close_synthetic_once(tuple(rows),count)
    guard=NS(authorized_synthetic_only=authorization.authorized_synthetic_only,
             check_artificial_fixture=lambda x:x is f,
             exact_grouped_permutation=lambda x:np.array_equal(x,order),
             prebound_signal=check,verify_discrete_folds_and_numerics=verify,private_table_only=deliver)
    return m.positive.run(m.r2,m.core,m.three,m.inputs,guard,f)

def prelabel(m,a,source,stores):
    # Unlabelled phase. No target handles. All three before ANY seed's first read.
    need(a.admit_nonlabel_only(source,stores) is True and set(stores)==set(SEEDS))
    roster=m.r2.wf_roster(m.core,**source.census())
    result=m.three.before_targets(m.core,'WF',roster.ids,source.f_streams(roster))
    for s in SEEDS:
        orders=m.r2.wf_orders(roster,stores[s],source.verified_f(s),source.validate_prediction)
        need(a.seal_order_binding(s,roster,result[s],orders) is True)
    return a.close_nonlabel_once(roster,result)

def first_seed(m,a,s,roster,unopened,orders,model_identity,draws,cuts,tolerance):
    need(s in SEEDS and a.verify_all_prelabel_and_seed(s,roster,unopened,orders,draws,tolerance) is True)
    m.core.independent.compare_indices(draws,len(roster.ids))
    sink=m.paper.SeedSink(m.three,s,roster,tolerance[0])
    profile=m.eval12.Profile(m.core.cl240_core,m.c247,roster.ids)
    actions=m.paired.Scalars(m.core.native,roster.ids,tolerance[0])
    view=profile.wrap(actions.view(unopened))
    need(a.bind_original_and_profile(s,unopened,view) is True)
    m.inputs.enter_seed(m.entry,a,sink,view,r2=m.r2,three=m.three,core=m.core,
                        consumer=m.consumer,roster=roster,model_identity=model_identity,
                        orders=orders,cuts=cuts,draws=draws,tolerance=tolerance)
    passed=sink.reduced[1].gate['pass']
    report=profile.reduce(draws,passed)
    if passed:
        n=report[2,None,'top1']['n']
        e=sink.reduced[3][0]
        need(e['n']==n and (n<=4 or report[2,None,'top1']['mean_m'][2]==e['E_m']))
    need(a.close_private_reduction(s,sink.reduced,report,actions.finish(passed)) is True)

def combine(m,a,roster,draws):
    need(a.check_three_exits_before_pool(SEEDS,roster,draws) is True)
    return m.paper.combine(m.r2,m.three,m.core,roster,draws,a,a.accept_paper_once)

def later_seed(m,a,stage,seed,roster,draws,epsilon):
    # Each independent private worker receives only its own permitted stream.
    need(seed in SEEDS and stage in (2,3))
    tasks=m.aux.SECOND if stage==2 else m.aux.THIRD
    m.core.independent.compare_indices(draws,len(roster.ids))
    need(a.verify_all_nonlabel(stage,seed,tasks,roster,draws,epsilon) is True)
    absent=a.confirm_documented_unavailable_targets(stage,seed,roster)
    need(type(absent)==dict and set(absent)<=set(tasks) and all(k[0]=='N2' for k in absent))
    need(all(isinstance(r,str) and r.strip() for r in absent.values()))
    reduction={k:[] for k in tasks if k not in absent}
    count=0
    for i,row in enumerate(a.claim_and_stream_once(stage,seed)):
        need(row.sid==roster.ids[i] and set(row.tasks)==set(reduction))
        need(a.check_identity_and_random_order(row,i,seed,stage) is True)
        base=m.secondary.action_frame(m.core.native,row.sid,row.slots,row.outs,row.physical,row.loss)
        for k in reduction:
            method,amp=k
            b=row.tasks[k]
            if method=='N2':
                alt=m.secondary.action_frame(m.core.native,row.sid,row.slots,row.outs,b.physical,b.loss)
                value=m.secondary.at_target(seed,base,alt,row.other_winners,row.absent)
            else:
                value=(len(row.outs),base[-1],m.secondary.search(method,len(row.outs),base[2][0],b.loss,row.u32))
            reduction[k].append(value)
        count+=1
    need(count==len(roster.ids))
    # Earlier prefix is read only from an authorized same-support binding.
    result={k:dict(unavailable=v) for k,v in absent.items()}
    for key,rows in reduction.items():
        if key[0]=='N2':
            result[key]=m.secondary.scheme_c(rows,draws,epsilon,a.ordinary_prefix(seed,roster),mm=key[1])
        else:result[key]=m.secondary.search_summary(rows,draws,epsilon)
    return a.close_later_once(stage,seed,result)
