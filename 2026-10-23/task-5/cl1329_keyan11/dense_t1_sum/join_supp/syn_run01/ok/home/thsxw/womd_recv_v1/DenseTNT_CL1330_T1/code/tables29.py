"""CL1329 candidate r2 for the DenseTNT and NDPNet T1 call. Restricted projection only.
Calls the original tables21.t1 unchanged, then adds two keys taken from the same
aligned F0-29 rows. No file read, write, score or approval.
Supersedes ..\\tables29.py (5dcc7c9e...): the flag is now checked against the original
action and its legality in the scene's own menu, W4 of the same row is summed directly
inside the executed windows, and T_off is carried beside D_A.
"""
import tables21 as base
import executed29 as e

VIEW = 'F0-29'


def window(scene):
    """Original flag, independent action evidence, empty-menu flag for one scene.
    Returns None when the flag is absent."""
    r = scene[VIEW]
    f = r.get('S_abstain')
    if type(f) is not bool or 'S_action' not in r:
        return None
    swaps = [k for k in scene['actions'] if k[0] == 'R']
    chosen = r['S_action']
    # The scoring program wrote the flag and the action from one choice index.
    # The action must be a member of this scene's own legal replacement menu.
    e.need(chosen is None or chosen in swaps, 'action outside the legal menu')
    return (not f), chosen is not None, not swaps


def executed(side, products, j, eps):
    ok = tuple(j['passing'])
    desc = e.described(side, ok)
    per, why = {}, []
    for p in products:
        s = p['seed']
        if s not in ok:
            continue
        try:
            scenes = p['scenes']
            n = len(scenes)
            marks = [window(x) for x in scenes]
            if any(m is None for m in marks):
                per[s] = None
                why.append('execution flag')
                continue
            rows = [x[VIEW] for x in scenes]
            v = j['per_seed'][str(s)]['views'][VIEW]
            cell = e.one([r['W1'] for r in rows], [r['W4'] for r in rows], [r['W2'] for r in rows],
                         [m[0] for m in marks], [m[1] for m in marks], [1. / n] * n, eps,
                         empty=[m[2] for m in marks])
            per[s] = e.close(cell, v['W1']['point'], v['W2']['point'], eps, desc[s])
        except e.CAUGHT as x:
            # Only this seed and the mean are emptied. The pooled set is not changed.
            per[s] = None
            why.append(str(x) or type(x).__name__)
    return e.layout(j['model'], ok, per), ('same_read' if not why else 'absent:' + why[0])


def t1(products, j, eps):
    # Same original T1 call, after acceptance, before the products are discarded.
    side = dict(base.t1(products, j, eps))
    try:
        side['executed_mm'], side['executed_status'] = executed(side, products, j, eps)
    except e.CAUGHT as x:
        # A defect here empties this field only. The original supplement stays as it was.
        side['executed_mm'] = None
        side['executed_status'] = 'absent:' + (str(x) or type(x).__name__)
    return side
