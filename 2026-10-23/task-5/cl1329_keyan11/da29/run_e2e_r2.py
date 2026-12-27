"""Research 11, CL1329. One offline run-through, synthetic numbers only, PC only.
From the candidate input (aligned rows with the original execution flag and the
same-window W2 pair) through seed merging to the final table text, for the DenseTNT T1
line and the MTR formal-F line. Uses the original gain20, tables21, paper23,
paper_routes23, paper24, t1_receiver24 and fitted24 unchanged. Opens no study file.
Usage: python -B run_e2e_r2.py <T5 root> <output folder>
Supersedes run_e2e.py. One harness change: the PC interpreter is 3.9 and the pinned
analysis_core.py line 47 evaluates an annotation that needs 3.10, so that one module
is loaded from its unchanged bytes with postponed annotations. Checks are the same.
"""
import __future__
import hashlib, importlib, shutil, sys, types
from math import fsum
from pathlib import Path
from types import SimpleNamespace as NS

SEEDS = (20261006, 20261007, 20261008)
# kind, x = S against C, y = N6 against C, in mm. E empty menu (both arms fall back to C),
# M non-empty menu and S abstains, X S executes, Z S executes with zero gain.
DATA = {
    20261006: [('E', 0, 0), ('E', 0, 0), ('M', 0, 2.0), ('M', 0, -1.0), ('X', 5.0, 1.0),
               ('X', -2.0, 0.5), ('X', 3.0, -1.0), ('Z', 0, 0), ('M', 0, 0.5), ('X', 1.5, 0.25)],
    20261007: [('E', 0, 0), ('E', 0, 0), ('M', 0, -6.0), ('M', 0, -3.0), ('X', 1.0, 2.5),
               ('X', -1.0, 0.5), ('X', 0.5, 1.0), ('Z', 0, 0), ('M', 0, -1.0), ('X', 2.0, 2.25)],
    20261008: [('E', 0, 0), ('E', 0, 0), ('M', 0, 1.0), ('M', 0, -2.0), ('M', 0, 0.5),
               ('M', 0, -0.25), ('M', 0, 0.0), ('M', 0, 0.75), ('M', 0, -1.5), ('M', 0, 0.5)],
}
EXPECT = {20261006: (0.525, 0.675, 5), 20261007: (0.625, -0.375, 5), 20261008: (0.1, 0.0, 0)}
ORDER = ('B', 'W3', 'B_minus_W3', 'W4', 'N6_S0', 'W2', 'W1', 'S_S0')
LOG = []


def check(name, ok, detail=''):
    LOG.append(('ok  ' if ok else 'FAIL') + ' ' + name + (' | ' + str(detail) if detail != '' else ''))
    return ok


def sha(b):
    return hashlib.sha256(b).hexdigest()


def plain(s, flag):
    """Independent recomputation straight from DATA, ordinary sums."""
    rows = DATA[s]
    return sum((x - y) for k, x, y in rows if flag(k)) / len(rows)


def t1_inputs(model, gates, drop=None, disagree=None):
    products, per = [], {}
    for s in SEEDS:
        scenes = []
        for i, (kind, x, y) in enumerate(DATA[s]):
            on = kind in 'XZ'
            cell = dict(C_eval=100.0, N6=100.0 + y, S=100.0 + x, W4=float(y), W2=float(x) - float(y),
                        W1=float(x), W3=None, S_action=['R', i, 1] if on else None,
                        S_abstain=not on, other_totals={})
            if drop == s:
                del cell['S_abstain']
            if disagree == s and on:
                cell['S_action'] = None
            scenes.append({'id': 'w%02d' % i, 'index': i, 'fold': i % 5, 'F0-29': cell})
        n = len(scenes)
        products.append(dict(seed=s, scope='T1', model=model, gate={'pass': gates[s]},
                             census=[['w%02d' % i, True] for i in range(n)], scenes=scenes))
        per[str(s)] = {'views': {'F0-29': {k: {'point': fsum(c['F0-29'][k] for c in scenes) / n}
                                           for k in ('W1', 'W4', 'W2')}}}
    return products, dict(model=model, passing=[s for s in SEEDS if gates[s]], per_seed=per)


def t1_rows(model, j):
    ok = tuple(j['passing'])
    keys = [('seed', (s,)) for s in ok] + ([('joint', ok)] if len(ok) > 1 else [])
    rows = []
    for kind, members in keys:
        for f in ORDER:
            v = 0.0
            if f in ('W1', 'W4', 'W2'):
                v = fsum(j['per_seed'][str(s)]['views']['F0-29'][f]['point'] for s in members) / len(members)
            rows.append((model, None, 'F0-29', 'mm', kind, members, None, f, v))
    return tuple(rows)


