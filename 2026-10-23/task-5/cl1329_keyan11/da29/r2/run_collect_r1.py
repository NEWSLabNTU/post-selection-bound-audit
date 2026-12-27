"""Research 11, CL1329 r3. Offline check, synthetic numbers, PC only. Opens no study file.

Question (mainline ruling of 12-19, item 4.3): when the certificate arm C fails inside
three.collect, is the formal F result still returned, recorded and never read again?

What is real here: the control flow of three.collect (candidate three.py and its r3 variant),
three.one with its stream wrapper, three.compact, dual.one, joint.summarize, dual.summarize,
fitted24.after_joint, attach_executed, mtr_parent29.close and the seam mtr_sink29_r2.
What is a stand-in (the real ones need the server tree and real streams): main.summarize_one
(reads its whole stream, returns a consistent synthetic seed product), main.frozen_C (checks the
order as the real one does first, then reads its whole stream), independent.compare_indices.

The r3 variant of three.py is derived here from the candidate by three exact replacements and
written to <output folder>/three_r3.py.
Usage: python -B run_collect_r1.py <T5 root> <output folder (new)>
"""
import __future__
import hashlib, importlib, json, sys, types
from pathlib import Path
from types import SimpleNamespace as NS

LOG = []


def check(name, ok, detail=''):
    LOG.append(('ok  ' if ok else 'FAIL') + ' ' + name + (' | ' + str(detail) if detail != '' else ''))


