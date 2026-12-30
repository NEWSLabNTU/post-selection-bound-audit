"""T4 only. The caller owns releases and supplies already-consumed named products."""
from shared_j import T4, confirm, need, role, row, search, three


def curves(base,access,named,consumed,beside):
    """No T3 call. named is the pre-existing scope, not deduced from received cells.

    beside(seed, tuple_of_originals) pairs with the existing U32 row/interval
    inside the caller. No U32 arithmetic and no per-window keys in this return.
    """
    confirm(base,access,named,consumed,'T4')
    rows={}
    original=None
    for g in consumed:
        metrics,refs=search(base,g)
        if original is None:
            original=refs
        rows[role(g.product)]=row(*role(g.product),metrics)
    if original:
        beside(base.seed,original)
    return dict(seed=base.seed,phase='T4',display_only=True,rows=rows)


def display(seeds,sheets):
    got={}
    for sheet in sheets:
        s=sheet['seed']
        need(s not in got and sheet['phase']=='T4' and sheet['display_only'] is True and
             sheet['rows'] and set(sheet['rows'])<=set(T4),'sheet')
        for k,r in sheet['rows'].items():
            need(k==(r['method'],r['index']),'sheet_role')
        got[s]=sheet['rows']
    return three(seeds,got,T4)