class Registrar:
    """Stand-in for the authenticated T1 registrar. Records what it is handed."""
    def __init__(self):
        self.primary = self.text = None

    def verify_later_t1(self, approval, reading):
        return True

    def receive_primary_once(self, pin, passing, styled):
        assert self.primary is None
        self.primary = styled
        return True

    def receive_supplement_once(self, pin, text):
        assert self.text is None
        self.text = text
        return True


def table(text):
    lines = [l.split('\t') for l in text.splitlines()]
    return lines[0], lines[1:]


def first18(text):
    return ['\t'.join(l.split('\t')[:18]) for l in text.splitlines()]


def run_t1(out):
    import tables21, tables29, t1_receiver24, t1_receiver29, paper23, paper24, paper29
    pin = 'ab' * 32
    reading = dict(scope='T1', model='DenseTNT', B5=t1_receiver24.B5, B4=t1_receiver24.CLOSE,
                   activation=t1_receiver24.ACTIVE, B1_closes=t1_receiver24.FAMILY,
                   ruling='synthetic', configuration=pin)
    approval = dict(ruling='synthetic', accepted_K6='cd' * 32, T1_private='ef' * 32)

    def chain(products, j):
        ref = tables21.t1(products, j, 1e-9)
        side = tables29.t1(products, j, 1e-9)
        rows = t1_rows('DenseTNT', j)
        ok = tuple(j['passing'])
        a, b = Registrar(), Registrar()
        assert t1_receiver24.receiver(reading, approval, a)('T1', pin, 'DenseTNT', ok, rows, ref) is True
        assert t1_receiver29.receiver(reading, approval, b)('T1', pin, 'DenseTNT', ok, rows, side) is True
        return ref, side, a.text, b.text

    full = {s: True for s in SEEDS}
    ref, side, base_text, text = chain(*t1_inputs('DenseTNT', full))
    (out / 'E2E_T1.tsv').open('x', encoding='utf-8', newline='').write(text)
    check('T1 original supplement tuples unchanged',
          all(side[k] == ref[k] for k in ref) and set(side) - set(ref) == {'executed_mm', 'executed_status'})
    check('T1 original 18 columns identical to the t1_receiver24 text', first18(text) == base_text.splitlines())
    head, body = table(text)
    check('T1 header', tuple(head) == paper23.HEAD + paper24.EXTRA + paper29.SIGNED, len(head))
    check('T1 row keys', [r[2] for r in body] == [str(s) for s in SEEDS] + ['mean'])
    col = {n: i for i, n in enumerate(head)}
    for r, s in zip(body, SEEDS):
        w2, on, off, n_a = (float(r[col[k]]) for k in ('W2_mm', 'D_A_mm', 'D_off_mm', 'N_A_vs_C_mm'))
        e_w2, e_on, e_act = EXPECT[s]
        check('T1 %d D_A equals plain recomputation' % s,
              abs(on - plain(s, lambda k: k in 'XZ')) < 1e-12 and abs(on - e_on) < 1e-12, on)
        check('T1 %d W2 and D_off' % s, abs(w2 - e_w2) < 1e-12 and abs(on + off - w2) < 1e-12, (w2, off))
        check('T1 %d N_A against C equals N6 gain inside executed windows' % s,
              abs(n_a - sum(y for k, x, y in DATA[s] if k in 'XZ') / len(DATA[s])) < 1e-12, n_a)
        check('T1 %d executed count' % s, int(r[col['S_acted']]) == e_act and r[col['windows']] == '10')
        check('T1 %d status' % s, r[col['D_A_status']] == 'same_read')
    s6, s7, s8, mean = body
    check('negative contribution kept: seed 07 W2 > 0 with D_A < 0',
          float(s7[col['W2_mm']]) > 0 > float(s7[col['D_A_mm']]), s7[col['D_A_mm']])
    check('all abstain gives exactly 0', s8[col['D_A_mm']] == '0.0' and s8[col['S_acted']] == '0')
    menu = plain(20261006, lambda k: k != 'E')
    check('acted differs from menu only: a non-empty-menu flag would give W2 instead',
          abs(menu - EXPECT[20261006][0]) < 1e-12 and abs(menu - float(s6[col['D_A_mm']])) > 0.1, menu)
    check('zero-gain replacement counts as executed', int(s6[col['S_acted']]) == 5
          and sum(1 for k, x, y in DATA[20261006] if k == 'X') == 4)
    for k in ('D_A_mm', 'D_off_mm', 'N_A_vs_C_mm'):
        check('T1 mean row %s is the equal-seed mean' % k,
              abs(float(mean[col[k]]) - fsum(float(r[col[k]]) for r in body[:3]) / 3) < 1e-12, mean[col[k]])
    check('T1 mean row counts', mean[col['S_acted']] == '10' and mean[col['windows']] == '30')

    # Missing flag in one seed: that seed and the mean stay empty, the rest is untouched.
    ref, side, base_text, text = chain(*t1_inputs('DenseTNT', full, drop=20261007))
    head, body = table(text)
    check('missing flag: 18 original columns unchanged', first18(text) == base_text.splitlines())
    check('missing flag: seed 07 and mean empty with reason',
          all(body[i][col['D_A_mm']] == '' and body[i][col['D_A_status']] == 'absent:execution flag' for i in (1, 3)))
    check('missing flag: seeds 06 and 08 keep their values',
          body[0][col['D_A_mm']] == s6[col['D_A_mm']] and body[2][col['D_A_mm']] == '0.0')

    # Flag and action disagree: this field is emptied, the original table still arrives.
    ref, side, base_text, text = chain(*t1_inputs('DenseTNT', full, disagree=20261006))
    head, body = table(text)
    check('flag/action conflict: field emptied with reason',
          side['executed_mm'] is None and side['executed_status'] == 'absent:flag and action disagree')
    check('flag/action conflict: original table intact, signed cells empty',
          first18(text) == base_text.splitlines() and all(r[col['D_A_mm']] == '' for r in body))

    # One seed fails its gate: rows for the passing seeds and their mean only.
    gates = {20261006: True, 20261007: True, 20261008: False}
    ref, side, base_text, text = chain(*t1_inputs('DenseTNT', gates))
    head, body = table(text)
    check('gate fail: rows 06, 07, mean', [r[2] for r in body] == ['20261006', '20261007', 'mean'])
    check('gate fail: mean of two', abs(float(body[2][col['D_A_mm']]) - 0.15) < 1e-12, body[2][col['D_A_mm']])

    # NDPNet uses the same T1 call. Side and final join only.
    products, j = t1_inputs('NDPNet', full)
    side = tables29.t1(products, j, 1e-9)
    text = paper29.safe(paper24.tabulate(paper23.tsv(paper23.from_side('NDPNet', side))), 'NDPNet', side)
    head, body = table(text)
    check('NDPNet same call', [r[0] for r in body] == ['NDPNet'] * 4
          and abs(float(body[1][col['D_A_mm']]) + 0.375) < 1e-12)


