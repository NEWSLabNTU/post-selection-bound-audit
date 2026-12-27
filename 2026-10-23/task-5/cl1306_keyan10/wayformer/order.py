"""WF-O draft. No changes to P7 or its manifests. Input lookup only through approved parent."""
from .binding import SEEDS,PINS,need,bound
import numpy as np
from hashlib import sha256

def assemble(H,w,j):
    n=H.validate_ids(w.slot_ids,w.candidate_ids)
    need(1<=j<=n)
    ix=list(range(32))
    ix.insert(n,ix.pop(j))
    ids=tuple(w.slot_ids[i] for i in ix)
    x={k:np.ascontiguousarray(w.s0[k][ix]) for k in H.AGENT_FIELDS}
    return x,ids,H.input_sha(w,x,ids)
def delta(t,p,a,u,q,b):
    # Compare floats as f64, report the discrete event separately.
    d=np.abs(t[...,:2].astype('f8')-u[...,:2].astype('f8'))
    return dict(max30_mm=float(d[:,:30].max()*1000),max60_mm=float(d.max()*1000),
        max_probability=float(np.abs(p.astype('f8')-q.astype('f8')).max()),
        top_changed=bool(a!=b),top_ade_between_mm=float(1000*np.linalg.norm(
        t[a,:30,:2].astype('f8')-u[b,:30,:2].astype('f8'),axis=1).mean()))
def census(H,ledger,source,reverse=False):
    # Before the first forward. Never infer support from the output itself.
    need(len(source)==len(ledger.windows)==5858)
    seen=set()
    nonempty=empty=actions=F=0
    for fr,c in zip(ledger.windows,source.rows):
        key=fr['window_id']
        need(key not in seen and all(fr[k]==c[k] for k in
             ('window_id','key','slot_ids','candidate_ids','vehicle_day')))
        seen.add(key)
        slots=c['slot_ids']
        n=H.validate_ids(slots,c['candidate_ids'])
        # Count the independent F deletion identities in addition to source occupancy.
        d=[a['slot'] for a in fr['actions'] if a['kind']=='D']
        need(d==list(range(1,n+1)) and n==sum(x is not None for x in slots[1:]))
        need(fr['actions'][0]['kind']=='S0' and fr['batches'][0][0]==0)
        actions+=len(d) if reverse else n
        F+=len(fr['actions'])
        empty+=int(n==0)
        nonempty+=int(n>0)
    need(nonempty+empty==len(seen)==5858 and actions==148468 and F==3150786)
    return dict(windows=len(seen),nonempty=nonempty,empty=empty,actions=actions,references=nonempty)
def tally(expected,windows,blank,checks,count):
    got=dict(windows=windows,nonempty=windows-blank,empty=blank,actions=count,references=checks)
    need(expected==got)
    return got
def order(site,seed):
    H,A,ledger,source=site.open_pinned_P7(seed,PINS[seed]['F_seal'])
    plan=census(H,ledger,source)
    model=bound(site,'ORDER',seed)
    need(site.prove_same_model_and_origin(model.identity,ledger.header) is True)
    need(len(ledger.windows)==len(source)==5858 and ledger.header['batch_size']==128)
    count=0;checks=0;blank=0;seen=set()
    with site.fresh_order_output(seed) as out:
        for i,fr in enumerate(ledger.windows):
            w=source[i];H.validate_window(w);key=w.identity
            need(key==fr['window_id'] and key not in seen and w.key==fr['key'])
            seen.add(key)
            need(tuple(fr['slot_ids'])==w.slot_ids and tuple(fr['candidate_ids'])==w.candidate_ids)
            need(fr['actions'][0]['kind']=='S0' and fr['batches'][0][0]==0)
            n=w.occupancy
            s0=H.input_sha(w,w.s0,w.slot_ids)
            need(s0==fr['input_sha256'][0])
            if n==0:
                need(out.empty(i,key,count) is True);blank+=1;continue
            group=[assemble(H,w,j) for j in range(1,n+1)]
            features={k:np.stack([x[k] for x,_,_ in group]) for k in H.AGENT_FIELDS}
            for k,x in w.maps.items():features[k]=np.broadcast_to(x,(n,)+x.shape).copy()
            last,ids,eq=group[-1]
            need(s0==eq and ids==w.slot_ids and all(
                last[k].tobytes()==w.s0[k].tobytes() for k in H.AGENT_FIELDS))
            need(site.live_batch_evidence(seed,i,n,model.identity) is True)
            t,p,a=model.forward(features);A.validate_prediction(t,p,a,n)
            ft,fp,fa=ledger.read_predictions(fr)
            ref=delta(t[-1],p[-1],a[-1],ft[0],fp[0],fa[0])
            ref.update(F_batch=tuple(fr['batches'][0]),F_row=0,O_batch=(0,n),O_row=n-1,
                       F_origin=site.original_F_process_reference(seed,i),O_origin=site.process_id())
            keys=[dict(ordinal=count+j-1,slot=j,outgoing=w.slot_ids[j],restored=w.slot_ids[j],
                       slot_ids=g[1],input_sha256=g[2]) for j,g in enumerate(group,1)]
            need(out.append_and_sync(key,keys,t,p,a,ref) is True)
            count+=n;checks+=1
        got=tally(plan,len(seen),blank,checks,count)
        need(site.final_process_receipt(seed) is True)
        return out.finish_separate_manifest(got)
def reread(site,seed):
    H,A,ledger,source=site.independent_open(seed,PINS[seed]['F_seal'])
    plan=census(H,ledger,source,True)
    count=last=blank=windows=0
    need(len(ledger.windows)==len(source)==5858)
    with site.authenticated_order_archive(seed) as store:
        for i,fr in enumerate(ledger.windows):
            w=source[i];H.validate_window(w)
            need(w.identity==fr['window_id'])
            row=store.read_exact(i,w.identity)
            slots=list(w.slot_ids);n=sum(x is not None for x in slots[1:])
            need(len(row.keys)==n)
            windows+=1
            need(w.key==fr['key'] and tuple(slots)==w.slot_ids==tuple(fr['slot_ids']))
            need(H.input_sha(w,w.s0,w.slot_ids)==fr['input_sha256'][0])
            if n==0:
                need(row.reference is None)
                blank+=1
                continue
            A.validate_prediction(row.trajectory,row.probability,row.top,n)
            for j,z in enumerate(row.keys,1):
                ids=slots[:j]+slots[j+1:n+1]+[slots[j]]+slots[n+1:]
                fields={f:np.concatenate((x[:j],x[j+1:n+1],x[j:j+1],x[n+1:]),axis=0)
                        for f,x in w.s0.items() if f in H.AGENT_FIELDS}
                need(list(z['slot_ids'])==ids and z['slot']==j and z['ordinal']==count)
                need(z['outgoing']==z['restored']==slots[j] and z['input_sha256']==H.input_sha(w,fields,tuple(ids)))
                count+=1
            need(row.keys[-1]['input_sha256']==fr['input_sha256'][0])
            t,p,b=ledger.read_predictions(fr)
            expected=delta(row.trajectory[-1],row.probability[-1],row.top[-1],t[0],p[0],b[0])
            need(all(expected[k]==row.reference[k] for k in expected))
            need(site.check_both_placements(row.reference,fr['batches'][0],n,i) is True)
            last+=1
        need(store.exact_eof() and store.tally==tally(plan,windows,blank,last,count))
        return store.independent_receipt()
