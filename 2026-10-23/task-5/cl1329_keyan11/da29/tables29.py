"""CL1329 candidate for the DenseTNT and NDPNet T1 call. Restricted projection only.
Calls the original tables21.t1 unchanged, then adds one separate signed key taken from
the same aligned F0-29 rows. No file read, write, score or approval.
"""
import tables21 as base
import executed29 as e

VIEW = 'F0-29'


def executed(products, j, eps):
    ok = tuple(j['passing'])
    n = len(products[0]['scenes'])
    weight = [1. / n] * n
    per = {}
    why = None
    for p in products:
        s = p['seed']
        if s not in ok:
            continue
        rows = [r[VIEW] for r in p['scenes']]
        acted = []
        for r in rows:
            f = r.get('S_abstain')
            if type(f) is not bool or 'S_action' not in r:
                acted = None
                why = 'execution flag'
                break
            # The scoring program wrote both from one choice index. They must agree.
            e.need((r['S_action'] is None) == f, 'flag and action disagree')
            acted.append(not f)
        v = j['per_seed'][str(s)]['views'][VIEW]
        cell = e.one([r['W1'] for r in rows], [r['W2'] for r in rows], acted, weight, eps)
        per[s] = e.close(cell, v['W1']['point'], v['W2']['point'], eps)
    return e.layout(j['model'], ok, per), ('same_read' if why is None else 'absent:' + why)


def t1(products, j, eps):
    # Same original T1 call, after acceptance, before the products are discarded.
    side = dict(base.t1(products, j, eps))
    try:
        side['executed_mm'], side['executed_status'] = executed(products, j, eps)
    except (e.Mismatch, KeyError, TypeError, IndexError) as x:
        # A defect here empties this field only. The original supplement stays as it was.
        side['executed_mm'] = None
        side['executed_status'] = 'absent:' + (str(x) or type(x).__name__)
    return side
