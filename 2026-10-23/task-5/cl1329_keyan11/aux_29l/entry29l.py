"""29L. One trusted process, one model. No file, network, sampling or output.

Run the per-model request only inside the authorized custodian. The caller
owns source/version proof, decoder restrictions and one-shot authority.
No function in this module can certify those facts or create a permit.
"""
from dataclasses import dataclass
import numpy as np
import one_pass_k as K

need=K.need
SEEDS=K.K.SEEDS
TAG='S-CG_over_native_H'
NATIVE={'AutoBot':'window_quantities.H_top1','Wayformer':'b7.row[3]'}
ITEMS={'AutoBot':('A25','A26','A27'),'NDPNet':('A25','A27'),'Wayformer':('A25','A27')}

@dataclass(frozen=True)
class Header:
    batch:str
    model:str
    version:str                # exact existing source version, independently verified
    order_ref:str              # same registered window axis across cells
    draw_ref:str               # original table identity, never a newly seeded table
    seeds:tuple
    passed:tuple
    draw_ids:tuple
    draws:object               # zero-based original positions, duplicates preserved
    keys:object                # None only for direct NDP first-seed order

@dataclass(frozen=True)
class Order:
    order_ref:str
    draw_ref:str
    keys:tuple
    draw_ids:tuple
    draws:object

def bind_order(h,order):
    # Only the ordered axis is shared. Never copy another model's gate or data.
    from dataclasses import replace
    need(h.model in ('AutoBot','Wayformer') and h.keys is None,'order-target')
    for field in ('order_ref','draw_ref','draw_ids'):
        need(K.same(getattr(h,field),getattr(order,field)),'order-'+field)
    need(np.array_equal(h.draws,order.draws),'order-draws')
    return replace(h,keys=order.keys)

def _bound(h,keys):
    return K.Bound(h.batch,K.K.J.old.Axis(h.model,keys,h.seeds,h.passed,h.draw_ids,h.draws))

def check_headers(a,b,model,n):
    need(type(a) is Header and type(b) is Header,'headers')
    need(a.model==model and model in ITEMS,'cell')
    for name in ('batch','version','order_ref','draw_ref'):
        v=getattr(a,name)
        need(type(v) is str and v.strip(),'unbound-'+name)
    for name in ('model','version','batch','order_ref','draw_ref','seeds','passed','draw_ids','keys'):
        need(K.same(getattr(a,name),getattr(b,name)),'binding-'+name)
    need(K.same(a.seeds,SEEDS) and type(a.passed) is tuple and len(a.passed)==3 and
         all(type(x) is bool for x in a.passed) and any(a.passed),'seeds-or-gates')
    need(type(a.draw_ids) is tuple and len(set(a.draw_ids))==len(a.draw_ids)>0,'draw-identifiers')
    for h in (a,b):
        m=h.draws
        need(type(m) is np.ndarray and m.dtype.kind in 'iu' and
             m.shape==(len(a.draw_ids),n) and m.min()>=0 and m.max()<n and
             not m.flags.writeable,'registered-draws')
    need(np.array_equal(a.draws,b.draws),'binding-draws')
    if a.keys is not None:
        need(type(a.keys) is tuple and len(set(a.keys))==len(a.keys)==n and
             all(type(k) is str and k for k in a.keys),'registered-keys')
    else:
        need(model=='NDPNet','original-order-needed')

def _nd_columns(held):
    base,cg,count,flags=(frozenset(s.split()) for s in K._COLUMNS['NDPNet'])
    if base|cg|count <= held:
        return base|cg|count|(flags&held)
    return base|flags if base|flags<=held else frozenset()

def _primary(packets,fields,n):
    # One pass over the original first-seed stream. Keep only requested scalars.
    need(K.same(tuple(p[0] for p in packets),SEEDS),'packet-seeds')
    seed,passed,rows,counts=packets[0]
    small=[]
    for row in rows:
        need(len(small)<n,'primary-overflow')
        f=row['F0-29']
        x={k:f[k] for k in ('C_eval','S','N6','W1','W4','W2')}
        for flag in ('S_abstain','N6_abstain'):
            need(('F0-29.'+flag in fields)==(flag in f),'primary-flags')
            if flag in f:x[flag]=f[flag]
        if 'F0-29.other_totals.CG|F0' in fields:
            x['other_totals']={'CG|F0':f['other_totals']['CG|F0']}
        small.append({'id':row['id'],'fold':row['fold'],'F0-29':x})
    keys=tuple(r['id'] for r in small)
    need(len(keys)==n and all(type(k) is str and k for k in keys) and len(set(keys))==n,'primary-order')
    return keys,((seed,passed,iter(small),counts),)+packets[1:]

def _apply(model,expected,source,allowed,held,take,confirm,keep,*,support=None,existing=None,
           publish_order=None,n=5858):
    check_headers(expected,source,model,n)
    need(type(held) is frozenset and type(allowed) is frozenset,'inventory')
    need(support is None or model=='AutoBot','no-split')
    need(publish_order is None or model=='NDPNet','no-axis-export')
    need(callable(keep) and callable(take) and callable(confirm),'in-process')
    columns=frozenset(' '.join(K._COLUMNS[model]).split())
    native=NATIVE.get(model)
    need(allowed<=columns|({native} if native else set()),'permitted-columns')
    if existing is not None:
        need(native is not None and native in allowed & held,'native-scope')
    items=ITEMS[model]
    keys=expected.keys
    used=[]
    def decode(fields):
        need(not used and fields and fields<=allowed&held&columns,'one-projection')
        used.append(fields)
        return take(fields)
    # Frozen holder's check of model membership, ordered positions, all seed
    # commitments, permitted fields and this one dispatch, before any consume.
    need(confirm(expected,source,items,allowed,held) is True,'custody')
    if keys is None:
        fields=_nd_columns(held)
        if not fields:
            return keep({'A25':dict(missing='original-columns-or-flags'),
                         'A27':dict(missing='original-columns-or-counts'),TAG:dict(missing='H_native_mm')})
        packets=tuple(decode(fields))
        need(K.same(tuple(p[1] for p in packets),expected.passed),'packet-gates')
        keys,buffered=_primary(packets,fields,n)
        reads=[]
        def project(fields_now):
            need(not reads and fields_now==fields,'identical-projection')
            reads.append(True)
            return buffered
    else:
        project=decode
    bound=_bound(expected,keys)
    other=_bound(source,keys if source.keys is None else source.keys)
    scope=K.Scope(bound,frozenset(items)|{TAG},allowed)
    src=K.Source(other,held,project)
    if existing is None:
        out=K.reduce_once(scope,src,items,support=support)
        out[TAG]=dict(missing='H_native_mm')
    else:
        import adapter29l
        out=adapter29l.reduce_once(scope,src,items,support=support,existing=existing)
    need(set(out)==set(items)|{TAG},'result-coverage')
    if expected.keys is None:need(reads==[True],'primary-consumed')
    if publish_order is not None and used:
        publish_order(Order(expected.order_ref,expected.draw_ref,keys,expected.draw_ids,expected.draws))
    return keep(out)

def request(model,expected,source,allowed,held,take,confirm,keep,*,support=None,existing=None,
            publish_order=None):
    # 5858 comes from the original batch, never infer from the stream.
    _apply(model,expected,source,allowed,held,take,confirm,keep,support=support,existing=existing,
           publish_order=publish_order,n=5858)
