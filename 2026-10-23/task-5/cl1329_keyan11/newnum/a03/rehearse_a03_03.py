"""Research 11, CL1329. No-study-data rehearsal of the K6 new-number entry path on the host that will run it.
It makes the kit's own start-up checks in the order worker24.run() makes them, up to the point where a
session, a grant or the private journal would be needed, then the entry's digest gate main.code(), the
coverage factory, the authority and budget arithmetic with an in-memory rehearsal grant (never written,
authorizes nothing), and a synthetic byte comparison of the compiled routine with the NumPy formula.
It opens no table, no journal content, no GPU, and writes nothing.
Usage: <pinned python> -IB rehearse_a03_01.py <118|241> <rehearsal root> <expect.json>
"""
import hashlib, json, os, sys, time, traceback
from pathlib import Path
from types import SimpleNamespace

host, ROOT = sys.argv[1], Path(sys.argv[2])
E = json.loads(Path(sys.argv[3]).read_bytes())
BASE, AB = ROOT / 'code', Path(E['ab'][host])
GB = 1 << 30
bad, S = [], {}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def step(name, fn, info=False):
    try:
        v = fn()
        print('ok   |', name, '|', '' if v is None else v, flush=True)
        return True
    except BaseException as e:
        frames = [(Path(f.filename).name, f.lineno, f.name) for f in traceback.extract_tb(e.__traceback__)][-3:]
        print('info |' if info else 'BAD  |', name, '|', type(e).__name__, str(e)[:160], frames, flush=True)
        if not info:
            bad.append(name)
        return False


def need(v, what=''):
    if not v:
        raise AssertionError(what)


def refused(fn):
    try:
        fn()
    except (ValueError, RuntimeError):
        return True
    return False


