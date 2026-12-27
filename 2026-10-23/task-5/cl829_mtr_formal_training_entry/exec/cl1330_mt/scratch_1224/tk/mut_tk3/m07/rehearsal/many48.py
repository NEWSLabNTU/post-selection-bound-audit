"""Supersedes many47.py (kept): the joint part also names the ratios of item 12a that have no value although more than four windows were used, because
check_records42.py line 441 refuses them. Nothing else changed.
Would anything between the labels and the sealed main result, or between the three seeds and the main table, refuse on the REAL ledgers?
Asked without a label. F of each seed (and its O) is read once through the reader of the program. truths47.one() then gives stand-in truths, and
for each of them the program's own flow runs on that seed: three_r3.one (main.summarize_one, native.fit_seed, independent.review) and compact;
when a truth is through in all three seeds, staged_r11.combined, paired and mtr_parent29.close make the joint tables, into memory.
What is not the program's own flow: a window decoded once is kept, so native.reduce_window and independent.rebuild hand back what they gave the first
time, with the truth of the day; the statistics of items 1 to 8 and the usability gate are formed for four truths while reading (their own fixed
limit) and are not formed again. The second fit is the text of independent.fit_view with three calls put in between (PATCH), which only look;
the first truth of every seed also runs the untouched function, and the two must agree to the last bit.
While reading, the two inequalities of the projection record are formed for every truth by projection39's own accumulator, without donors.
Label places named by the release are closed first (labels41.close): whatever opens one ends the process.
Nothing the stand-ins give is written down. The output holds words, places, distances between the two fits, how near a decision came to another one,
and counts of identical stored forecasts.
Usage: many48.py <release or parts.json> <new folder> <processes per seed> <tolerance mm> <truth names, comma> [<windows, for a trial>] [plant]
  plant: a trial fault; in the second fit one coordinate of one truth is moved by a micrometre, and every comparison must then refuse."""
import inspect
import json
import math
import multiprocessing as mp
import sys
import time
import traceback
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'code')]
import common41 as c
import labels41
import ledger41
import measure41
import mtr_parent29
import paper29
import projection39
import staged_r11 as staged
import truths47
from fit29 import dual, independent, main, native, three_r3
from store41 import sha

PATCH = (('            score,inc,j=cells[key]\n            on=', '            score,inc,j=cells[key]\n            LOOK.chosen(arm,options,best,score,tau,test)\n            on='),
         ('                        j[i]=np.argmax(gains)\n', '                        j[i]=np.argmax(gains)\n                        LOOK.menu(gains,paths,int(j[i]))\n'),
         ('                    mask=np.isfinite(score)&(score>tau)&~test\n', '                    mask=np.isfinite(score)&(score>tau)&~test\n                    LOOK.cut(score,tau,grid)\n'))
RATES = (.01, .02, .05, .1, .15, .25, .35, .5, .75)
NO_DONOR = dict(top1=np.zeros((0, 30, 2)), min6=np.zeros((0, 30, 2)))


class Look:
    """How near the second fit came to deciding otherwise. mm, but the scores of N6, which are projections in metres."""

    def __init__(self):
        self.d = dict(menu_gap=math.inf, menu_ties_equal_paths=0, menu_ties_other_paths=0, menus=0, cut_gap=math.inf, cut_equal=0, other_cell_gap=math.inf, act_gap=math.inf)

    def low(self, k, x):
        if x < self.d[k]:
            self.d[k] = float(x)

    def menu(self, gains, paths, j):
        d, top = self.d, gains[j]
        d['menus'] += 1
        same = gains == top
        if same.sum() > 1:
            equal = all(np.array_equal(paths[k], paths[j]) for k in np.flatnonzero(same))
            d['menu_ties_equal_paths' if equal else 'menu_ties_other_paths'] += 1
        rest = gains[~same]
        if len(rest):
            self.low('menu_gap', top - rest.max())

    def cut(self, score, tau, grid):
        if math.isfinite(tau) and tau != 0:
            x = np.abs(score[np.isfinite(score)] - tau)
            self.d['cut_equal'] += int((x == 0).sum())
            x = x[x > 0]
            if len(x):
                self.low('cut_gap', x.min())

    def chosen(self, arm, options, best, score, tau, test):
        q = np.array([o[0] for o in options])
        self.low('other_cell_gap', np.abs(best - q - 1e-6)[q != best].min() if (q != best).any() else math.inf)
        if math.isfinite(tau):
            x = score[test & np.isfinite(score)]
            if len(x):
                self.low('act_gap', np.abs(x - tau).min())


