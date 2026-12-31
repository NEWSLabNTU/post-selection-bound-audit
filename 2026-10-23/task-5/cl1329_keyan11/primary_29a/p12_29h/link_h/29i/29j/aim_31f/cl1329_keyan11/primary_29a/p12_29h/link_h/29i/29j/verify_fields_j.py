"""29J / 31F, outstanding 02/03 checks on the proposed two F0 paths.

Use the original invented 29I axis for the two fits. The shared point
calculation uses the signed 25/29 hand case and the 29J off example.
No Products, Cursor, protected output, S4 computation or worker channels.
"""
from functools import partial
from math import fsum, hypot
from pathlib import Path
from types import SimpleNamespace as NS
import sys

I = Path(__file__).resolve().parent.parent
SYNTH = I.parents[3] / 'mechanism_common_r16_synth_1228'
sys.path[:0] = [str(I / 'next'), str(I), str(SYNTH)]
import accept16 as signed
import measured_next as m
from measured_next import np, c, w, link, s4, packets as fields, require
from artificial_i import artificial
import profile_fields_j as profile


def packets_wf(wf, prepared, native, acts, outer):
    for f in wf.choose.iter_folds(prepared, acts=acts):
        if outer is not None and f.outer != outer:
            continue
        snapshot = {}
        p = c.wf_packet(prepared, wf.retain(prepared, f, snapshot.update))
        j = c.TAGS.index(p.tag)
        p.seed, p.z = prepared.seeds[p.tag], native[j]
        p.impl, p.fit, p.atol_mm = s4, f, 1.e-9
        yield j, p, c.check_packet


def packets_ab(ports, dev, bank, origin, acts, cell, outer):
    # Begin at score_ext's in-memory calibration event. Never manufacture
    # a first-read receipt or invoke the holder's reader / S4 entry.
    core = sys.modules['cl298_core']
    target = np.stack([y for _, _, y in bank])
    donor = core.K9.first_donor(core.P.stratum_p3(dev.v0), dev.day, dev.v0,
                                list(dev.window_id), dev.repl)

    class Invented(ports.collect.ArmPackets):
        def __init__(self, j, z):
            self.j, self.seeds = j, tuple(s4.common.SEEDS)
            self.cell, self.n, self.fold = cell, z.d.n, z.d.fold
            self.target, self.native_mm = target, 1000.*z.Y0
            self.x = z.X[list(cell.live)]
            menus = {}
            for i in cell.live:
                pos = [0, *cell.records[j][i].positions]
                menus[i] = dict(Y=z.acts[i]['Y'][pos], kind=z.acts[i]['kind'][pos], projected=True)
            self.z = NS(acts=menus, donor=z.donor.copy())
            self.folds = [NS(outer=a, choices={}, selected={}, menus={},
                             n6=ports.collect.moves(self.n)) for a in range(5)]
            self.stage = 'calibration'

    for j, tag in enumerate(c.TAGS):
        rows = origin.records[j]
        native = np.stack([r.native for r in rows]) / 1000.
        z = NS(d=dev, X=np.stack([r.x for r in rows]), Y0=native,
               E=native-target/1000., acts=acts[tag], donor=donor)
        obs = Invented(j, z)
        # Use the common 31F synthetic grid and per-scenario mean. This does
        # not load the CL436 first-read CLI or certify its cl162 dependency.
        result = core.score_ext(z.d, z.X, z.Y0, z.E, z.acts, z.donor,
                                s4.native.Grid, s4.native.average, lambda a: ~np.isin(z.d.fold, [a]),
                                strict_tables=True, n6_1se_units=core.scenario_units,
                                workers=1, log=lambda *_: None,
                                observe=partial(obs.observe, obs.seeds[j]))
        for f in obs.folds:
            a = f.outer
            if outer is not None and a != outer:
                continue
            require(f.inherited and set(f.choices) == set(fields.DIRECT) | {'S', 'Sdonor'},
                    'ab-selections')
            one = ports.compare.fold_choices(result.per_fold['N6-1se'])[a]
            f.selection = dict(outer=a, selected=f.selected,
                               no_utility=fields.no_utility(f.selected, f.n6_grid, one),
                               direct=max(fields.DIRECT, key=lambda k: f.choices[k]['U']))
            arms = dict(S=f.S, Sdonor=f.D, C=f.C, CG=f.CG, N6=f.n6)
            for label, b in arms.items():
                key = label+'|F0'
                require(np.array_equal(b.act[f.te], result.acted[key][f.te]), 'ab-held-acted')
                b.gain_mm = result.increments[key].copy()
            p = NS(tag=c.TAGS[j], outer=a, axis=cell.keys, live=cell.live,
                   fold=obs.fold, x=obs.x, keep=obs.fold != a, test=obs.fold == a,
                   train_idx=f.tr, test_idx=f.te, target_mm=obs.target, cal_mm=obs.cal,
                   u_mm=f.u, speed=f.speed, arms=arms, T=f.T, R=f.R, choices=f.choices,
                   fit=f, z=obs.z, seed=obs.seed, impl=s4, atol_mm=1.e-9)
            yield j, p, ports.ab.check_packet


