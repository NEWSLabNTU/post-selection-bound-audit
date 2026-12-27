"""Restricted in-memory projections. The approved parent owns all source bindings.
No opener, storage, role selection, network, fitting or execution entry point.
"""
from math import fsum
from types import SimpleNamespace

import gain20 as g
import tables21 as presentation


def contrast(c, n, s):
    c, n, s = map(g.number, (c, n, s))
    return c - s, c - n, n - s


def plan_after_statistics(prelabel, labels, tables, analysis, eps_mm):
    """join_mtr.statistics, formal scores only. Before formatting or releasing memory."""
    g.require(tuple(analysis.day.SYSTEMS) == g.SEEDS)
    g.require(set(prelabel) == set(labels) == set(g.SEEDS))
    names = ('S-C-med', 'N6-C-med', 'S-N6')
    arms = ('C-med', 'N6', 'S')
    columns = ('key', 'city', 'vehicle_day', 'vehicle', 'date', 'recording')
    windows = prelabel[g.SEEDS[0]]['windows']
    identity = tuple(tuple(w[k] for k in columns) for w in windows)
    pop = SimpleNamespace(n=len(windows), keys=tuple(w['key'] for w in windows),
                          vday=tuple((w['city'], w['vehicle_day']) for w in windows),
                          recording=tuple(w['recording'] for w in windows))
    streams, points = {}, {}
    # Unavailable primary entries keep their original disposition. Do not
    # fabricate a three-system table from a subset or turn conflicts into NA.
    entries = [tables[k][s] for k in names
               for s in [*(str(v) for v in g.SEEDS), 'average']]
    g.require(all(x['integrity_error'] is None for x in entries))
    if any(x['point'] is None for x in entries):
        return None
    for seed in g.SEEDS:
        source = prelabel[seed]
        rows = source['windows']
        g.require(tuple(tuple(w[k] for k in columns) for w in rows) == identity)
        g.require(set(labels[seed]) == set(pop.keys))
        g.require(not set(arms).intersection(source['unavailable']))
        points[seed] = tuple(g.number(tables[k][str(seed)]['point']) for k in names)
        # S is the frozen b:<index> scalar when acted and C-med on abstention.
        streams[seed] = [contrast(*(analysis.arm_loss(w, labels[seed][w['key']], arm)
                                     for arm in arms)) for w in rows]
    for col, name in enumerate(names):
        g.same(fsum(points[s][col] for s in g.SEEDS) / len(g.SEEDS),
               tables[name]['average']['point'], eps_mm)
    return presentation.plan('MTR-plan', pop, streams, points, eps_mm)


def womd_after_fit(*, seed, formal_phase, paired_rows, ordered_ids, registered_fold,
                   scenes, design, result, gate, original_points_mm, eps_mm):
    """One passing seed. Bind the existing CL298 score_ext formal fit in memory.

    The parent authenticates the result, F0 columns, gate and fold map from
    that same fit. Totals are gains over S0 in mm, not arm losses.
    """
    g.require(seed in g.SEEDS and formal_phase.binding['seed'] == seed)
    g.require(formal_phase.evidence['packing'] == 'formal' and gate['pass'] is True)
    f, cert = paired_rows
    ids = tuple(ordered_ids)
    g.require(tuple(f) == tuple(cert) == ids and len(set(ids)) == len(ids))
    support = []
    for key in ids:
        g.require(f[key]['supported'] == cert[key]['supported'])
        g.require(f[key]['keys'] == cert[key]['keys'])
        if f[key]['supported']:
            support.append(key)
    g.require(bool(support) and set(registered_fold) == set(support))
    size = len(support)
    g.require(len(scenes) == size and design.shape == (size, 36))
    columns = result.baseline, result.totals['N6|F0'], result.totals['S|F0']
    g.require(all(len(v) == size for v in columns))
    triples = []
    for i, wid in enumerate(support):
        g.require(scenes[i]['id'] == wid and scenes[i]['fold'] == registered_fold[wid])
        c, n, s = (g.number(v[i]) for v in columns)
        triples.append((s - c, n - c, s - n))
    # Keep only the four additive scalars locally. No cross-seed window export.
    return g.single(triples, [1.0 / len(support)] * len(support),
                    original_points_mm, eps_mm)


def womd_table(passing, summaries, original_w2_mm):
    """After the original common-support and gate checks. Preserve absent cells."""
    return presentation.layout('MTR-F', passing, summaries, original_w2_mm)