def looking():
    text = inspect.getsource(PLAIN['fit_view'])
    for old, new in PATCH:
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    space = dict(vars(independent))
    exec(compile(text, 'fit_view_with_three_calls', 'exec'), space)
    return space


def fault(e):
    """Class, word and place. The word of the program's own refusals is fixed; another one may hold a value and is left out."""
    where = [[Path(f.filename).name, f.lineno, f.name] for f in traceback.extract_tb(e.__traceback__)][-4:]
    return dict(kind=type(e).__name__, word=str(e) if type(e) in (ValueError, AssertionError, ArithmeticError) else 'left out', where=where)


def positions(n):
    """Places of a quantile beside a whole number without being one: there a threshold may fall one rounding away from a score."""
    return [[u, float(d)] for u in RATES for d in [abs((n - 1) * (1 - u) - round((n - 1) * (1 - u)))] if 0 < d < 1e-6]


def shared(a):
    """Identical stored forecasts of one window, by the tie they could make. None of it looks at a truth."""
    q, rows = a.q, np.arange(len(a.q))[:, None]
    six = q[rows, a.k].reshape(len(q), 6, -1)
    i, j = np.triu_indices(6, 1)
    two = (six[:, i] == six[:, j]).all(2).any(1)
    return bool(two[0]), int(two.sum()), int(((a.p == a.p.max(1, keepdims=True)).sum(1) > 1).sum())


