"""Research 11, CL1329 r2. Offline check of mtr_parent29 with synthetic numbers, PC only.
Reuses run_e2e_r3 for the package assembly and the synthetic windows. The supplement
side goes through the real fitted24.after_joint, three.attach_executed and paper29.mtr_f.
The eight-column dual-baseline block is hand-made here, because dual.one needs the real
per-seed object. Opens no study file.
Supersedes run_parent_r1.py, whose one failing case was a wrong expectation of the harness.
Usage: python -B run_parent_r2.py <T5 root> <output folder>
"""
import __future__
import importlib, sys, types
from math import fsum
from pathlib import Path
from types import SimpleNamespace as NS

LOG = []


def check(name, ok, detail=''):
    LOG.append(('ok  ' if ok else 'FAIL') + ' ' + name + (' | ' + str(detail) if detail != '' else ''))


class Sink:
    def __init__(self, primary=True, supplement=True):
        self.order, self.answers = [], dict(primary=primary, supplement=supplement)
        self.main = self.supp = None

    def receive_primary_once(self, text):
        assert self.main is None
        self.main = text
        self.order.append('primary')
        return self.answers['primary']

    def receive_supplement_once(self, text):
        assert self.supp is None
        self.supp = text
        self.order.append('supplement')
        return self.answers['supplement']


