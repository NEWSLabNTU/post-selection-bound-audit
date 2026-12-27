"""Research 11, CL1329 r2. Offline check of mtr_sink29 with synthetic numbers, PC only.
Same package assembly and the same synthetic report as run_parent_r2.py (its builder is nested
in main(), so the lines are repeated here). The origin and the store are stand-ins that keep the
call names of the reviewed WF main chain; file modes are not checked on this machine.
Opens no study file.
Usage: python -B run_sink_r1.py <T5 root> <output folder>
"""
import __future__
import hashlib, importlib, json, sys, types
from math import fsum
from pathlib import Path
from types import SimpleNamespace as NS

LOG = []


def check(name, ok, detail=''):
    LOG.append(('ok  ' if ok else 'FAIL') + ' ' + name + (' | ' + str(detail) if detail != '' else ''))


class Origin:
    def __init__(self, root, refuse=(), interrupt=()):
        root.mkdir()
        self.root, self.refuse, self.interrupt, self.bound = root, set(refuse), set(interrupt), []

    def verified_private_aggregate_root(self):
        return self.root

    def bind_aggregate_member(self, name, pin):
        if name in self.interrupt:
            raise KeyboardInterrupt()
        if name in self.refuse:
            return False
        assert hashlib.sha256((self.root / name).read_bytes()).hexdigest() == pin
        self.bound.append((name, pin))
        return True


class Store:
    def __init__(self, fail=()):
        self.fail, self.synced = set(fail), 0

    def put(self, path, data):
        if path.name in self.fail:
            raise OSError('stand-in write failure')
        with path.open('xb') as f:
            f.write(data)
        return hashlib.sha256(data).hexdigest()

    def sync(self, root):
        self.synced += 1

    def checked(self, path, pin):
        assert hashlib.sha256(path.read_bytes()).hexdigest() == pin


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
    import paper29, mtr_parent29 as parent, mtr_sink29 as seam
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

    def report(passers):        # as in run_parent_r2.py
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

    ticks = iter(range(1000, 2000))
    clock = lambda: next(ticks)
    N = seam.NAMES
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    exit_of = lambda o: json.loads((o.root / N['exit']).read_bytes())
    r = report(h.SEEDS)

    o, st = Origin(out / 'case1'), Store()
    rc, note, pins = seam.finish(NS(internal=r), dual.COLUMNS, paper29, parent, o, st, clock)
    e = exit_of(o)
    check('three passers: exit 0, bound in the order main, supplement, exit record',
          rc == 0 and [n for n, _ in o.bound] == [N['primary'], N['supplement'], N['exit']], (rc, note))
    check('main file bytes equal mtr_parent29.main_table of the same report',
          (o.root / N['primary']).read_bytes() == parent.main_table(r, tuple(dual.COLUMNS)).encode('utf-8'))
    check('exit record: status 0, pins equal the files on disk, passers listed, no second read',
          e['status'] == 0 and e['primary'] == sha(o.root / N['primary']) == pins['primary']
          and e['supplement'] == sha(o.root / N['supplement']) == pins['supplement']
          and e['passers'] == list(h.SEEDS) and e['second_read_requested'] is False
          and pins['exit'] == sha(o.root / N['exit']), e)
    check('exit record bytes are canonical (sorted keys, compact, one line feed)',
          (o.root / N['exit']).read_bytes() == seam.wire(e) and st.synced == 3, st.synced)
    try:
        seam.finish(NS(internal=r), dual.COLUMNS, paper29, parent, o, Store(), clock)
        check('a second call into a used folder is refused', False)
    except FileExistsError:
        check('a second call into a used folder is refused and the first files stay as they were',
              sha(o.root / N['primary']) == pins['primary'] and sha(o.root / N['exit']) == pins['exit']
              and len(o.bound) == 3)

    o = Origin(out / 'case2', refuse=[N['primary']])
    rc, note, pins = seam.finish(NS(internal=r), dual.COLUMNS, paper29, parent, o, Store(), clock)
    e = exit_of(o)
    check('origin does not bind the main table: exit 4, supplement not offered, exit record still bound',
          rc == parent.EXIT_MAIN_REFUSED and e['offered'] == ['primary'] and e['primary'] is None
          and [n for n, _ in o.bound] == [N['exit']] and not (o.root / N['supplement']).exists(), (rc, note))

    o = Origin(out / 'case3', refuse=[N['supplement']])
    rc, note, pins = seam.finish(NS(internal=r), dual.COLUMNS, paper29, parent, o, Store(), clock)
    e = exit_of(o)
    check('origin does not bind the supplement: exit 5, main stays bound',
          rc == parent.EXIT_SUPPLEMENT_ABSENT and e['primary'] == sha(o.root / N['primary'])
          and e['supplement'] is None and [n for n, _ in o.bound] == [N['primary'], N['exit']], (rc, note))

    broken = dict(r)
    broken['endpoint'] = dict(r['endpoint'], W2=None)
    o = Origin(out / 'case4')
    rc, note, pins = seam.finish(NS(internal=broken), dual.COLUMNS, paper29, parent, o, Store(), clock)
    e = exit_of(o)
    check('supplement cannot be built: exit 5, main bound, supplement never offered',
          rc == parent.EXIT_SUPPLEMENT_ABSENT and e['offered'] == ['primary']
          and [n for n, _ in o.bound] == [N['primary'], N['exit']], (rc, note))

    o = Origin(out / 'case5')
    rc, note, pins = seam.finish(NS(internal=report(())), dual.COLUMNS, paper29, parent, o, Store(), clock)
    e = exit_of(o)
    check('no passing seed: exit 3, no table written, exit record bound',
          rc == parent.EXIT_ARCHIVE_ONLY and e['offered'] == [] and e['passers'] == []
          and sorted(p.name for p in o.root.iterdir()) == [N['exit']], (rc, note))

    o = Origin(out / 'case6')
    rc, note, pins = seam.finish(NS(internal=r), dual.COLUMNS, paper29, parent, o, Store(fail=[N['primary']]), clock)
    e = exit_of(o)
    check('main table cannot be written: exit 6, nothing bound but the exit record',
          rc == seam.EXIT_FAILED and note == 'close raised OSError' and e['primary'] is None
          and [n for n, _ in o.bound] == [N['exit']], (rc, note))

    o = Origin(out / 'case7', interrupt=[N['supplement']])
    try:
        seam.finish(NS(internal=r), dual.COLUMNS, paper29, parent, o, Store(), clock)
        check('interrupt while binding the supplement is passed on', False)
    except KeyboardInterrupt:
        e = exit_of(o)
        check('interrupt while binding the supplement: exit record written first (6), main stays bound, interrupt passed on',
              e['status'] == seam.EXIT_FAILED and e['primary'] == sha(o.root / N['primary']) and e['supplement'] is None
              and [n for n, _ in o.bound] == [N['primary'], N['exit']], e['note'])

    o = Origin(out / 'case8')
    sink = seam.Sink(o, Store())
    sink.receive_primary_once('a\n')
    try:
        sink.receive_primary_once('a\n')
        check('the same table offered twice is refused', False)
    except ValueError as x:
        check('the same table offered twice is refused', str(x) == 'offered twice', x)

    bad = sum(1 for l in LOG if l.startswith('FAIL'))
    LOG.append('checks=%d failed=%d' % (len(LOG), bad))
    (out / 'SINK_CHECKS.txt').open('x', encoding='utf-8', newline='\n').write('\n'.join(LOG) + '\n')
    print('\n'.join(LOG))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
