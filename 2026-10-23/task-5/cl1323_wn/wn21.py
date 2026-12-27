"""CL1323 WF-plan. Private same-pass projection after the registered seal.
Caller supplies the original WF join context. No reader, scoring, I/O or CLI.
"""
from math import fsum
import gain20 as g
import tables21 as tables

NAMES = ('S-C-med', 'N6-C-med', 'S-N6')
EPS = 1e-9


def point(table, name, who):
    cell = table[name][str(who)]
    if cell['status'] in ('unavailable', 'integrity_error'):
        g.require(cell['point'] is None)
        return None
    g.require(cell['status'] == 'defined' and cell['integrity_error'] is None)
    return g.number(cell['point'])


def project(ctx):
    p = ctx.pop
    seeds = g.SEEDS
    g.require(tuple(ctx.sids) == seeds and ctx.windows_read == p.n == len(ctx.valid))
    g.require(len(ctx.rows) == len(ctx.arms) == len(ctx.actions) == 3)
    weights = g.plan_weights(p)
    g.require(len(p.alpha) == p.n)
    for w, alpha in zip(weights, p.alpha):
        g.same(w, alpha, w * 1e-12)
    # Registered failure/NA keeps its disposition. Never delete an invalid window.
    if ctx.registered_contrasts is None:
        return None
    reg = ctx.registered_contrasts['tables']
    pts = {s: tuple(point(reg, name, s) for name in NAMES) for s in seeds}
    avg = tuple(point(reg, name, 'average') for name in NAMES)
    for j, value in enumerate(avg):
        if value is not None:
            g.require(all(pts[s][j] is not None for s in seeds))
            g.same(value, fsum(pts[s][j] for s in seeds) / 3, EPS)
    if not all(ctx.valid):
        g.require(all(v is None for pt in pts.values() for v in pt))
        return None
    streams = {}
    for i, s in enumerate(seeds):
        rows, losses, actions = ctx.rows[i], ctx.arms[i], ctx.actions[i]
        c, n, u = (losses[a] for a in ('C-med', 'N6', 'S'))
        g.require(len(rows) == len(c) == len(n) == len(u) == p.n)
        for k, r in enumerate(rows):
            g.require((r['key'], r['recording'], r['vehicle_day'], r['city'], r['vehicle'], r['date']) ==
                      (p.keys[k], p.recording[k], p.vday[k], p.city[k], p.vehicle[k], p.date[k]))
            acted = bool(actions['S']['acted'][k])
            selected = 'b:%d' % int(actions['S']['ungated_row'][k]) if acted else 'C-med'
            g.require(r['s_acted'] == acted and r['arms']['S'] == selected
                      and r['arms']['C-med'] == 'C-med' and r['arms']['N6'] == 'N6')
        if None in pts[s]:
            continue
        triples = streams[s] = []
        for k in range(p.n):
            a, b, z = map(g.number, (c[k], n[k], u[k]))
            g.require(actions['S']['acted'][k] or z == a)
            g.require(actions['N6']['acted'][k] or b == a)
            triples.append((a - z, a - b, b - z))
    if len(streams) == 3 and None not in avg:
        out = tables.plan('WF-plan', p, streams, pts, EPS)
        # Preserve the registered daily-order D even if fsum across systems
        # differs in its last bit. Derive the display and R from that same D.
        main, appendix = out['W2_side_mm'], out['gain_appendix_mm']
        d = avg[2]
        g.same(main[-1][3], d, EPS)
        if out['pool_available']:
            base = dict(zip(g.BASE, appendix[-1][3:7]))
            desc = g.derive(d, base)
            out['gain_appendix_mm'] = appendix[:-1] + (appendix[-1][:7] +
                (desc['cost_improve'], desc['cost_avoid'], desc['R']),)
            extra = (desc['net_improve'], desc['net_avoid'])
        else:
            extra = (None, None)
        out['W2_side_mm'] = main[:-1] + (main[-1][:3] + (d,) + extra,)
        return out
    # A registered NA never creates a smaller pool. Keep the three identities
    # and the original D cells. Unaffected single systems retain their totals.
    main, appendix = [], []
    for s in (*seeds, 'average'):
        members = seeds if s == 'average' else (s,)
        key = ('WF-plan', members, 'mm')
        if s in streams:
            base = g.single(streams[s], weights, pts[s], EPS)
            row = tables.layout('WF-plan', members, {str(s): base}, {s: pts[s][2]}, True)
            main.extend(row['W2_side_mm'])
            appendix.extend(row['gain_appendix_mm'])
        else:
            d = avg[2] if s == 'average' else pts[s][2]
            main.append(key + (d, None, None))
            appendix.append(key + (None,) * 7)
    return dict(W2_side_mm=tuple(main), gain_appendix_mm=tuple(appendix),
                absent=(), pool_available=False)
