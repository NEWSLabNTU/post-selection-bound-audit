"""T4 post-score consumer. No T3 entry and no access decision here."""
import w13_j
from shared_j import T4, need, role
from members_k import translation


def consume(x,access,named,groups,beside):
    """named is the precommitted per-seed sequence. Consume its iterator once.
    Drop each arm's window vectors after its own summary. Publish only after exact EOF.
    """
    expected=tuple(map(role,named))
    need(expected and len(set(expected))==len(named) and set(expected)<=set(T4),'curve_scope')
    it=iter(groups)
    result={}
    saved=[]
    for p in named:
        block=next(it,None)
        need(block is not None,'curve_missing')
        packet=translation(x,access,p,block)
        sheet=w13_j.curves(x.base,access,(p,),(packet,),lambda s,r: saved.append((s,r)))
        result.update(sheet['rows'])
        del packet,block
    extra=object()
    need(next(it,extra) is extra,'curve_extra')
    if saved:
        seed,objs=saved[0]
        need(len(saved)==len(named) and all(s==seed and len(o)==len(objs)
             and all(a is b for a,b in zip(o,objs)) for s,o in saved),'different_u32')
        beside(seed,objs)
    return dict(seed=x.base.seed,phase='T4',display_only=True,rows=result)
