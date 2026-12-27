"""Post-commit integration for the private supplement only. No access service or CLI.
The parent checks the scientific scope, task identity, authorizations and digests.
Do not log any return, including the index map or the original private receipt.
"""
import numpy as np

def run(cap,h,*,post,six,ret,donor,core,transfer,join,sec,scale,open_new,
        package_sha,primary_sha,adapter,choice,commit,predictions,after_host):
    """Immutable package binding includes all seed ledgers, the ordered keys and arms.
    primary_sha is a trusted resolver of the original private receipt, never a self-signature.
    The custodian authenticates the primary and the sealed, one-time supplement purpose.
    """
    meta=h.main.packages[post.SEEDS[0]]['metadata']['rows']
    def store(mem):
        return ret.save(open_new,mem.packages,mem.records,package_sha=package_sha,
                        primary_sha=primary_sha(mem.primary))
    def a(mem):
        keep=tuple((r['target_xy'],r['predictions_by_seed']) for r in mem.rows)
        v=donor.from_buffers(h.main,keep,core)
        support=donor.support(v,h.main.v0)
        mem.a=v
        return {s:{k:int(x.sum()) for k,x in z.items()} for s,z in support.items()}
    def b(mem):
        mem.b=post.outcomes(mem)
        return dict(status='available')
    def ab(mem):
        mem.ab=sec.prepare(meta,np.ones(len(meta),bool),getattr(mem,'a',None),getattr(mem,'b',None),
                           coverage=h.main.coverage,v0=h.main.v0)
        return len(mem.ab.series)
    def c(mem):
        windows={s:p['windows'] for s,p in mem.packages.items()}
        raw={s:[] for s in post.SEEDS}
        for k,(s,i,key,m,why) in enumerate(mem.metrics):
            post.need(s==post.SEEDS[k%3] and i==k//3 and key==meta[i]['key'])
            raw[s].append(m if why is None else None)
        mem.c=join.prepare(transfer,sec,meta,windows,raw,scale,h.main.coverage)
        return len(mem.c.series)
    def allocate(mem):
        all_series=[series for bt in (getattr(mem,'ab',None),getattr(mem,'c',None)) if bt is not None
                    for series in bt.series]
        mem.bindings=sec.allocate(all_series)
        return [(k,b.bundle.sha256) for k,b in mem.bindings.items()]
    def finish(name):
        def after(mem):
            batch=getattr(mem,name,None)
            if batch is None:return {'status':'unavailable','reason':'preparation failed'}
            return batch.finish(getattr(mem,'bindings',{}))
        return after
    ops=(('six',lambda m:post.six_values(m,six)),('retention',store),('donor_support',a),
         ('arm_status',b),('secondary_terms',ab),('transfer_terms',c),('draws',allocate),
         ('secondary',finish('ab')),('transfer',finish('c')))
    return cap.complete(h,choice=choice,commit=commit,predictions=predictions,after_host=after_host,
                        adapter=adapter,operations=ops)