def once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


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
    import run_sink_r1 as base
    import paper29, mtr_parent29 as parent, mtr_sink29_r2 as seam
    h.package(root, here / 'cand', out)
    raw = (here / 'cand' / 'mtr' / 'three.py').read_bytes()
    old_sha = hashlib.sha256(raw).hexdigest()
    check('packaged fit29/three.py is the candidate three.py',
          (out / 'fit29' / 'three.py').read_bytes() == raw, old_sha)
    t = raw.decode('utf-8')
    t = once(t, "products={};err={};sens={};gates={};native27={};executed={}\n",
             "products={};err={};sens={};gates={};native27={};executed={};c_failed={}\n")
    t = once(t,
             "            c=certificate[s]\n"
             "            check(c.seed==s)\n"
             "            # Frozen F actions and correction only. No fit on C.\n"
             "            sens[s]=core.frozen_C(z,ids,c.ordered,c.stream)\n",
             "            # Frozen F actions and correction only. No fit on C.\n"
             "            # CL1329 r3. A certificate-side failure never blocks the formal receipt:\n"
             "            # it is kept as a separate status and the C stream is not offered again.\n"
             "            try:\n"
             "                c=certificate[s]\n"
             "                check(c.seed==s)\n"
             "                sens[s]=core.frozen_C(z,ids,c.ordered,c.stream)\n"
             "            except Exception as e:\n"
             "                c_failed[s]=type(e).__name__\n")
    t = once(t, "    return NS(internal=report,threshold=threshold,gates=gates,frozen_C=sens)\n",
             "    return NS(internal=report,threshold=threshold,gates=gates,frozen_C=sens,certificate_failed=c_failed)\n")
    compile(t, 'three_r3.py', 'exec')
    for p in (out / 'three_r3.py', out / 'fit29' / 'three_r3.py'):
        with p.open('x', encoding='utf-8', newline='\n') as f:
            f.write(t)
    LOG.append('three.py candidate %s -> three_r3.py %s' % (old_sha, hashlib.sha256((out / 'three_r3.py').read_bytes()).hexdigest()))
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
    three_old = importlib.import_module('fit29.three')
    three_new = importlib.import_module('fit29.three_r3')
    dual = importlib.import_module('fit29.dual')
    S = tuple(h.SEEDS)
    n = 10
    ids = ['w%02d' % i for i in range(n)]
    READ = {}

    def seed_z(s):
        x = np.array([float(r[1]) for r in h.DATA[s]])
        y = np.array([float(r[2]) for r in h.DATA[s]])
        on = np.array([r[0] in 'XZ' for r in h.DATA[s]])
        g = np.random.default_rng(s)
        b, ext = g.normal(20., 3., n), g.normal(.5, .2, n)
        cells = {(m, p): np.abs(g.normal(1., .2, n)) + .1 for m in ('swap', 'native') for p in ('true', 'sign', 'rot', 'donor')}
        z = NS(W1=x, W4=y, W2=x - y, W3=ext, gate={'pass': True}, stats={'synthetic': s},
               fit=NS(acted={'S|F0': on, 'N6|F0': on}, s_choice=np.where(on, 3, -1).astype(np.int64),
                      baseline=b, external=ext, totals={'N6|F0': b + y, 'S|F0': b + x}),
               independent={'C': b.copy(), 'W3': ext.copy(), 'W1': x.copy(), 'W4': y.copy(), 'W2': x - y},
               placebo=(cells, ()), native27={'windows': n})
        rows = [NS(L=0 if r[0] == 'E' else 2) for r in h.DATA[s]]
        z.executed29 = main29.executed_share(z, rows, int(on.sum()), 1e-9)
        return z

    def summarize_one(model, seed, ordered, superset, observations, cuts, train, draws, independent_inputs, tolerances):
        rows = list(observations)                  # the whole F stream of the seed, once
        assert len(rows) == len(ordered)
        return seed_z(seed)

    def frozen_C(reference, ordered_f, ordered_c, certificate):
        main29.native.need(tuple(ordered_f) == tuple(ordered_c))    # the first check of the real one
        rows = list(certificate)
        return np.zeros((len(rows), 2))

    main29.summarize_one, main29.frozen_C = summarize_one, frozen_C
    main29.independent.compare_indices = lambda draws, count: None
    M = np.random.default_rng(1329).integers(0, n, (20000, n)).astype(np.int64)

    def f_stream(s):
        for i in range(n):
            READ['F', s] = READ.get(('F', s), 0) + 1
            path = np.zeros((1, 64, 30, 2))
            path[0, 0, :, 0] = 0.01 * (i + 1)
            yield NS(sid=ids[i]), dict(traj=path, top1=np.array([0], np.int16)), np.zeros((30, 2)), None, None

    def c_stream(s, stop=None, interrupt=False):
        for i in range(n):
            if stop is not None and i == stop:
                raise KeyboardInterrupt() if interrupt else RuntimeError('stand-in certificate stream failure')
            READ['C', s] = READ.get(('C', s), 0) + 1
            yield NS(sid=ids[i]), None

    def run(three, wrong_order=None, stop=None, interrupt=False):
        READ.clear()
        views = {s: NS(seed=s, model='MTR', cuts=None, table=(1, 2), stream=f_stream(s), independent=None,
                       tolerance=(1e-9,)) for s in S}
        cert = {s: NS(seed=s, ordered=ids[::-1] if s == wrong_order else ids,
                      stream=c_stream(s, 3 if s == stop else None, interrupt)) for s in S}
        return three.collect(main29, 'MTR', ids, list(range(n)), views, M, certificate=cert)

    counts = lambda: {'%s %d' % k: v for k, v in sorted(READ.items())}
    table = lambda r: parent.main_table(r.internal, tuple(dual.COLUMNS)).encode('utf-8')

    # 1. the candidate as it is: C of the second seed fails inside collect
    try:
        run(three_old, wrong_order=S[1])
        check('candidate three.py, C of seed 2 refused: collect returns nothing', False)
    except ValueError as e:
        check('candidate three.py, C of seed 2 refused: collect raises, F result is not returned, the third seed is never read',
              READ.get(('F', S[0])) == n and READ.get(('F', S[1])) == n and ('F', S[2]) not in READ, (str(e), counts()))

    # 2. the r3 variant, same failure
    r2 = run(three_new, wrong_order=S[1])
    check('r3, C of seed 2 refused: collect returns the F report with all three seeds passing',
          tuple(r2.internal['passers']) == S and r2.certificate_failed == {S[1]: 'ValueError'}
          and sorted(r2.frozen_C) == [S[0], S[2]], r2.certificate_failed)
    check('r3, C of seed 2 refused: every F stream read once in full, the refused C stream not read at all',
          all(READ.get(('F', s)) == n for s in S) and ('C', S[1]) not in READ
          and READ.get(('C', S[0])) == READ.get(('C', S[2])) == n, counts())

    # 3. the r3 variant, C stream of the first seed breaks after three rows
    r3 = run(three_new, stop=S[0])
    check('r3, C stream of seed 1 breaks after 3 rows: F report returned, C marked failed, 3 rows of that C stream read and no more',
          tuple(r3.internal['passers']) == S and r3.certificate_failed == {S[0]: 'RuntimeError'}
          and READ.get(('C', S[0])) == 3 and all(READ.get(('F', s)) == n for s in S), counts())

    # 4. the r3 variant, no failure
    r4 = run(three_new)
    check('r3, no failure: no C marked failed, three C results', r4.certificate_failed == {} and sorted(r4.frozen_C) == list(S))
    check('the F main table is the same bytes with C complete, C refused and C broken',
          table(r4) == table(r2) == table(r3), hashlib.sha256(table(r4)).hexdigest())
    check('r3 without a failure returns the same F main table as the candidate three.py',
          table(run(three_old)) == table(r4))

    # 5. an interrupt is not swallowed
    try:
        run(three_new, stop=S[1], interrupt=True)
        check('r3, interrupt inside C is passed on', False)
    except KeyboardInterrupt:
        check('r3, interrupt inside C is passed on (only ordinary errors of C become a status)', True)

    # 6. the seam
    ticks = iter(range(1000, 2000))
    clock = lambda: next(ticks)
    N = seam.NAMES
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    load = lambda o, k: json.loads((o.root / N[k]).read_bytes())
    o = base.Origin(out / 'case6')
    rc, note, pins = seam.finish(r2, dual.COLUMNS, paper29, parent, o, base.Store(), clock, offered=S)
    c, e = load(o, 'certificate'), load(o, 'exit')
    check('seam, C of seed 2 failed: exit 0, bound in the order main, supplement, C status, exit record',
          rc == 0 and [x for x, _ in o.bound] == [N['primary'], N['supplement'], N['certificate'], N['exit']], (rc, note))
    check('seam: C status lists received, failed ValueError, received; no C value in it',
          [c['seeds'][str(s)]['state'] for s in S] == ['received', 'failed', 'received']
          and c['seeds'][str(S[1])]['error'] == 'ValueError' and c['failure_reported_by_collect'] is True, c['seeds'][str(S[1])])
    check('seam: exit record holds the three pins, the C note, and no request for a second read',
          e['status'] == 0 and e['primary'] == sha(o.root / N['primary']) and e['supplement'] == sha(o.root / N['supplement'])
          and e['certificate'] == sha(o.root / N['certificate']) == pins['certificate']
          and e['certificate_note'] == 'recorded' and e['second_read_requested'] is False)
    check('seam: main table on disk equals the table of the run without any C failure',
          (o.root / N['primary']).read_bytes() == table(r4))

    o = base.Origin(out / 'case7')
    old_style = NS(internal=r4.internal, frozen_C={S[0]: r4.frozen_C[S[0]]})
    rc, note, pins = seam.finish(old_style, dual.COLUMNS, paper29, parent, o, base.Store(), clock, offered=S)
    c = load(o, 'certificate')
    check('seam, result of the present three.py shape (no failure field): states received, not run, not run',
          rc == 0 and [c['seeds'][str(s)]['state'] for s in S] == ['received', 'not run', 'not run']
          and c['failure_reported_by_collect'] is False)

    o = base.Origin(out / 'case8', refuse=[N['certificate']])
    rc, note, pins = seam.finish(r2, dual.COLUMNS, paper29, parent, o, base.Store(), clock, offered=S)
    e = load(o, 'exit')
    check('seam, origin does not bind the C status: exit still 0, both F tables stay bound',
          rc == 0 and e['certificate'] is None and e['certificate_note'] == 'not bound'
          and [x for x, _ in o.bound] == [N['primary'], N['supplement'], N['exit']], e['certificate_note'])

    o = base.Origin(out / 'case9')
    rc, note, pins = seam.finish(r2, dual.COLUMNS, paper29, parent, o, base.Store(fail=[N['certificate']]), clock, offered=S)
    e = load(o, 'exit')
    check('seam, C status cannot be written: exit still 0, both F tables bound, the reason is in the exit record',
          rc == 0 and e['certificate_note'] == 'record raised OSError'
          and [x for x, _ in o.bound] == [N['primary'], N['supplement'], N['exit']], e['certificate_note'])

    o = base.Origin(out / 'case10')
    rc, note, pins = seam.finish(r4, dual.COLUMNS, paper29, parent, o, base.Store(), clock)
    e = load(o, 'exit')
    check('seam, no C offered: no C file, exit 0',
          rc == 0 and e['certificate_note'] == 'not offered' and not (o.root / N['certificate']).exists())

    bad = sum(1 for l in LOG if l.startswith('FAIL'))
    LOG.append('checks=%d failed=%d' % (sum(1 for l in LOG if l[:4] in ('ok  ', 'FAIL')), bad))
    (out / 'COLLECT_CHECKS.txt').open('x', encoding='utf-8', newline='\n').write('\n'.join(LOG) + '\n')
    print('\n'.join(LOG))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
