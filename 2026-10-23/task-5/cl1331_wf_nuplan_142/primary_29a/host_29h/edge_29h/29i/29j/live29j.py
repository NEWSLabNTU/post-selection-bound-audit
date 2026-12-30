"""P09 source-side return expression for the owner's existing synchronous take."""


def from_live(key, predictions_by_seed, target_xy, mask_accepted, *, mask30, reason,
              window_id, slot, sources):
    """Return the exact producer29i record, before any original host delivery.

    The authenticated owner supplies the target key/id, its zero-based position
    at entry to this take, and the three (seed, Ledger, consumed row, result)
    references retained during this same join. A native missing result is None.
    No lookup, clock, cursor advance, authentication or release takes place here.
    """
    from json import loads

    if type(slot) is not int or slot < 0 or type(key) is not str or type(window_id) is not str:
        raise ValueError('target identity')
    if type(predictions_by_seed) is not dict or type(sources) is not tuple or len(sources) != 3:
        raise ValueError('live sources')
    seeds = tuple(predictions_by_seed)
    if len(seeds) != 3 or any(type(s) is not int for s in seeds):
        raise ValueError('live seeds')
    identity = loads(key)
    members = []
    for expected, source in zip(seeds, sources):
        seed, ledger, row, result = source
        if type(seed) is not int or seed != expected or predictions_by_seed[seed] is not result:
            raise ValueError('source association')
        if slot >= len(ledger.windows) or ledger.windows[slot] is not row:
            raise ValueError('source row reference')
        k = row['key']
        if row['window_id'] != window_id or identity != [k['recording_id'], k['anchor_us'], k['center_id']]:
            raise ValueError('target association')
        if result is not None:
            if type(result) is not tuple or len(result) != 3:
                raise ValueError('native result')
            tr, prob, top = result
            n = len(row['actions'])
            if tr.shape != (n, 6, 60, 5) or prob.shape != (n, 6) or top.shape != (n,):
                raise ValueError('native axes')
        members.append((seed, ledger.sha256, row, result))
    return key, window_id, tuple(members), target_xy, mask_accepted, mask30, reason