def load(doc, seed, windows, names, t0):
    src = ledger41.Source(ledger41.Files(), doc['inputs'], doc['ledgers'], doc['counts'], 'latest_consecutive_pair')
    src.roster()
    src.histories()
    src.open(seed)
    table = ledger41.table(src.files, doc['tables'][str(seed)], seed)
    n = len(src.ids) if not windows else min(windows, len(src.ids))
    pair, lib, core = c.paired(src, doc, seed), main.library(), projection39.ready()
    rows, more, second, metas = [], {k: [] for k in ('grow_1', 'hundred_metres', 'stands_still')}, [], []
    signs, broken = {k: projection39.accumulator(core) for k in names}, {}
    seen = dict(windows=n, with_candidates=0, windows_with_equal_replacements=0, equal_groups=0, largest_group=0, replacements_in_groups=0, windows_replacement_equals_S0=0,
                windows_S0_six_hold_equal_paths=0, inputs_whose_six_hold_equal_paths=0, inputs_with_tied_top_probability=0, inputs=0, S0_top1_outside_its_six=0, farthest_mm=0.)

    def inputs():
        for i, (m, raw, side, oside, oarr) in enumerate(src.formal(seed)):
            top = int(raw['top1'][0])
            y = truths47.one('toward_other', m.sid, raw['traj'][0, top], (), np.array(raw['traj'][0, raw['kept_ids'][0]], np.float64), src.cv[i])
            yield (m, raw, y, None if src.cv[i] is None else src.cv[i] + 100.), side, oside, oarr
    for i, (m, raw, y, cv, o) in enumerate(pair.formal(inputs())):
        m.selected_ids, m.has_annotation = frozenset(k for k in (*m.slots[1:], *m.outs) if k is not None and sha(k.encode())[0] in '02468ace'), True
        r = PLAIN['reduce_window'](lib, 'MTR', m, raw, y, cv, o, src.cuts, i)
        k = 1 + int((r.kind == 1).sum())                 # S0, removals, replacements, in this order
        assert np.array_equal(r.kind, np.repeat([0, 1, 2], [1, k - 1, len(r.kind) - k]))
        ctx, speed = ledger41.context(m)
        head, x, menu = PLAIN['rebuild'](m, raw, ctx, speed)
        assert np.array_equal(head, r.Y[0]) and np.array_equal(menu, r.Y[k:]) and speed == r.v
        rows.append(r)
        second.append((x, k))
        metas.append(NS(sid=m.sid, superset_index=m.superset_index, ego=m.ego, lexical=m.lexical, slots=tuple(m.slots), outs=tuple(m.outs), has_annotation=True, selected_ids=()))
        for name in more:                                # items 1 to 8 on truths of another size: their own fixed limit
            z = truths47.one(name, m.sid, r.Y[0], r.Y[k:], r.M6, src.cv[i])
            more[name].append(PLAIN['reduce_window'](lib, 'MTR', m, raw, z, cv, o, src.cuts, i).base)
        a = native.decode('MTR', m.slots, m.outs, m.physical, raw)
        for name in names:
            if name not in broken:
                try:
                    signs[name].add(projection39.window(core, m.sid, len(m.outs), r.kind, a.q, a.k, a.p, truths47.one(name, m.sid, r.Y[0], r.Y[k:], r.M6, src.cv[i])), NO_DONOR)
                except Exception as e:
                    broken[name] = dict(fault(e), window=i)
        of_s0, of_all, tied = shared(a)
        seen['windows_S0_six_hold_equal_paths'] += of_s0
        seen['inputs_whose_six_hold_equal_paths'] += of_all
        seen['inputs_with_tied_top_probability'] += tied
        seen['inputs'] += len(a.q)
        seen['S0_top1_outside_its_six'] += r.k0 is None
        seen['farthest_mm'] = max(seen['farthest_mm'], float(1000 * np.linalg.norm(r.Y - r.Y[0], axis=2).mean(1).max()))
        if r.L:
            seen['with_candidates'] += 1
            u, count = np.unique(r.Y[k:].reshape(len(menu), -1), axis=0, return_counts=True)
            g = count[count > 1]
            seen['windows_with_equal_replacements'] += len(g) > 0
            seen['equal_groups'] += len(g)
            seen['largest_group'] = max(seen['largest_group'], int(count.max()))
            seen['replacements_in_groups'] += int(g.sum())
            seen['windows_replacement_equals_S0'] += bool((r.Y[k:] == r.Y[0]).all((1, 2)).any())
        if i % 500 == 0:
            print('%d window %d of %d, %.0f s' % (seed, i, n, time.time() - t0), flush=True)
        if i + 1 == n:
            break
    draws = c.registered(n)
    for name, b in [('toward_other', [r.base for r in rows]), *more.items()]:
        lib.items.usability_gate(lib.items.cl197_bootstrap(b, draws[:2000]))
    folds = np.array([lib.features.scenario_fold(r.key) for r in rows])
    can = np.array([r.L > 0 for r in rows])
    seen['fold_sizes'] = [int((can & (folds == a)).sum()) for a in range(5)]
    seen['quantile_beside_a_whole_place'] = [[a, m, *x] for a in range(5) for m in [int((can & (folds != a)).sum())] for x in positions(m)]
    seen['projection_inequalities'] = dict(held=[k for k in names if k not in broken], broken=broken, worst_mm={k: float(signs[k].max_violation) for k in names if k not in broken})
    return src, table, rows, second, metas, draws, seen


PLAIN = dict(reduce_window=native.reduce_window, rebuild=independent.rebuild, fit_view=independent.fit_view, compare_fold=independent.compare_fold, library=main.library)


