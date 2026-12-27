"""Local candidate. Connect post-commit, private, in-memory reductions.
No station, credentials, ledger opening, real grant or approval path.
All returns and file handles belong to the existing protected process.
"""
from types import SimpleNamespace
import hashlib, json
import numpy as np

SEEDS=(20261006,20261007,20261008)

def need(x):
    if not x:raise ValueError('identity or coverage')

def keys(packages):
    need(tuple(packages)==SEEDS)
    base=packages[SEEDS[0]]['metadata']['rows']
    order=tuple((r['key'],w['window_id']) for r,w in zip(base,packages[SEEDS[0]]['windows']))
    need(len(order)==len(base)>0 and len(set(x for x,y in order))==len(set(y for x,y in order))==len(base))
    for s,p in packages.items():
        need(p['system']==s and p['metadata']['rows']==base and len(p['windows'])==len(order))
        need(tuple(w['window_id'] for w in p['windows'])==tuple(y for _,y in order)==p['private']['window_id'])
    return hashlib.sha256(json.dumps(order,separators=(',',':'),ensure_ascii=True).encode('ascii')).hexdigest()

def make_sources(three,means,original,extra,n,key_sha):
    need(three.COLUMNS==('H','H_nat','H_C') and means.MENUS==('swap','native','calibrated'))
    translations={'ok':None,'empty_pool':'no_pool','nonfinite_v0':'nonfinite_v0',
                  'mask':'invalid','missing':'missing','nonfinite':'nonfinite','calculation_failure':'failure'}
    need(tuple(extra)==SEEDS)
    out={}
    for s in SEEDS:
        z=extra[s]
        p,v,r=(z[k] for k in ('prime','valid','reason'))
        need(p.shape==v.shape==r.shape==(n,3) and p.dtype==np.float64 and v.dtype==bool and r.dtype==np.uint8)
        need(np.array_equal(np.isfinite(p),v) and np.array_equal(r==0,v))
        for j,name in enumerate(means.MENUS):
            if j<2:
                need(p[:,j].tobytes()==original[s][three.COLUMNS[j]][1].tobytes())
            reasons=tuple(translations[three.REASONS[k]] for k in r[:,j])
            out[s,name]=(s,name,key_sha,p[:,j],reasons)
    return out

def complete(cap,h,*,prior,post,cal2,three,daily3,cosine,bands,means,day_bytes,day_sha,
             key_sha,open_means,**kw):
    """prior is the approved-basis v2 assembly. Its finish and bootstrap order is unchanged.
    Caller independently verifies the signed roster, original main and all private scopes.
    The calibrated and cosine taps use one copy of each original draw and winner.
    """
    current={}
    old_commit=kw['commit']
    def commit(result):
        receipt=old_commit(result)
        if receipt is not None and receipt is not False:current['main']=result
        return receipt
    kw['commit']=commit
    def same_draws(main,keep,core):
        # The producer passes the actual random index vector directly to its
        # optional observer. No replay of generators or recovery from means.
        original,extra=three.run(main,keep,core)
        current['extra']=extra
        return original
    kw['donor']=SimpleNamespace(from_buffers=same_draws,support=three.support)
    meta=h.main.packages[SEEDS[0]]['metadata']['rows']
    def second(mem):
        obj=cal2.Cal2(mem.packages,day_bytes,day_sha)
        for row in mem.records:obj.take(*row)
        batch=obj.stage(current['main'],bands)
        current['second']=batch
        return len(batch.series)
    def third(mem):
        extra=current['extra']
        if 'second' in current:
            for s in SEEDS:
                x,y=current['second'].H_C[s],extra[s]['H_C']
                both=np.isfinite(x)&np.isfinite(y)
                need((np.abs(x[both]-y[both])<=1e-9).all())
        series,finish=daily3.prepare(meta,extra,bands)
        current['third']=SimpleNamespace(series=series,finish=finish)
        return len(series)
    def fourth(mem):
        v=mem.c.v2_rows
        need(v[0] is meta and len(meta)==len(mem.rows) and np.all(v[1]))
        windows=v[2]
        native={s:[] for s in SEEDS}
        for i,r in enumerate(mem.rows):
            need(r['key']==meta[i]['key'])
            for s in SEEDS:
                pred=r['predictions_by_seed'][s]
                native[s].append(None if pred is None else cosine.capture(meta[i],windows[s][i],pred,r['target_xy']))
        batch=cosine.prepare(meta,v[1],windows,native,v,bands)
        current['fourth']=batch
        return len(batch.series)
    def store(mem):
        need(key_sha==keys(mem.packages))
        data=make_sources(three,means,mem.a,current['extra'],len(meta),key_sha)
        records=means.save(open_means,data,n=len(meta),key_sha=key_sha,
                       package_sha=kw['package_sha'],primary_sha=kw['primary_sha'](mem.primary))
        return {str(s):{k:records[s,k] for k in means.MENUS} for s in SEEDS}
    def combine(mem):
        old=mem.bindings
        series=[x for k in ('second','third','fourth') if k in current for x in current[k].series]
        all_bindings=bands.bind(old,series)
        need(all(all_bindings[k] is b for k,b in old.items()))
        current['bindings']=all_bindings
        return dict(old=len(old),extra=len(all_bindings)-len(old))
    def close(k):
        def one(mem):
            batch=current.get(k)
            if batch is None:return dict(status='unavailable',reason='preparation')
            bound=current.get('bindings',getattr(mem,'bindings',{}))
            return batch.finish(bound,current['transfer']) if k=='fourth' else batch.finish(bound)
        return one
    def wrap(h,*,operations,**original):
        # Run all original operations in order. The overall transfer result
        # remains available for independent reconstruction, never re-computed.
        need(operations[-1][0]=='transfer')
        def transfer(mem):
            out=operations[-1][1](mem)
            current['transfer']=out
            return out
        ops=operations[:-1]+(('transfer',transfer),('cal2_terms',second),
            ('cal3_terms',third),('cal4_terms',fourth),('means',store),('cal_draws',combine),
            ('cal2',close('second')),('cal3',close('third')),('cal4',close('fourth')))
        return cap.complete(h,operations=ops,**original)
    try:return prior.run(SimpleNamespace(complete=wrap),h,post=post,**kw)
    finally:current.clear()
