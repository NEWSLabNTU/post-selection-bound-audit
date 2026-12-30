"""Wayformer WOMD 30G A04. Authenticated, isolated fields in memory only.
Use a bind_q7.Endpoint for this exact scope. Existing returns go straight to
prior/returned. This join is only for a missing return after separate release.
No capability here authenticates an observation or grants a read.
"""


def need(ok, name):
    if not ok:
        raise ValueError(name)


def _row(obj, names):
    need(type(obj) is dict and len(obj) == len(names) and all(k in obj for k in names),
         'projection')
    return tuple(obj[k] for k in names)


def _past(reader, scope, i, wid, item):
    # The actual identifiers below come from the observation, never the request.
    # The two trajectory members are scalar callbacks, not full arrays or archives.
    bound, cache, n, key, shard, history, target, sm, sa, cm, ca = _row(item, (
        'scope', 'cache_sha256', 'ordinal', 'window_id', 'shard_sha256',
        'history_sha256', 'track_index_to_predict', 's0_obj_trajs_mask',
        's0_obj_trajs', 'cand_obj_trajs_mask', 'cand_obj_trajs'))
    need(type(bound) is type(scope) and bound == scope and type(n) is int and
         n == i and key == wid, 'history-link')
    need(callable(sa) and callable(ca), 'scalar-only')
    return reader.Past(bound, cache, n, key, shard, history, target,
                       reader.Block(sm, sa), reader.Block(cm, ca))


def _options(reader, scope, i, wid, item):
    # Original, already isolated R entries. No derivation from lengths or IDs.
    bound, n, key, complete, rows = _row(item, (
        'scope', 'ordinal', 'key', 'complete', 'replacements'))
    wf = reader.wf
    need(type(bound) is type(scope) and bound == scope and type(n) is int and n == i
         and type(key) is wf.Key and key.window_id == wid, 'action-link')
    need(complete is None or type(complete) is bool, 'coverage')
    if rows is None:
        need(complete is not True, 'unobserved')
        return wf.Options(key, complete, None)
    need(type(rows) is tuple, 'physical-R')
    observed = []
    for value in rows:
        values = _row(value, ('kind','slot','candidate','object_id','candidate_id'))
        need(values[0] == 'R', 'replacement-only')
        observed.append(wf.Replacement(*values))
    # The original wf.menu verifies sequence, legality and both identities.
    return wf.Options(key, complete, tuple(observed))


def historical(endpoint, original, index, history_at, replacements_at=None, *,
               base=None, increment=None):
    """One already authorized missing-history transaction. No old table discovery."""
    import wf_past_q7 as r
    p = endpoint
    need(p.kind == 'tuple' and (p.target.domain,p.target.model) == ('WOMD','Wayformer')
         and p.target == p.source and p.implementation.history is r.h and p.route is r.route
         and type(original) is r.h.Contract, 'wrong-port')
    need(callable(history_at) and (callable(replacements_at) if p.proof.legal_basis
         else replacements_at is None), 'loan')
    def borrow(i, wid):
        return _past(r,p.source,i,wid,history_at(i,wid))
    def actions(i, wid):
        return _options(r,p.source,i,wid,replacements_at(i,wid))
    packet = r.read_inputs(p.target,p.source,p.proof,original,index,borrow,
                           actions if p.proof.legal_basis else None)
    return p.returned(original,packet,base=base,increment=increment)