def flow(seed, src, table, rows, second, metas, draws, name, tol, first, plant):
    """One truth on one seed through three_r3.one and compact, as staged_r11.seed_stage calls them."""
    t, n = time.time(), len(rows)
    ys = [truths47.one(name, r.key, r.Y[0], r.Y[k:], r.M6, v) for r, (_, k), v in zip(rows, second, src.cv)]
    for r, y in zip(rows, ys):
        r.y, r.loss = y, NS(J=1000 * np.linalg.norm(r.Y - y, axis=2).mean(1), last=1000 * np.linalg.norm(r.Y[:, -1] - y[-1], axis=1))
    lib = PLAIN['library']()
    lib.items = NS(cl197_bootstrap=lambda b, m: 'formed while reading', usability_gate=lambda s: {'pass': True})
    space, apart, out = looking(), measure41.Apart(), dict(untouched_function_agrees='not asked')
    look = space['LOOK'] = Look()

    def second_fit(keys, speeds, X, Y, target, menu):
        if plant:
            target = [v.copy() for v in target]
            target[max(range(n), key=lambda i: (rows[i].L > 0, i))][7, 0] += 1e-6
        ref = space['fit_view'](keys, speeds, X, Y, target, menu)
        if first:
            other = PLAIN['fit_view'](keys, speeds, X, Y, target, menu)
            out['untouched_function_agrees'] = bool(all(np.array_equal(ref[k], other[k]) for k in ('C', 'W1', 'W2', 'W4', 'choice')) and ref['parameters'] == other['parameters']
                                                    and all(np.array_equal(ref['acted'][k], other['acted'][k]) for k in ref['acted']))
        return ref

    def compared(observed, reference, eps):
        apart.take(observed, reference)
        PLAIN['compare_fold'](observed, reference, eps)
    main.library = lambda: lib
    native.reduce_window = lambda lib, model, m, raw, y, cv, o, cuts, i: rows[i]
    independent.rebuild = lambda m, frame, ctx, speed: (rows[frame].Y[0], second[frame][0], rows[frame].Y[second[frame][1]:])
    independent.fit_view, independent.compare_fold = second_fit, compared
    stream = ((m, dict(traj=r.Y[:1, None], top1=[0]), y, None, None) for m, r, y in zip(metas, rows, ys))
    other = ((m, i, None, r.v, y) for i, (m, r, y) in enumerate(zip(metas, rows, ys)))
    g = [1000 * np.linalg.norm(r.Y[k:] - r.y, axis=2).mean(1) for r, (_, k) in zip(rows, second) if r.L]
    out['windows_best_replacement_not_alone'] = int(sum((x == x.min()).sum() > 1 for x in g))
    part = None
    try:
        z, err = three_r3.one(main, 'MTR', seed, [m.sid for m in metas], [m.superset_index for m in metas], src.cuts, table, draws, stream, other, (tol, tol / 1000))
        product = three_r3.compact(z, n, tol)
        out.update(through=True, executed='formed' if 'absent' not in z.executed29 else 'absent: ' + z.executed29['absent'])
        part = NS(seed=seed, index='0' * 64, receipts=dict(F='0' * 64), product=product, errors=err, gate=z.stats, native27=z.native27, executed=z.executed29, failure=None, C=None)
    except Exception as e:
        out.update(through=False, fault=fault(e))
    out.update(seconds=round(time.time() - t), apart_mm=apart.mm, unequal=apart.unequal, near=look.d, peak_mb=c.peak_mb())
    return out, part


def seed_process(doc, seed, names, k, tol, windows, plant, queue):
    t0 = time.time()
    try:
        labels41.close(doc['labels'].get('closed', []))
        src, table, rows, second, metas, draws, seen = load(doc, seed, windows, names, t0)
        queue.put(('ledger', seed, None, dict(seen, seconds=round(time.time() - t0), read_seconds=round(src.files.seconds), files=src.files.files, bytes=src.files.bytes, peak_mb=c.peak_mb()), None))
        queue.put(('ids', seed, None, [r.key for r in rows], None))

        def some(mine):
            for name in mine:
                try:
                    out, part = flow(seed, src, table, rows, second, metas, draws, name, tol, name == names[0], plant)
                except Exception as e:
                    out, part = dict(through=False, fault=dict(fault(e), of='this tool')), None
                queue.put(('truth', seed, name, out, part))
        if k == 1:
            some(names)
        else:                                            # the rows are shared by fork; a child writes only its own truths into them
            ps = [mp.get_context('fork').Process(target=some, args=(names[p::k],)) for p in range(k)]
            for p in ps:
                p.start()
            for p in ps:
                p.join()
        queue.put(('over', seed, None, None, None))
    except BaseException as e:
        queue.put(('died', seed, None, fault(e), None))


