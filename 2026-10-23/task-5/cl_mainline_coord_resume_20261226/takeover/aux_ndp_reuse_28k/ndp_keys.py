"""NDPNet post-consumption key projection only. No reader, scorer or authorization.
Dependencies: original bridge_occupancy, ports_j and shared_j on the module path.
The caller owns the verified T1 base, product objects and same-pass data.
"""
from bridge_occupancy import arm, keys
from ports_j import translations, from_n2
from shared_j import T3, T4, finite, need, equal, role, draw_keys


def _index(base, windows, links):
    """links: independently supplied (T1 source position, T1 name, window_id, scenario_id).
    windows: decoded original producer roster records, possibly including non-final rows.
    Never infer the T1 position from a file offset, RNG index or filtered enumeration.
    """
    need(base.model == 'NDPNet' and bool(base.source) and bool(base.windows), 'basis')
    raw = {}
    for row in windows:
        wid = row['window_id']
        need(wid not in raw, 'duplicate window')
        raw[wid] = row
    links = tuple(links)
    need(len(links) == len(base.windows), 'support')
    result = {}
    for w, (pos, name, wid, scenario) in zip(base.windows, links):
        need(equal((pos, name), (w.pos, w.name)), 'T1 order')
        need(wid in raw and wid not in result, 'window')
        row = raw[wid]
        need(equal(scenario, row['scenario_id']), 'scenario')
        need(equal(tuple(row['roster'][1:]), w.slots) and
             equal(tuple(row['outside']), w.outside), 'physical order')
        result[wid] = (w, row)
    need(len({v[0].pos for v in result.values()}) == len(result)
         and len({v[0].name for v in result.values()}) == len(result)
         and len({v[1]['scenario_id'] for v in result.values()}) == len(result), 'support')
    return result


def _product(base, p, meta):
    """Cross-check already bound Product and decoded producer fields. No relabelling."""
    need(meta['model'] == 'ndpnet' and meta['predictor'] == 'model'
         and p.model == base.model, 'model')
    need(type(meta['seed']) is int and meta['seed'] in (20261006,20261007,20261008)
         and str(meta['seed']) == str(base.seed) and equal(p.seed,base.seed), 'seed')
    need(equal(p.source,base.source) and bool(p.members) and bool(p.seal), 'source')
    spec = arm(meta['product'],meta['amplitude'])
    need(role(p) == (spec.key[0],spec.index) and
         meta['stream_amplitude'] == meta['amplitude'], 'amplitude')
    if p.method == 'N2':
        need(meta.get('excluded_actions') == 'O', 'N2 scope')


def translation_cells(base, windows, links, access, stage, named, products, *, unit):
    """products: (original Product, r4 metadata, iterable of (window_id, key, ADE_mm)).
    Only already-scored final rows. named is the original translation subset in order.
    Raw predictions and logits are never ADE. No conversion or reselection.
    """
    need(unit == 'mm', 'unit')
    index = _index(base, windows, links)
    names = tuple(named)
    roles = tuple(map(role, names))
    need((stage == 'T3' and roles == T3[:2]) or
         (stage == 'T4' and roles and len(set(roles)) == len(roles)
          and all(r in T4 for r in roles)), 'scope')
    consumed = []
    for p, meta, ade_mm in products:
        _product(base,p,meta)
        need(role(p) in roles, 'named')
        by_window = {k:{} for k in index}
        for wid, key, mm in ade_mm:
            need(wid in index, 'nonfinal')
            need(key not in by_window[wid], 'duplicate key')
            need(finite(mm) and mm >= 0, 'ADE_mm')
            by_window[wid][key] = mm
        packet = []
        for wid,(w,row) in index.items():
            raw, _ = keys(row,p.method)
            cells = by_window[wid]
            need(set(cells) == set(raw), 'draw coverage')
            physical = tuple(draw_keys(w,p.method))
            need(len(physical) == len(raw), 'draw span')
            # Check both enumerations against the original slot and draw coordinates.
            for token,k in zip(physical,raw):
                fields = k.split(':')
                if p.method == 'N1':
                    expected = ('N1', w.slots[int(fields[1])-1], int(fields[2]))
                else:
                    expected = ('N1b', int(fields[1]))
                need(equal(token,expected), 'draw identity')
            packet.append((w.pos,w.name,tuple((key,cells[k]) for key,k in zip(physical,raw))))
        consumed.append((p,tuple(packet)))
    return translations(base,access,names,tuple(consumed))


def n2_cells(base, windows, links, route, products, actions, n2, *, unit):
    """products: original (Product, r4 metadata) pairs in T3 epsilon order.
    actions: full original iterator per final window_id. n2: existing step1a input packs.
    Check the scored action order without calculating or inferring any winner or gain.
    """
    need(unit == 'mm', 'unit')
    index = _index(base, windows, links)
    products = tuple(products)
    need(tuple(role(p) for p,_ in products) == T3[2:], 'N2 order')
    consumed = []
    for p, meta in products:
        _product(base,p,meta)
        pack = n2[(meta['seed'],int(p.index))]
        consumed.append((p,pack))
    for wid,(w,row) in index.items():
        formal, _ = keys(row,'N2',actions.get(wid))
        for p, pack in consumed:
            entries = pack['ledger']['actions'][w.name]
            need(len(entries) == len(formal), 'action coverage')
            for label,entry in zip(formal,entries):
                parts = label.split(':')
                if label == 'S0':
                    expected = (0,-1,'','',-1)
                else:
                    slot = int(parts[1])
                    old = str(w.slots[slot-1])
                    if parts[0] == 'D':
                        expected = (1,slot,old,'',-1)
                    else:
                        j = int(parts[2])
                        expected = (2,slot,old,str(w.outside[j]),j)
                need(equal(tuple(entry[:5]),expected), 'N2 identity')
                need(finite(entry[5]) and entry[5] >= 0, 'ADE_mm')
    return from_n2(base,route,tuple(consumed))
