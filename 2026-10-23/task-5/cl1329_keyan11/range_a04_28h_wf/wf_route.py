"""28H supplement: join only symbolic Wayformer WOMD table-one count vectors."""
from dataclasses import dataclass
import route_h as r

@dataclass(frozen=True)
class Projection:
    field: r.Offer
    band_index: int
    status_index: int
    same_batch: bool
    same_anchor: bool
    same_missing: bool

def select(target, proof, native, projected):
    """native = D01/E descriptors. No key translation, counts or speed-layer recovery."""
    r.validate(target)
    r.require((target.domain,target.model)==('WOMD','Wayformer'),'cell')
    r.require(type(projected) is tuple,'projections')
    base=r.choose(target,proof,native)
    picked={k:(src,path) for k,src,path in base.reuse}
    waiting={k:set(why) for k,why in base.pending}
    missing=set(base.missing)
    routes=r.catalog(target)
    bindings={}
    for f in native:
        key,_,need=routes[f.source,f.path]
        if f.receipt and key in picked and not (set(r.absent(f.proof)) &
                ({'ordered','main_view','full_pool','all_windows','history_only'}|set(need))):
            bindings[key]=f.binding
    for p in projected:
        r.exact(p,Projection)
        f=p.field
        r.exact(f,r.Offer)
        r.validate(f.scope)
        r.require(f.scope==target,'scope')
        i,j=p.band_index,p.status_index
        r.require(type(i) is int and 0<=i<6 and type(j) is int and 0<=j<4,'axis')
        axis=(r.COARSE+r.FINE)[i]
        status=r.STATUS[j]
        tail=axis+'.'+status
        key='count.'+tail
        r.require((f.source,f.path)==('A32','models.Wayformer.'+tail),'route')
        r.require(f.definition==r.SPEED+'|'+axis+'|'+status,'definition')
        r.require(r.symbol(f.binding),'binding')
        extra={'same-batch':p.same_batch,'same-anchor':p.same_anchor,
               'same-missing':p.same_missing,'independent-receipt':f.receipt}
        r.require(all(type(v) is bool for v in extra.values()),'evidence')
        reasons=set(base.gaps)|set(r.absent(f.proof))
        reasons.update(k for k,v in extra.items() if not v)
        missing.discard(key)
        if reasons:
            waiting.setdefault(key,set()).update(reasons)
            continue
        if key in picked:
            r.require(bindings[key]==f.binding,'conflicting-fields')
            continue
        picked[key]=(f.source,f.path)
        bindings[key]=f.binding
    return r.Choice(tuple((k,*picked[k]) for k in sorted(picked)),
                    tuple((k,tuple(sorted(waiting[k]))) for k in sorted(waiting.keys()-picked.keys())),
                    tuple(sorted(missing)),base.gaps)
