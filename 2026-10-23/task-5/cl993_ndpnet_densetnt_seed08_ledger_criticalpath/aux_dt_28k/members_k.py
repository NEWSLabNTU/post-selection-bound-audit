"""In-memory join between r7 producer identities and already scored mm columns.
No storage, release, model, scoring, random stream creation or access tracking.
"""
from typing import NamedTuple
from shared_j import LEVELS, equal, finite, need, role
import ports_j


class Inputs(NamedTuple):
    base: object                 # ports_j.from_main(...)
    ledger: dict                 # same projected.ledger(...) object
    expected: dict               # independent check_pos identities (hashes by metadata field)
    assignment: dict             # Product -> original member for each final window, in T1 order


class Group(NamedTuple):
    product: object              # actual Product from the original stage
    members: object              # iterator of (member, decoded metadata, scored_windows)


def inputs(seed, source, windows, originals, ledger, matrix, expected, assignment):
    """Only on the original verified T1 support. No reconstruction of filtered IDs."""
    base=ports_j.from_main('DenseTNT',seed,source,windows,originals,ledger,matrix)
    need(type(seed) is int and len(base.windows)>0,'seed')
    return Inputs(base,ledger,expected,assignment)


def ordered(x, product, src):
    """Iterate scored data for this Product in the original final-window order.
    Member order and window order inside each shard need not equal T1 order.
    A member with no final windows still has a metadata record and zero scores.
    """
    b=x.base
    need(equal(product,src.product) and product.seed==b.seed and
         product.source==b.source and product.model==b.model,'product')
    who=x.assignment[product]
    need(len(who)==len(b.windows) and len(set(product.members))==len(product.members)
         and set(who)<=set(product.members),'assignment')
    owner={w.name:k for w,k in zip(b.windows,who)}
    need(len(owner)==len(who),'duplicate_scene')
    groups=set()
    held={}
    amp=float(LEVELS[product.method][int(product.index)])
    for member,meta,rows in src.members:
        need(member in product.members and member not in groups,'member')
        groups.add(member)
        need(meta['model']=='densetnt' and type(meta['seed']) is int and meta['seed']==b.seed
             and meta['predictor']=='model' and meta['product']==product.method
             and finite(meta['amplitude']) and meta['amplitude']==amp
             and finite(meta['stream_amplitude']) and meta['stream_amplitude']==amp,'arm')
        for field in ('checkpoint_sha256','action_table_sha256','n0_sha256','action_code_sha256'):
            need(bool(x.expected[field]) and meta[field]==x.expected[field],'origin')
        if product.method=='N2':
            need(meta.get('excluded_actions')=='O','order_control')
        for sid,keys,scored in rows:
            need(sid in owner and owner[sid]==member,'member_window')
            need(sid not in held,'duplicate_window')
            held[sid]=(keys,scored)
    need(groups==set(product.members) and held.keys()==owner.keys(),'coverage')
    for w in b.windows:
        keys,values=held.pop(w.name)
        yield w,keys,values


def translation(x,access,product,src):
    """keys are r7 strings aligned with the vector of already computed Top-1 ADE in mm."""
    def rows():
        for w,keys,values in ordered(x,product,src):
            n=len(w.slots)
            L=len(w.outside)
            need(len(keys)==len(values)==n*L,'draw_count')
            observed=dict(zip(keys,values))
            need(len(observed)==len(keys),'duplicate_draw')
            out=[]
            for i in range(n*L):
                if product.method=='N1':
                    h,j=divmod(i,L)
                    k='N1:%d:%d'%(h+1,j)
                    symbol=('N1',w.slots[h],j)
                else:
                    need(product.method=='N1b','not_translation')
                    k='N1b:%d'%i
                    symbol=('N1b',i)
                need(k in observed,'draw_identity')
                value=observed.pop(k)
                need(finite(value) and value>=0,'mm')
                out.append((symbol,value))
            yield w.pos,w.name,tuple(out)
    return ports_j.translations(x.base,access,(product,),((product,tuple(rows())),))[0]