def same(prop, x, y):
    signed.compare(prop, x.shape == y.shape and x.dtype == y.dtype
                   and x.tobytes() == y.tobytes(), True)


def fit(p, ix, draw):
    q, trace = fields.student(p, ix, draw)
    cols = [p.arms[k].move_mm[ix] for k in ('CG', 'N6', 'S', 'Sdonor')]
    trained = fields.bind(p.u_mm[ix], *cols, q, p.speed[ix], p.fold[ix] != p.outer)
    require(q is trained.student, 'same-student')
    return q, trace, trained


def leakage(before, trace, records, p, ix, draw):
    """The changed outer bank has already gone through the native fitter."""
    a = p.outer
    fold = p.fold[ix]
    held, tr = fold == a, p.train_idx
    require(held.any() and not np.array_equal(before.target_mm[p.test], p.target_mm[p.test]),
            'outer-perturbation')
    same(16, before.target_mm[p.keep], p.target_mm[p.keep])
    same(16, before.train_idx, tr)
    same(16, before.u_mm[tr], p.u_mm[tr])
    same(16, before.x, p.x)
    same(16, before.speed[ix], p.speed[ix])
    same(16, before.arms['S'].prior_mm[ix], p.arms['S'].prior_mm[ix])
    for name in ('CG', 'N6', 'S', 'Sdonor'):
        b, v = before.arms[name], p.arms[name]
        same(16, b.move_mm[tr], v.move_mm[tr])
        same(16, b.act[tr], v.act[tr])
    same(16, before.arms['S'].j[tr], p.arms['S'].j[tr])
    signed.compare(16, before.choices == p.choices, True)
    q, logs, trained = fit(p, ix, draw)
    same(16, np.stack([records[i].student for i in p.test_idx]), q[held])
    for prev, now in zip(trace.student, logs):
        signed.compare(16, prev == now, True)
    for base, new in ((trace.weights, trained.weights), (trace.fine, trained.fine)):
        for key, value in base.items():
            same(16, value, new[key])

    s = p.arms['S']
    x = np.column_stack((p.x, s.prior_mm[ix].reshape(len(ix), 60), p.speed[ix]))
    for f in range(5):
        imitation = s.move_mm[ix].copy()
        imitation[fold == f] += 9.
        pred, _ = c.stu.student(x, imitation, fold, a, f, draw)
        same(16, q[fold == f], pred)

    # Do not pass any evaluation menus, action IDs or gates. Remove both
    # executed replacement fields on a while retaining the original prior.
    allowed = {k: NS(move_mm=p.arms[k].move_mm.copy()) for k in ('CG', 'N6', 'S', 'Sdonor')}
    for k in ('S', 'Sdonor'):
        allowed[k].move_mm[p.test] = 0.
    allowed['S'].prior_mm = s.prior_mm
    erased = NS(outer=a, fold=p.fold, speed=p.speed, x=p.x, u_mm=p.u_mm, arms=allowed)
    clean, _, refit = fit(erased, ix, draw)
    same(18, q[held], clean[held])
    same(18, trained.pred['J'][held], refit.pred['J'][held])
    return len(trained.unresolved) + len(refit.unresolved)


def mean_distance(v):
    return fsum(hypot(float(x), float(y)) for x, y in v) / 30


def signed_step():
    # Supplement 02, row 17: the untested signed 3 / (2, 1, 1) example.
    unit = np.zeros((1, 30, 2))
    unit[:, :, 0] = 1.
    def gain(n6):
        cols = np.stack((2*unit, 0*unit, n6, unit), axis=-1)
        def loss(k):
            y = c.weights_i.predict(cols[..., :k], np.ones((1, k)), np.array([0]))
            return link.loss((3*unit-y)[0])
        return loss(3) - loss(4)
    signed.reject(17, gain(unit), -1., gain(-unit))