def main(root, out):
    root, out = Path(root), Path(out)
    here = Path(__file__).resolve().parent
    out.mkdir(parents=True)
    for rel in ('cl1321_keyan10/candidate/t1', 'cl1320_keyan10/supplement', 'cl1323_keyan10',
                'cl1324_keyan10', 'cl1324_keyan10/dense'):
        sys.path.insert(0, str(root / rel))
    sys.path.insert(0, str(here))
    import numpy as np
    import run_e2e_r3 as h
    import paper29, paper24, mtr_parent29 as parent
    h.package(root, here / 'cand', out)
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
    main29 = importlib.import_module('fit29.main')
    three = importlib.import_module('fit29.three')
    fitted24 = importlib.import_module('fit29.fitted24')
    dual = importlib.import_module('fit29.dual')
    ids = ['w%02d' % i for i in range(10)]

    def report(passers):
        only, cells = {}, {}
        for s in h.SEEDS:
            x = np.array([float(r[1]) for r in h.DATA[s]])
            y = np.array([float(r[2]) for r in h.DATA[s]])
            on = np.array([r[0] in 'XZ' for r in h.DATA[s]])
            z = NS(W1=x, W4=y, W2=x - y, gate={'pass': s in passers}, duals=(None, None, 1e-9),
                   fit=NS(acted={'S|F0': on}, s_choice=np.where(on, 3, -1).astype(np.int64)),
                   independent={'W1': x.copy(), 'W4': y.copy(), 'W2': x - y})
            only[s] = z
            if s in passers:
                rows = [NS(L=0 if r[0] == 'E' else 2) for r in h.DATA[s]]
                cells[s] = main29.executed_share(z, rows, int(on.sum()), 1e-9)
        point = lambda k, s: float(fsum(getattr(only[s], k)) / 10)
        joint = lambda k: fsum(point(k, s) for s in passers) / len(passers) if len(passers) >= 2 else None
        r = dict(passers=tuple(passers), Delta=0.5 if len(passers) >= 2 else None, m=0.4 if passers else None,
                 endpoint={k: dict(per={s: (point(k, s), point(k, s) - 1, point(k, s) + 1) for s in passers},
                                   joint=None if joint(k) is None else (joint(k), joint(k) - 1, joint(k) + 1),
                                   state='B' if len(passers) >= 2 else None) for k in ('W1', 'W4', 'W2')})
        r['endpoint']['W3'] = None
        cell = lambda i, s: (float(i) + s % 10, float(i) - 1, float(i) + 20)
        r['decomposition'] = dict(per={s: {n: cell(i, s) for i, n in enumerate(dual.COLUMNS)} for s in passers},
                                  joint={n: cell(i, 0) for i, n in enumerate(dual.COLUMNS)} if len(passers) >= 2 else None)
        if passers:
            r['gain24'] = fitted24.after_joint(only, r, ids)
            r['gain24'] = three.attach_executed(r, only, cells)
        return r

    r = report(h.SEEDS)
    sink = Sink()
    rc, note = parent.close(NS(internal=r), dual.COLUMNS, paper29, sink)
    check('three passers: exit 0, main handed over before the supplement, once each',
          rc == parent.EXIT_DONE and sink.order == ['primary', 'supplement'], (rc, note))
    head, *body = [l.split('\t') for l in sink.main.splitlines()]
    check('main table: 3 + 8 x 3 + 6 columns, rows 06, 07, 08, joint',
          len(head) == 33 and [b[1] for b in body] == [str(s) for s in h.SEEDS] + ['joint'], len(head))
    check('main table keeps all eight registered columns in the registered order',
          tuple(head[3:27:3]) == tuple(n + '_mm' for n in dual.COLUMNS), head[3:27:3])
    check('main table cells equal the decomposition block, nothing recomputed',
          all(float(body[j][3 + 3 * i + k]) == r['decomposition']['per'][s][n][k]
              for j, s in enumerate(h.SEEDS) for i, n in enumerate(dual.COLUMNS) for k in range(3))
          and all(float(body[3][3 + 3 * i + k]) == r['decomposition']['joint'][n][k]
                  for i, n in enumerate(dual.COLUMNS) for k in range(3)))
    check('main table: grades on the joint row only, W3 left empty when the endpoint is absent',
          body[3][27:31] == ['B', 'B', 'B', ''] and body[0][27:33] == [''] * 6 and body[3][31:] == ['0.5', '0.4'],
          body[3][27:])
    check('supplement equals paper29.mtr_f of the same report and carries the added columns',
          sink.supp.splitlines()[0].split('\t')[-len(paper29.SIGNED):] == list(paper29.SIGNED)
          and ['\t'.join(l.split('\t')[:18]) for l in sink.supp.splitlines()]
          == paper24.mtr_f({**{(s,): r['endpoint']['W2']['per'][s][0] for s in h.SEEDS},
                            h.SEEDS: r['endpoint']['W2']['joint'][0]},
                           {k: v for k, v in r['gain24'].items() if not k.startswith('executed')}).splitlines())

    # r2 of this harness: r1 expected exit 5 when gain24 is None. The original paper24 and
    # paper_routes23 accept a missing supplement and leave those cells empty, so that case
    # ends with exit 0. The expectation was wrong, the candidate is unchanged. Both cases follow.
    sink = Sink()
    broken = dict(r)
    broken['gain24'] = None
    rc, note = parent.close(NS(internal=broken), dual.COLUMNS, paper29, sink)
    cells = [l.split('\t') for l in sink.supp.splitlines()]
    col = {n: i for i, n in enumerate(cells[0])}
    check('gain24 absent: exit 0, W2 kept, supplementary cells empty with a reason, never zero',
          rc == parent.EXIT_DONE and all(c[col['W2_mm']] != '' and c[col['net_improve_mm']] == ''
                                         and c[col['D_A_mm']] == '' and c[col['T_off_mm']] == ''
                                         and c[col['D_A_status']].startswith('absent:') for c in cells[1:]),
          (rc, cells[1][col['D_A_status']]))
    sink = Sink()
    broken = dict(r)
    broken['endpoint'] = dict(r['endpoint'], W2=None)
    rc, note = parent.close(NS(internal=broken), dual.COLUMNS, paper29, sink)
    check('supplement cannot be built: main table still delivered, exit 5, no second hand-over',
          rc == parent.EXIT_SUPPLEMENT_ABSENT and sink.order == ['primary'] and sink.main is not None, (rc, note))
    sink = Sink(supplement=False)
    rc, note = parent.close(NS(internal=r), dual.COLUMNS, paper29, sink)
    check('supplement refused by the receiver: main table stays delivered, exit 5',
          rc == parent.EXIT_SUPPLEMENT_ABSENT and sink.order == ['primary', 'supplement'], (rc, note))
    sink = Sink(primary=False)
    rc, note = parent.close(NS(internal=r), dual.COLUMNS, paper29, sink)
    check('main table refused: exit 4 and the supplement is not offered',
          rc == parent.EXIT_MAIN_REFUSED and sink.order == ['primary'], (rc, note))
    sink = Sink()
    rc, note = parent.close(NS(internal=report(())), dual.COLUMNS, paper29, sink)
    check('no passing seed: exit 3, nothing handed over', rc == parent.EXIT_ARCHIVE_ONLY and sink.order == [], (rc, note))
    two = report(h.SEEDS[:2])
    sink = Sink()
    rc, note = parent.close(NS(internal=two), dual.COLUMNS, paper29, sink)
    check('two passers: rows 06, 07, joint in both tables',
          rc == 0 and [l.split('\t')[1] for l in sink.main.splitlines()[1:]] == ['20261006', '20261007', 'joint']
          and [l.split('\t')[2] for l in sink.supp.splitlines()[1:]] == ['20261006', '20261007', 'mean'], (rc, note))
    one = report(h.SEEDS[:1])
    sink = Sink()
    rc, note = parent.close(NS(internal=one), dual.COLUMNS, paper29, sink)
    check('one passer: one seed row, no joint row, no grade',
          sink.order[:1] == ['primary'] and [l.split('\t')[1] for l in sink.main.splitlines()[1:]] == ['20261006'], (rc, note))
    try:
        parent.main_table(r, dual.COLUMNS[:7])
        check('seven columns are refused', False)
    except ValueError as e:
        check('seven columns are refused', str(e) == 'eight registered columns', e)

    bad = sum(1 for l in LOG if l.startswith('FAIL'))
    LOG.append('checks=%d failed=%d' % (len(LOG), bad))
    (out / 'PARENT_CHECKS.txt').open('x', encoding='utf-8', newline='\n').write('\n'.join(LOG) + '\n')
    (out / 'PARENT_MAIN.tsv').open('x', encoding='utf-8', newline='').write(Sink.__name__ and parent.main_table(r, dual.COLUMNS))
    print('\n'.join(LOG))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