def s_env():
    need(sys.flags.isolated and sys.dont_write_bytecode and os.environ['CUDA_VISIBLE_DEVICES'] == '')
    need(all(os.environ[k] == '1' for k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS')))
    need(ROOT.resolve(strict=True) == ROOT)
    return '%s python %s' % (os.uname().nodename, sys.version.split()[0])


def s_kit():
    sys.path.insert(0, str(BASE))
    import worker24 as w
    S['w'] = w
    path, pin = w.INTERPRETERS[host]
    w.interpreter(host, dict(python=path, python_sha=pin))
    need(sys.executable == path, 'sys.executable ' + sys.executable)
    need(w.BIND03 == E['bind'], 'bound values')
    return 'interpreter ' + pin[:16]


def s_trees():
    w = S['w']
    a = w.verify_tree(BASE, E['code'])
    b = w.verify_tree(ROOT / 'numeric', w.BIND03['numeric'])
    c = w.verify_tree(ROOT / 'oracle', w.BIND03['coverage_code'])
    return 'code %d, numeric %d, oracle %d members' % (len(a), len(b), len(c))


def s_ab():
    w = S['w']
    need(w.digest(ROOT / 'KIT24.json') == w.KIT)
    kit = json.loads((ROOT / 'KIT24.json').read_bytes())
    for n, h in kit.items():
        need(w.digest(AB / n) == h, n)
    return '%d files of the closed AB folder equal KIT24.json' % len(kit)


def s_deps():
    import dependencies24
    dependencies24.bind()
    import numpy
    return 'numpy ' + numpy.__version__


def s_modules():
    sys.path[:0] = [str(ROOT / 'numeric'), str(ROOT / 'oracle')]
    import authority24 as au, runtime24 as rt, coverage24
    budget, series, main = au.modules()
    S.update(au=au, rt=rt, coverage24=coverage24, budget=budget, series=series, main=main)
    need(rt.filehash(budget.__file__) in Path(rt.__file__).read_text('utf-8'), 'runtime pin')
    return 'budget LIMIT %d s, TAIL %d s, %d groups' % (budget.LIMIT, budget.TAIL, len(tuple(series.groups())))


def s_bridge():
    w = S['w']
    sys.path.extend([str(AB / 'code')])
    from bridge import parent19, site18_pc, reader, link18
    import pair24 as pair, custody24
    from registry_ab import folder
    from profile13 import pinned
    S.update(link18=link18, reader=reader, site=site18_pc)
    need(pair.LINKS == w.BIND03['links'], 'links')
    for mod in (parent19, site18_pc, reader, link18):
        need(Path(mod.__file__).resolve().parent == BASE / 'bridge', mod.__name__)
    site18_pc.original(host)
    return 'site18_pc.original(%s) accepts' % host


def s_code():
    main = S['main']
    bound = main.code()
    core = sys.modules['cl240_core']
    S['core'] = core
    need(hasattr(core, '_ADE28'), 'compiled routine not loaded')
    maps = [l.split()[-1] for l in Path('/proc/self/maps').read_text().splitlines() if 'menu28.so' in l]
    need(maps and all(m == maps[0] for m in maps) and Path(maps[0]).parent == Path(core.__file__).resolve().parent)
    need(sha(Path(maps[0]).read_bytes()) == E['so'], 'loaded routine digest')
    libs = sorted({l.split()[-1] for l in Path('/proc/self/maps').read_text().splitlines()
                   if any(x in l for x in ('libgomp', 'libm.so', 'libm-'))})
    print('     | mapped:', libs)
    return 'ADMITTED %d entries, identity %s, loaded routine %s' % (
        len(bound), sha(json.dumps(bound, sort_keys=True).encode())[:16], E['so'][:16])


def s_pins():
    main, link18, reader = S['main'], S['link18'], S['reader']
    m = sha(Path(main.__file__).read_bytes())
    need(m == link18.MERGED == S['site'].MAIN == S['coverage24'].MAIN, 'main pins')
    need(sha(Path(main.r.__file__).read_bytes()) == reader.READER, 'reader pin')
    need(sha(Path(main.adapter.__file__).read_bytes()) == reader.R9, 'r9 pin')
    need(sha(Path(main.adapter.r.__file__).read_bytes()) == reader.PRIMITIVES, 'primitives pin')
    return 'main %s, reader %s' % (m[:16], reader.READER[:16])


def s_coverage():
    cov = S['coverage24'].create(S['main'], S['series'])
    need(type(cov).__name__ == 'Coverage' and callable(cov.faults) and callable(cov.cv_both))
    need(Path(sys.modules[type(cov).__module__].__file__).resolve() == ROOT / 'numeric/k6r3/orthogonal19.py')
    k6 = ROOT / 'numeric/k6r3'
    files = {f.name: S['rt'].filehash(f) for f in k6.iterdir() if f.suffix in ('.py', '.tsv')}
    data = json.loads((ROOT / 'numeric/FILES.json').read_bytes())
    need(files == {Path(k).name: v for k, v in data.items() if k.startswith('k6r3/')}, 'series pins')
    return 'coverage24.create accepts; %d series files equal the manifest' % len(files)


def grant(**kw):
    au, w = S['au'], S['w']
    g = dict(w.BIND03, ruling=au.OWNER, refs=au.REF, cpus=list(range(24)), reserve_ram=24 * GB,
             expires_ns=time.time_ns() + (230400 - 120) * 10**9, note='REHEARSAL, in memory, authorizes nothing')
    g.update(kw)
    return g


def s_authority():
    au = S['au']
    g = grant()
    au.grant_ok(g, au.ident(g))
    for k, v in (('attempt', 'DenseTNT-CL1324-E9-a02'), ('predecessor', '03f7569936c9a10f33a35bb8c4f7f65def2d9f638127cab1103837a5c5eb3bcd'),
                 ('remedy', 'd2a33da4605c3139f1130398c370cc40760c72404ddf1ce5fd49fc88d609f30d'), ('numeric', '60863b71943673c6c7a2e8874e6c4f043768d4324bfb393170a550e0f28fd384'),
                 ('reserve_ram', 23 * GB), ('cpus', list(range(23)))):
        h = grant(**{k: v})
        need(refused(lambda: au.grant_ok(h, au.ident(h))), 'accepted a wrong ' + k)
    return 'authority accepts the new number, refuses the a02 name, a02 predecessor, a02 remedy, a02 numeric tree, 23 GiB reserve, 23 CPUs'


def simulate(init_s, group_s, lead_s):
    """Budget.confirm_signed_budget with the real class; time already spent is modelled by moving the
    start mark back and the validity end forward by the same amount. Stubs stand for custody only."""
    au, budget, series = S['au'], S['budget'], S['series']
    spent = init_s + group_s
    g = grant(expires_ns=time.time_ns() + int((230400 - 120 - lead_s - spent) * 1e9))
    pin = au.ident(g)
    reading = dict(scope='E9', attempt=g['attempt'], B5=g['B5'], activation=g['activation'], ruling=g['ruling'], configuration='ab' * 32)
    d = au.decision(g, pin, reading)
    need(d['limit_s'] == 230400 == budget.LIMIT and d['adapter'] == sha(Path(budget.__file__).read_bytes()))
    yes = lambda *a: True
    original = SimpleNamespace(scope='E9', cache_ready=lambda s, p: None, restricted_group_receipt=yes, released=yes,
                               verify=yes, reserve=yes, accept=yes, verify_e9_modules_and_oracle=yes, seed_receipt=yes)
    journal = SimpleNamespace(accepted_pin=lambda *a: 'cd' * 32, commit_once=lambda attempt, record: budget.ident(record))
    b = budget.Budget(series, original, dict(scope='E9', model='DenseTNT'), reading, d, yes, journal, yes)
    b.started = time.monotonic() - spent - 1
    b.cache_ready(int(init_s * 1e9))
    b.restricted_group_receipt(b.cfg, b.groups[0], None)
    choice = b.confirm_signed_budget(b.cfg, int(group_s * 1e9), budget.GRID)
    return choice, budget.quote(int(init_s * 1e9), int(group_s * 1e9))


def s_budget():
    rows = []
    for label, i, g, lead, want in (('118 first group, a02 start-up time', 615.419642186, 1539.492336825, 600, 'full107'),
                                    ('first group 1700 s', 615.419642186, 1700.0, 600, 'stop'),
                                    ('a02 as measured on 241', 615.419642186, 51848.730612328, 600, 'stop'),
                                    ('first group 1650 s', 615.419642186, 1650.0, 600, None),
                                    ('first group 1667 s', 615.419642186, 1667.0, 600, None)):
        choice, total = simulate(i, g, lead)
        rows.append('%s: I %.1f G %.1f lead %d -> estimate %d s, %s' % (label, i, g, lead, total, choice))
        need(want is None or choice == want, rows[-1])
    for r in rows:
        print('     |', r)
    return '64 h rule decides as intended on the three reference cases'


def s_kernel():
    import numpy as np
    core = S['core']
    from k6r3 import refit19
    need('cl240' not in Path(refit19.__file__).read_text('utf-8'))
    # _01 handed refit19.norm (metres, mean) to _menu_cost; the fast branch of _menu_cost returns millimetres
    # by its own formula and does not call the function it is given, so that comparison was my mistake.
    # _02 compares the independent refit cost with the plain millimetre formula and with the core path.
    plain_mm = lambda d: 1000.0 * np.linalg.norm(d, axis=-1).sum(axis=-1) / 30
    rng = np.random.default_rng(20261219)
    h, n_el, n_bad, worst = hashlib.sha256(), 0, 0, 0.0
    r_el, r_plain, r_core, r_worst = 0, 0, 0, 0.0
    for scale in (1e-3, 1.0, 50.0):
        for n, m in ((1, 1), (28, 8), (129, 8), (367, 64), (1000, 3)):
            Y = np.ascontiguousarray(rng.normal(size=(1, n, 30, 2)) * scale)
            y = np.ascontiguousarray(rng.normal(size=(m, 1, 30, 2)) * scale)
            for a, b in ((Y, y), (Y[0], y[0])):
                fast = core.ade_mm(a, b)
                ref = 1000.0 * np.linalg.norm(a - b, axis=-1).sum(axis=-1) / 30
                need(fast.shape == ref.shape and fast.dtype == ref.dtype)
                n_el += fast.size
                n_bad += int((fast.view(np.uint64) != ref.view(np.uint64)).sum())
                worst = max(worst, float(np.abs(fast - ref).max()))
                h.update(fast.tobytes())
            take = np.ascontiguousarray(Y[0])
            target = np.ascontiguousarray(rng.normal(size=(8, 30, 2)) * scale)
            own = refit19._menu_cost(take, target, plain_mm)
            plain = plain_mm(take[None] - target[:, None])
            viacore = core.ade_mm(take[None], target[:, None])
            need(own.shape == plain.shape == viacore.shape == (8, n))
            r_el += own.size
            r_plain += int((own.view(np.uint64) != plain.view(np.uint64)).sum())
            r_core += int((own.view(np.uint64) != viacore.view(np.uint64)).sum())
            r_worst = max(r_worst, float(np.abs(own - viacore).max()))
            h.update(own.tobytes())
    print('     | compiled routine against the NumPy formula: %d values, unequal bit patterns %d, largest absolute difference %.3e mm' % (n_el, n_bad, worst))
    print('     | independent refit cost (NumPy, refit19._menu_cost): %d values, unequal to the plain formula %d, unequal to the core path %d, largest absolute difference to the core path %.3e mm' % (r_el, r_plain, r_core, r_worst))
    print('     | digest of all synthetic outputs on this host:', h.hexdigest())
    need(n_bad == 0, 'compiled routine differs from the NumPy formula')
    need(r_plain == 0 and r_core == 0, 'independent refit cost differs')
    return 'bit for bit: compiled routine = NumPy formula (%d values); independent refit cost = plain formula = core path (%d values)' % (n_el, r_el)


def threads():
    return int([l.split()[1] for l in Path('/proc/self/status').read_text().splitlines() if l.startswith('Threads:')][0])


def s_threads():
    """_03: thread census. The a02 worker on 241 showed 16 threads and 5.8 cores of user time on average
    (records #9781 and #9871) although the three thread variables were 1. This step reports, with the same
    environment and the same imports, how many threads this process holds and whether fixed synthetic
    NumPy work uses more processor time than wall time. Information only; no criterion is attached."""
    import numpy as np
    print('     | threads now %d; affinity %d CPUs' % (threads(), len(os.sched_getaffinity(0))))
    libs = sorted({Path(l.split()[-1]).name for l in Path('/proc/self/maps').read_text().splitlines()
                   if any(x in l for x in ('gomp', 'iomp', 'openblas', 'mkl', 'tbb', 'libomp'))})
    print('     | thread libraries mapped:', libs)
    print('     | loaded: torch %s, numexpr %s, scipy %s' % tuple(n in sys.modules for n in ('torch', 'numexpr', 'scipy')))
    if 'torch' in sys.modules:
        t = sys.modules['torch']
        print('     | torch %s threads %d interop %d' % (t.__version__, t.get_num_threads(), t.get_num_interop_threads()))
    try:
        from threadpoolctl import threadpool_info
        print('     | threadpoolctl:', [(d.get('internal_api'), d.get('num_threads'), d.get('threading_layer')) for d in threadpool_info()])
    except Exception as e:
        print('     | threadpoolctl not usable:', type(e).__name__)
    rng = np.random.default_rng(7)
    a = rng.normal(size=(600, 600)); b = rng.normal(size=(40, 8)); c = rng.normal(size=(40,)); big = rng.normal(size=(4_000_000,))
    work = (('matmul 600x600 x40', lambda: [a @ a for _ in range(40)]),
            ('lstsq 40x8 x4000', lambda: [np.linalg.lstsq(b, c, rcond=None) for _ in range(4000)]),
            ('solve 8x8 x20000', lambda: [np.linalg.solve(b[:8], c[:8]) for _ in range(20000)]),
            ('sqrt+sum 4e6 x40', lambda: [np.sqrt(big * big + 1.0).sum() for _ in range(40)]),
            ('argsort 4e6 x3', lambda: [np.argsort(big) for _ in range(3)]),
            ('ade_mm 1x2000x30x2 against 8 x200', lambda: [S['core'].ade_mm(Y, y) for _ in range(200)]))
    Y = np.ascontiguousarray(rng.normal(size=(1, 2000, 30, 2))); y = np.ascontiguousarray(rng.normal(size=(8, 1, 30, 2)))
    worst = 0.0
    for label, fn in work:
        t0, w0 = os.times(), time.perf_counter()
        fn()
        t1, w1 = os.times(), time.perf_counter()
        cpu, wall = (t1.user - t0.user) + (t1.system - t0.system), w1 - w0
        worst = max(worst, cpu / wall)
        print('     | %-36s wall %7.3f s, processor %7.3f s (system %.3f), ratio %.2f, threads %d' % (
            label, wall, cpu, t1.system - t0.system, cpu / wall, threads()))
    return 'largest processor-to-wall ratio %.2f, threads at the end %d' % (worst, threads())


def s_room():
    free = S['au'].available()
    return 'authority24.available() = %.2f GiB (entry needs 94)' % (free / GB)


for name, fn, info in (('environment', s_env, False), ('kit import, interpreter, bound values', s_kit, False),
                       ('three trees against their manifests (worker24.verify_tree)', s_trees, False),
                       ('closed AB folder against KIT24.json (read only)', s_ab, False),
                       ('dependencies24.bind()', s_deps, False), ('authority24.modules()', s_modules, False),
                       ('bridge imports and site18_pc.original()', s_bridge, False),
                       ('main.code() digest gate and the compiled routine', s_code, False),
                       ('main, reader and adapter pins under the real modules', s_pins, False),
                       ('coverage24.create()', s_coverage, False), ('authority24.grant_ok()', s_authority, False),
                       ('budget decision with the real Budget class', s_budget, False),
                       ('compiled routine against the NumPy formula, synthetic', s_kernel, False),
                       ('thread census and processor-to-wall ratio, synthetic', s_threads, True),
                       ('memory as authority24 sees it now', s_room, True)):
    step(name, fn, info)
print('RESULT |', 'PASS' if not bad else 'FAIL', '|', len(bad), 'bad', bad, flush=True)