def distance(records, trace, p):
    # Independent 30-frame calculation, before pooling seeds or windows.
    for i, item in records.items():
        r = item.row
        alpha = trace.weights['V'][int(r.speed >= 3), 3]
        signed.compare(37, r.alpha, alpha, tol=0.)
        actual = mean_distance(r.u - (r.direct + alpha * item.student))
        own = mean_distance(r.u - (r.direct + alpha * r.s))
        signed.compare(37, item.loss['F'], actual)
        signed.compare(37, item.loss['V'], own)
        bound = alpha * mean_distance(r.s - item.student)
        signed.compare(37, item.loss['F'] - item.loss['V'] <= bound + 1.e-9, True)
        same(37, r.s, p.arms['S'].move_mm[i])
        same(33, r.ps, p.arms['S'].prior_mm[i])
        same(33, r.D, p.arms['Sdonor'].move_mm[i])
        same(33, r.T, p.T.move_mm[i])
        coeff = trace.weights['W'][int(r.speed >= 3)]
        cg = p.arms['CG'].move_mm[i]
        signed.compare(33, r.W, cg * coeff[:2] + coeff[2]*r.n6 + coeff[3]*r.D)


def accounting(cell, bank, out, ids):
    link.entry.bind(cell, bank, out.rows, tuple(tuple(v.window for v in g) for g in out.held))
    fixed = c.fixed_bands(cell, out, ids)
    ledger = m.ledger_fields_j.series(cell, out, ids)
    m.ledger_fields_j.mechanism(cell, out, ids, 1.e-9)
    menus = m.menu_fields_j.ratios(cell, {(v.row.seed, v.row.scene): v.menu
                                         for g in out.held for v in g}, ids, native=True)
    require(len(ledger.draws) == len(fixed.paired) == len(menus.draws) == len(ids), 'draws')
    for l, y, menu in zip([ledger.point]+ledger.draws, [fixed.point]+fixed.paired,
                          [menus.point]+menus.draws):
        require((l is None) == (y is None) == (menu is None), 'empty-draw')
        if l is None:
            continue
        losses = dict(zip(fixed.names, y[-1]))
        for cut in ('off_', 'on_'):
            term = lambda key: l[cut+key]
            signed.compare(35, term('total'), term('weight') + term('rule') +
                           term('menu') + term('absent'))
            signed.compare(35, term('total'), term('alt') + term('back') + term('absent'))
            signed.compare(37, term('menu'), term('swap') + term('own'))
        signed.compare(35, l['H'], l['on_total'] + l['off_total'])
        signed.compare(37, losses['J'] - losses['V'], l['refit'] + l['fv'])
        signed.compare(37, losses['F'] - losses['V'], l['fv'])
        signed.compare(37, l['fv'] <= l['distance'] + 1.e-9, True)
    return ledger


def columns(layout, out):
    for f in layout.blocks:
        rows = [out.held[f.key[0]][k].row for k in f.positions]
        def check_column(name, values):
            k = f.b3.names.index(name)
            signed.compare(33, f.b3.columns[k] == profile.plane.frames(
                np.stack(values), len(rows)), True)
        check_column('W', [r.W for r in rows])
        for name in ('D', 'T'):
            check_column('alpha.' + name, [r.alpha * getattr(r, name) for r in rows])
        for j, axis in enumerate('xy'):
            omit = (all(r.rg == r.rs for r in rows) and
                    all(r.s10 * rows[0].cg10 == r.cg10 * rows[0].s10 for r in rows) and
                    (f.key[-1] == 'off' or all(r.cg or not r.ps[:, j].any() for r in rows)))
            name = 'pS.' + axis
            signed.compare(33, name not in f.b3.names, omit)
            if not omit:
                v = np.stack([r.ps for r in rows])
                v[:, :, 1-j] = 0.
                check_column(name, v)


