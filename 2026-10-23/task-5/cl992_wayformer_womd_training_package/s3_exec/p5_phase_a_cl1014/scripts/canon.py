"""CL1014-03 P4 stop diagnostic: order-insensitive digests of the agent axis (pure numpy, used on both hosts).
valid  = agents with obj_trajs_mask[:, 20] == 1 (distance to centre finite at line 623), digested in stored order;
rest   = the other agent rows (distance 1e10, ties), digested as a sorted set of row bytes;
allset = all agent rows as a sorted set of row bytes."""
import hashlib
import numpy as np
AGENT_FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
def rows(g):
    a = {f: np.ascontiguousarray(np.asarray(g[f])) for f in AGENT_FIELDS}
    n = a['obj_trajs_mask'].shape[0]
    return a, [b''.join(a[f][i].tobytes() for f in AGENT_FIELDS) for i in range(n)]
def canon(g):
    a, r = rows(g)
    valid = a['obj_trajs_mask'][:, -1] == 1
    hv, hr, ha = hashlib.sha256(), hashlib.sha256(), hashlib.sha256()
    for i in range(len(r)):
        if valid[i]: hv.update(r[i])
    for x in sorted(r[i] for i in range(len(r)) if not valid[i]): hr.update(x)
    for x in sorted(r): ha.update(x)
    return {'n_rows': len(r), 'n_valid_at_20': int(valid.sum()), 'valid_in_order': hv.hexdigest(),
            'rest_as_set': hr.hexdigest(), 'all_as_set': ha.hexdigest()}
def probe():
    x = np.full(40, 1e10); x[[3, 17, 29]] = [5.0, 1.0, 3.0]
    out = {'argsort_default': np.argsort(x)[:32].tolist(), 'argsort_stable': np.argsort(x, kind='stable')[:32].tolist()}
    try:
        from numpy._core._multiarray_umath import __cpu_features__ as cf
        out['simd_true'] = sorted(k for k, v in cf.items() if v and k.startswith(('AVX', 'SSE4', 'FMA')))
    except Exception as e:  # noqa: BLE001
        out['simd_true'] = 'unavailable %s' % e
    return out