def package(root, cand, out):
    base = root / 'cl829_mtr_formal_training_entry' / 'exec'
    pins = [l.split('\t') for l in (base / 'cl1327_mt' / 'OVERLAY.tsv').read_text('utf-8').splitlines()]
    pkg = out / 'fit29'
    pkg.mkdir()
    for pin, name in pins:
        src = base / ('cl1327_mt' if name in ('main.py', 'three.py') else 'cl1324_mt/fitted') / name
        raw = src.read_bytes()
        assert sha(raw) == pin, name
        (pkg / name).write_bytes(raw)
    for name in ('main.py', 'three.py', 'executed29.py'):
        shutil.copyfile(cand / 'mtr' / name, pkg / name)
    return len(pins)


def run_mtr(root, cand, out):
    import numpy as np
    import paper23, paper24, paper29
    n_pins = package(root, cand, out)
    check('MTR package: every OVERLAY entry matched its pin before the three candidate files went in', True, n_pins)
    sys.path.insert(0, str(out))
    if sys.version_info < (3, 10):
        pkg = importlib.import_module('fit29')
        path = out / 'fit29' / 'analysis_core.py'
        mod = types.ModuleType('fit29.analysis_core')
        mod.__file__, mod.__package__ = str(path), 'fit29'
        sys.modules[mod.__name__] = mod
        exec(compile(path.read_bytes(), str(path), 'exec',
                     flags=__future__.annotations.compiler_flag, dont_inherit=True), vars(mod))
        pkg.analysis_core = mod
        check('harness only: analysis_core loaded from unchanged bytes with postponed annotations',
              True, 'interpreter %d.%d' % sys.version_info[:2])
    main = importlib.import_module('fit29.main')
    three = importlib.import_module('fit29.three')
    fitted24 = importlib.import_module('fit29.fitted24')
    src = (out / 'fit29' / 'three.py').read_text('utf-8')
    check('three.py takes the scalar before the per-seed object is dropped',
          0 < src.index('executed[s]=z.executed29') < src.index('del z'))
    ids = ['w%02d' % i for i in range(10)]

    def seed_z(s, bend=None):
        x = np.array([float(r[1]) for r in DATA[s]])
        y = np.array([float(r[2]) for r in DATA[s]])
        on = np.array([r[0] in 'XZ' for r in DATA[s]])
        second = (x - y).copy()
        if bend is not None:
            second[bend] += 1e-3
        return NS(W1=x, W4=y, W2=x - y, gate={'pass': True}, duals=(None, None, 1e-9),
                  fit=NS(acted={'S|F0': on}), independent={'W2': second})

    def chain(zs, counts):
        cells = {s: main.executed_share(zs[s], counts[s], 1e-9) for s in SEEDS}
        point = lambda k, s: float(fsum(getattr(zs[s], k)) / 10)
        report = dict(passers=SEEDS, endpoint={k: dict(
            per={s: (point(k, s), None, None) for s in SEEDS},
            joint=(fsum(point(k, s) for s in SEEDS) / 3, None, None)) for k in ('W1', 'W4', 'W2')})
        report['gain24'] = fitted24.after_joint(zs, report, ids)
        ref = dict(report['gain24'])
        report['gain24'] = three.attach_executed(report, zs, cells)
        w2 = {(s,): report['endpoint']['W2']['per'][s][0] for s in SEEDS}
        w2[SEEDS] = report['endpoint']['W2']['joint'][0]
        return ref, report['gain24'], paper24.mtr_f(w2, ref), paper29.mtr_f(w2, report['gain24'])

    counts = {s: EXPECT[s][2] for s in SEEDS}
    ref, side, base_text, text = chain({s: seed_z(s) for s in SEEDS}, counts)
    (out / 'E2E_MTR.tsv').open('x', encoding='utf-8', newline='').write(text)
    check('MTR original supplement keys unchanged',
          all(side[k] == ref[k] for k in ref) and set(side) - set(ref) == {'executed_mm', 'executed_status'})
    check('MTR original 18 columns identical to the paper24.mtr_f text', first18(text) == base_text.splitlines())
    head, body = table(text)
    col = {n: i for i, n in enumerate(head)}
    check('MTR header and rows', tuple(head) == paper23.HEAD + paper24.EXTRA + paper29.SIGNED
          and [r[2] for r in body] == [str(s) for s in SEEDS] + ['mean'] and body[0][0] == 'MTR')
    for r, s in zip(body, SEEDS):
        on, off, w2 = (float(r[col[k]]) for k in ('D_A_mm', 'D_off_mm', 'W2_mm'))
        check('MTR %d D_A, complement and count' % s,
              abs(on - EXPECT[s][1]) < 1e-12 and abs(on + off - w2) < 1e-12
              and int(r[col['S_acted']]) == EXPECT[s][2] and r[col['D_A_status']] == 'same_read', (on, off))
    check('MTR negative kept and mean', float(body[1][col['D_A_mm']]) < 0
          and abs(float(body[3][col['D_A_mm']]) - 0.1) < 1e-12, body[3][col['D_A_mm']])

    # Independent W2 vector disagrees inside an executed window: field emptied for that seed.
    zs = {s: seed_z(s, bend=4 if s == 20261006 else None) for s in SEEDS}
    ref, side, base_text, text = chain(zs, counts)
    head, body = table(text)
    check('MTR independent recomputation mismatch empties seed and mean only',
          side['executed_status'] == 'absent:independent recomputation'
          and body[0][col['D_A_mm']] == '' and body[3][col['D_A_mm']] == ''
          and abs(float(body[1][col['D_A_mm']]) + 0.375) < 1e-12 and first18(text) == base_text.splitlines(),
          side['executed_status'])

    # Execution count differs from the count the reader already keeps.
    bad = dict(counts)
    bad[20261007] = 4
    ref, side, base_text, text = chain({s: seed_z(s) for s in SEEDS}, bad)
    check('MTR old execution count is reused as a cross-check',
          side['executed_status'] == 'absent:execution count' and first18(text) == base_text.splitlines())


def main(root, out):
    root, out = Path(root), Path(out)
    here = Path(__file__).resolve().parent
    out.mkdir(parents=True)
    for rel in ('cl1321_keyan10/candidate/t1', 'cl1320_keyan10/supplement', 'cl1323_keyan10',
                'cl1324_keyan10', 'cl1324_keyan10/dense'):
        sys.path.insert(0, str(root / rel))
    sys.path.insert(0, str(here))
    for name, step in (('T1', lambda: run_t1(out)), ('MTR', lambda: run_mtr(root, here / 'cand', out))):
        try:
            step()
        except Exception as e:
            check(name + ' run-through completed', False, type(e).__name__ + ': ' + str(e))
    bad = sum(1 for l in LOG if l.startswith('FAIL'))
    LOG.append('checks=%d failed=%d' % (len(LOG), bad))
    (out / 'E2E_CHECKS.txt').open('x', encoding='utf-8', newline='\n').write('\n'.join(LOG) + '\n')
    print('\n'.join(LOG))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