def profiled(cell, out, ids, ledger):
    # Consume the current runner's point weights, never call 29J's old solver.
    runner = link.paired_h
    layout = runner.blocks.prepare(out.rows)
    columns(layout, out)
    obs = profile.Observe(cell, out, ledger)
    point, _, draws, left, stats, _ = runner.paired(cell, out.rows, ids, original=obs.original)
    require(stats['draws'] == len(draws) == len(ids), 'draw-count')
    summary = obs.summary()
    for law in (summary.first, summary.second, summary.third, summary.fifth, summary.off, summary.on):
        signed.compare(29, law.change <= law.aim + law.delta + law.allowance[0], True)
        signed.compare(29, law.aim <= law.new + law.allowance[1], True)
        signed.compare(29, law.difference, law.aim-law.change)
        signed.compare(29, law.width >= 0, True)
    ix = list(cell.live)
    for i, d in enumerate([point]+draws):
        counts = ((1,)*len(ix) if not i else
                  tuple(np.bincount(ids[i-1], minlength=len(cell.keys))[ix].tolist()))
        amounts = []
        for f, part in zip(layout.blocks, d.parts):
            local = tuple(counts[k] for k in f.positions)
            require(part.key == f.key and sum(local) == part.mass, 'block-order')
            def actual(b, weights):
                if not part.mass:
                    return None
                lengths = runner.lengths(b, weights, 1)
                return NS(point=sum(n*v for n, v in zip(local, lengths))/part.mass)
            x, y = actual(f.b2, part.point_weights[0]), actual(f.b3, part.point_weights[1])
            amounts.append(obs.block(f, local, x, y))
            # Observe.original has already consumed the point and checked B5.
        obs.take(d, amounts)
    low = [None if p is None else p[2] for p in left]
    other = [None if y is None else y['off_total'] for y in ledger.draws]
    lower = profile.separate_lower(low, other)
    if lower is not None:
        signed.compare(32, lower[0], min(runner.q025(low), runner.q025(other)))
    print(cell.name, 'synthetic profile point/draw gaps', point.counts['over_draw'],
          stats['over_draw'], 'missing', point.counts['missing_steps'], stats['missing_steps'],
          'undefined', stats['undefined'], flush=True)


def point29():
    """Signed r16 rows 25/29 and the 29J off block. Only the common point stage."""
    def xy(x=0., y=0.):
        return np.tile(np.array([x, y], dtype=float), (30, 1))

    def hand(seed):
        # Two folds, same speed group. The extra nonnegative column is the
        # registered sum of the first two. Direct and CG already coincide.
        for fold, key in enumerate(('A', 'B')):
            base = xy(2*fold)
            pg = xy(1)
            yield profile.blocks.Row(seed, key, fold, 2, True, False, 10, 10, 5, 5,
                                     pg, pg, 1., 4, True, xy(0, .5), xy(), base, pg,
                                     1., base + pg, xy(), xy(), xy(2-2*fold, 1))
        # Same off example as 29J, with a separate fold and stratum.
        yield profile.blocks.Row(seed, 'a', 2, 7, False, False, 0, 0, 1, 1,
                                 xy(), xy(), 0., 0, True, xy(1), xy(), xy(), xy(),
                                 1., xy(), xy(), xy(), xy(1))

    cell = NS(keys=('A', 'B', 'a'), live=(0, 1, 2))
    held = tuple(tuple(NS(row=r) for r in hand(seed)) for seed in range(3))
    layout = profile.blocks.prepare(tuple(item.row for g in held for item in g))
    obs = profile.Observe(cell, NS(held=held), None)
    # No bands for row 29. The point barrier runs once in the same kernel
    # that supplies the fixed weights to paired(). No resample is requested.
    points, _ = link.paired_h.resolve(layout, (), None, original=obs.original)
    t = obs.summary()
    for law in (t.first, t.second, t.third, t.fifth, t.off, t.on):
        signed.compare(29, law.change <= law.aim + law.delta + law.allowance[0], True)
        signed.compare(29, law.aim <= law.new + law.allowance[1], True)
        signed.compare(29, law.difference, law.aim-law.change)
        signed.compare(29, law.width >= 0, True)
    # Report the actual (enclosed) width, including the computed gap.
    block = obs.originals[0, 'low', 'on'].second
    signed.compare(29, block.change, 2.**.5-1.25**.5)
    signed.compare(29, block.aim, .5/2.**.5)
    signed.compare(29, block.new, .5)
    print('synthetic property 29', len(points), 'blocks', signed.hits[29], 'comparisons',
          'routes', tuple(routes for _, routes in points),
          'change aim new width', *(float(x) for x in
                                    (block.change, block.aim, block.new, block.width)))