def together(parts, ids):
    """The joint step on three stand-in seeds: staged_r11.combined and paired, then the two tables handed to a receiver in memory."""
    t = time.time()
    try:
        draws = c.registered(len(ids))
        result = staged.combined(parts, ids, draws, '0' * 64)
        staged.paired(result, parts, draws)
        got = []
        sink = NS(receive_primary_once=lambda text: not got.append('main'), receive_supplement_once=lambda text: not got.append('supplement'))
        status, note = mtr_parent29.close(result, dual.COLUMNS, paper29, sink)
        gain = result.internal['gain24']
        none = [['|'.join(k), s] for k, v in result.internal['ratio'].items() for s, x in v['per'].items() if x['used'] > 4 and x['point'] is None]
        return dict(ratio_without_value=none, through=status == 0 and got == ['main', 'supplement'], status=status, note=note, gain24='formed' if gain['pool_available'] else 'not pooled',
                    executed=gain['executed_status'], seconds=round(time.time() - t))
    except Exception as e:
        return dict(through=False, fault=fault(e))


if __name__ == '__main__':
    doc, here, k, tol, names = json.loads(Path(sys.argv[1]).read_bytes()), Path(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), sys.argv[5].split(',')
    windows, plant = int(sys.argv[6]) if len(sys.argv) > 6 else 0, 'plant' in sys.argv[7:]
    names = [x for n in names for x in dict(LIKE=truths47.LIKE, HARD=truths47.HARD).get(n, (n,))]
    here.mkdir(mode=0o700)
    t0, queue = time.time(), mp.Queue()
    ps = [mp.Process(target=seed_process, args=(doc, s, names, k, tol, windows, plant, queue)) for s in c.SEEDS]
    for p in ps:
        p.start()
    result, held, ids, left = dict(windows=windows or 'all', tolerance=tol, planted=plant, seeds={str(s): dict(truths={}) for s in c.SEEDS}, joint={}), {}, {}, len(ps)
    with mp.Pool(2) as pool:
        waiting = {}
        while left or waiting:
            for name in [x for x, r in waiting.items() if r.ready()]:
                result['joint'][name] = waiting.pop(name).get()
                print('%.0f s joint' % (time.time() - t0), name, json.dumps(result['joint'][name]), flush=True)
            try:
                what, seed, name, out, part = queue.get(timeout=5)
            except Exception:
                if left and not any(p.is_alive() for p in ps) and queue.empty():
                    result['note'] = 'a seed process went away'
                    left = 0
                continue
            if what in ('over', 'died'):
                left -= 1
            if what == 'ids':
                ids[seed] = out
                continue
            if out is not None:
                (result['seeds'][str(seed)]['truths'] if what == 'truth' else result['seeds'][str(seed)])[name or what] = out
                print('%.0f s' % (time.time() - t0), what, seed, name or '', json.dumps(out, sort_keys=True), flush=True)
            if part is not None:
                held.setdefault(name, {})[seed] = part
                if len(held[name]) == 3:
                    assert ids[c.SEEDS[0]] == ids[c.SEEDS[1]] == ids[c.SEEDS[2]]
                    waiting[name] = pool.apply_async(together, (held.pop(name), ids[seed]))
    for p in ps:
        p.join()
    result['seconds'] = round(time.time() - t0)
    (here / 'RESULT.json').write_text(json.dumps(result, indent=1, sort_keys=True), 'utf-8')
    fits = [v for s in result['seeds'].values() for v in s['truths'].values()]
    bad = [(s, n, v['fault']) for s, q in result['seeds'].items() for n, v in q['truths'].items() if not v['through']] + [('joint', n, v.get('fault', v)) for n, v in result['joint'].items() if not v['through']]
    bad += [(s, 'projection', q['ledger']['projection_inequalities']['broken']) for s, q in result['seeds'].items() if q.get('ledger', {}).get('projection_inequalities', {}).get('broken')]
    bad += [(s, 'died', q['died']) for s, q in result['seeds'].items() if 'died' in q]
    bad += [(s, n, 'the look changed the fit') for s, q in result['seeds'].items() for n, v in q['truths'].items() if v.get('untouched_function_agrees') is False]
    print('truths %d, seeds through %d of %d, joint through %d of %d, %d s' % (len(names), sum(v['through'] for v in fits), 3 * len(names), sum(v['through'] for v in result['joint'].values()), len(names), result['seconds']))
    print('NOT THROUGH', bad)
    sys.exit(0 if len(fits) == 3 * len(names) and len(result['joint']) == len(names) and not bad else 1)