def run(name, *, resume=False):
    if name == 'Wayformer':
        if not resume:
            signed_step()
        wf = m.wayformer_sources()
    data, view = artificial(w, live_each=2, shift=1)
    src = w.basis(data, view)
    bank = src.bank('AB')
    acts = {}
    for tag, rows in data['seeds']:
        acts[tag] = {}
        for i in src.cell.live:
            y = rows[i]['top_m']
            kind = np.asarray([s4.C.A_S0] + [s4.C.A_DEL]*31 + [s4.C.A_REP]*(len(y)-32))
            # Artificial modes only. Deletion rows are not predictive modes.
            acts[tag][i] = dict(Y=y, kind=kind, M6=np.repeat(y[:1], 6, axis=0), k0=0)
    cell = src.cell
    if name == 'AutoBot':
        ports = m.autobot_sources()
        dev = w.wf_modules()[3]._axis(src.cell)
        # CL436 keeps ledger positions as its action IDs.
        records = tuple(tuple(NS(key=r.key, positions=r.positions, actions=r.positions,
                                 delta=r.delta, fold=r.fold) for r in seed) for seed in cell.records)
        cell = NS(name=name, keys=cell.keys, live=cell.live, records=records)

    def stream(b, outer=None):
        if name == 'AutoBot':
            yield from packets_ab(ports, dev, b, src.cell, acts, cell, outer)
        else:
            prepared = wf.prep.prepare(src.cell, b)
            native = tuple(m._native(prepared, acts))
            yield from packets_wf(wf, prepared, native, acts, outer)

    ix = np.asarray(cell.live)
    draw = c.stu.bank(97)
    ids = link.paired_h.schedule(len(cell.keys))
    held = [{} for _ in c.TAGS]
    reference, traces = {}, {}
    for j, p, check in stream(bank):
        a = p.outer
        fields.verify_wf(p)
        rows, trace = fields.fold_records(cell, bank, p, j, a, draw, check)
        require((j, a) not in traces and not held[j].keys() & rows.keys(), 'duplicate')
        if not resume:
            distance(rows, trace, p)
        held[j].update(rows)
        if not resume:
            reference[j, a] = p
        traces[j, a] = trace
    out = fields.finish(cell, held, traces)
    require(len(traces) == 15 and all(set(t.audit) == {2, 3} and
            all(len(g) == 5 for g in t.audit.values()) for t in traces.values()), 'training-count')
    if resume:
        # #13039 already compared the fold inputs and weights, fixed ledger,
        # leakage and F-V. Only regenerate the one in-memory base required by
        # the outstanding training certificates and point/draw checks.
        proof = [v for t in traces.values() for g in t.audit.values() for v in g.values()]
        print(name, 'synthetic training', len(proof), 'initial-over',
              sum(v.initial_bounds[0] > profile.plane.LIMIT for v in proof),
              'remaining', len(out.unresolved), 'max-gap-bound-mm',
              float(max(v.gap_bounds[1] for v in proof)), flush=True)
        for j,a,k,arm in out.unresolved:
            v = traces[j,a].audit[k][arm]
            print(name, 'synthetic over', j,a,k,arm,
                  'initial, final mm', float(v.initial_bounds[1]), float(v.gap_bounds[1]), flush=True)
        require(not out.unresolved, 'training-gap')
        profiled(cell, out, ids, m.ledger_fields_j.series(cell, out, ids))
        print(name, 'synthetic continuation complete', dict(signed.hits), flush=True)
        return
    ledger = accounting(cell, bank, out, ids)
    print(name, 'synthetic base folds', len(traces), 'held', len(out.rows), 'draws', len(ids),
          'S-open', sum(r.s_on for r in out.rows), 'positive-distance',
          sum(r.alpha > 0 and not np.array_equal(r.s, v.student)
              for group in out.held for v in group for r in (v.row,)),
          'undefined', ledger.undefined, 'training-gap', len(out.unresolved), flush=True)
    other_gaps = 0
    for a in range(5):
        amended = []
        for (key, pin, y), r in zip(bank, cell.records[0]):
            if r.fold == a:
                y = y + 17.
                y.setflags(write=False)
            amended.append((key, pin, y))
        changed = tuple(amended)
        for j, p, check in stream(changed, a):
            check(cell, changed, p, j, a)
            fields.verify_wf(p)
            other_gaps += leakage(reference.pop((j, a)), traces[j, a], held[j], p, ix, draw)
    require(not reference, 'missing-outer')
    print(name, 'synthetic fixed comparisons', dict(signed.hits),
          'changed-fit training-gap', other_gaps, flush=True)
    require(not out.unresolved and not other_gaps, 'training-gap')
    profiled(cell, out, ids, ledger)
    print(name, 'synthetic fold and draw comparisons complete', dict(signed.hits))


if __name__ == '__main__':
    if len(sys.argv) == 2 and sys.argv[1] == 'point29':
        point29()
    elif len(sys.argv) == 3 and sys.argv[1] in ('Wayformer','AutoBot') and sys.argv[2]=='continue':
        run(sys.argv[1], resume=True)
    elif len(sys.argv) == 2 and sys.argv[1] in ('Wayformer', 'AutoBot'):
        run(sys.argv[1])
    else:
        raise SystemExit('expected Wayformer, AutoBot or point29')
