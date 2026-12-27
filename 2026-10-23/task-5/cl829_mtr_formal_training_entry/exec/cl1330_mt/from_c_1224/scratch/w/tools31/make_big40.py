"""run_big40.py from the second reviewer's big.py of version 8 (records/evidence_r8/acceptance): the current programs, acts that follow
their thresholds, one analysis that fails and is finished from a second pass, and checks with observed and expected values."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
t = (F / 'records/evidence_r8/acceptance/big.py').read_text('utf-8')
def sub(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:100])
    t = t.replace(a, b)
sub(t[:t.index('"""\nimport sys') + 4], '''"""At the real size: a made-up seed of n windows with menus like the real ones, through staged_r10.seed_stage with everything as
registered but the fit of item 9: corrections, acts and choices are made up (three.one is replaced in memory), so its numbers mean
nothing. The projection fails once and is finished from a second pass; then the acceptance runs. From big.py of the second
reviewer of version 8 (records/evidence_r8/acceptance). Made-up data only. Usage:
  run_big40.py seed <new folder> <seed> <n> <a complete seed folder, for the form of the choices>
  run_big40.py joint <new folder> <06> <07> <08>          the joint step on three such folders, and its acceptance"""
''')
sub("import sys, json, time, hashlib, math, copy\n", "import sys, json, time, math, ctypes\n")
sub('''SRC = Path(r'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC))
''', '')
sub('import staged_r8 as staged\n', 'import staged_r10 as staged\nimport check_records40 as K\nimport check_extra40 as X\nimport projection39\n')
sub('from fit29 import native, main, independent\n', '''from fit29 import native, main, features, dual


def peak():
    """Peak working set of this process in MB (Windows)."""
    class C(ctypes.Structure):
        _fields_ = [('cb', ctypes.c_ulong), ('faults', ctypes.c_ulong)] + [(k, ctypes.c_size_t) for k in ('peak', 'now', 'a', 'b', 'c', 'd', 'e', 'f')]
    c = C()
    c.cb = ctypes.sizeof(c)
    ctypes.windll.kernel32.GetCurrentProcess.restype = ctypes.c_void_p
    ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.c_void_p(ctypes.windll.kernel32.GetCurrentProcess()), ctypes.byref(c), c.cb)
    return round(c.peak / 1e6)


if sys.argv[1] == 'joint':
    import mtr_parent29, paper29
    import mtr_sink40 as sink
    import run_sink_r1 as base
    t0, out, folders = time.time(), Path(sys.argv[2]), [Path(x) for x in sys.argv[3:6]]
    out.mkdir(parents=True)
    rec = [json.loads((f / 'receipts.json').read_bytes()) for f in folders]
    n = rec[0]['n']
    ids = tuple('%016x' % (7919 * i + 13) for i in range(n))
    index = d.H(json.dumps(ids).encode())
    draws = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, (20000, n)).astype(np.int16)
    find = lambda f, arm: next(p for p in (f / 'later' / arm, f / arm) if p.exists())
    parts = {x['handed']['seed']: staged.restore(x['handed'], lambda arm, f=f: find(f, arm).read_bytes(), index) for x, f in zip(rec, folders)}
    r = staged.combined(parts, ids, draws, index)
    staged.beside(r, parts, ids)
    p = staged.paired(r, parts, draws)
    ticks = iter(range(1000, 2000))
    origin = base.Origin(out / 'aggregate')
    rc, note, _ = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(), lambda: next(ticks), offered=d.SEEDS, paired=p)
    d.check('%d windows, three seeds: written' % n, (rc, note), (0, 'main and supplement received'))
    d.check('projection, item 12b and endpoints complete', [x['status'] for x in (r.projection, r.profile, r.endpoint)], ['complete'] * 3)
    print('       joint step %.0f s, peak %d MB' % (time.time() - t0, peak()), flush=True)
    (out / 'folders.json').write_text(json.dumps([str(f) for f in folders]), 'utf-8')
    sys.exit(d.done())
''')
sub("folder, seed, n, scale, good = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), sys.argv[5] == 'good'\nact_mode = sys.argv[6] if len(sys.argv) > 6 else 'few'\n",
    "folder, seed, n, scale, good, act_mode = Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), 1., True, 'few'\n")
sub("template = json.loads((HERE.parent / 'ff8/s06/F_statistics').read_bytes().split(b'\\n', 1)[0])['choices']\n",
    "template = json.loads((Path(sys.argv[5]) / 'F_statistics').read_bytes().split(b'\\n', 1)[0])['choices']\nFOLD = np.array([features.scenario_fold(x) for x in ids])\nTAU = {k: {r['outer_fold']: fields31.back(r['chosen'])['tau'] for r in x} for k, x in template.items() if k != 'C|F0'}\n")
sub("act6 = r.random(n) < .4; actS = np.zeros(n, bool)", "chance = r.random(n); quiet = {k: np.isin(FOLD, [a for a, y in x.items() if y == np.inf]) for k, x in TAU.items()}\n    act6 = (chance < .4) & ~quiet['N6|F0']; actS = np.zeros(n, bool)")
sub("if x if False else 'x'", "", 0)
sub("act_mode == 'few' and r.random() < .3)", "act_mode == 'few' and r.random() < .3 and not quiet['S|F0'][i])")
a, b = t.index("    totals = {'baseline': b}\n"), t.index("    cells = {(a, z)")
t = t[:a] + '''    can = np.array([L > 0 for L in lens])
    same = np.array([TAU['N6-1se'][a] == TAU['N6|F0'][a] for a in FOLD])           # one threshold: the same acts; else a part of them
    acts = {'C|F0': can.copy(), 'S|F0': actS, 'N6|F0': act6, 'M1': act6.copy(), 'N6-1se': act6 & (same | (chance < .2)) & ~quiet['N6-1se']}
    totals = {'baseline': b, 'S|F0': s, 'N6|F0': n6}
    for k in ('C|F0', 'CG|F0', 'S|F0', 'Sdonor|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6|F0', 'N6-1se', 'M1', 'M2'):
        acts.setdefault(k, can & (r.random(n) < .5) & ~quiet.get(k, np.zeros(n, bool)))
        totals.setdefault(k, np.where(acts[k], b + scale * r.normal(size=n), b))
    first = np.flatnonzero(act6)[0]
    totals['N1|F0'][first], acts['N1|F0'][first] = b[first], can[first]            # an act with a gain of exactly nothing
    fit = NS(baseline=b, external=external, totals={k: totals[k] for k in ('baseline', *acts)}, acted=acts, per_fold=template, s_choice=jS, calibration=c, n6_fixed=q6)
''' + t[b:]
a = t.index("box = d.Folder(folder)\n")
t = t[:a] + '''box = d.Folder(folder)
right = projection39.identity


def fails(*_):
    raise MemoryError('made-up')


projection39.identity = fails
z = staged.seed_stage(seed, ids, range(n), view, draws, NS(seed=seed, ordered=ids, stream=cstream()), corder(), box, binding)
print('       label stream, statistics and records %.0f s, peak %d MB' % (time.time() - t0, peak()), flush=True)
d.check('%d windows: the projection alone is open' % n, (z.product.gate['pass'], z.failure, staged.unfinished(z)), (True, None, ['F_projection']))
projection39.identity = right
t1 = time.time()
second = lambda: ((M, raw) for M, raw, *_ in (gen(i) for i in range(n)))
left = staged.finish(z, d.Folder(folder / 'later'), draws, second(), None)
print('       finish() with a second pass of F %.0f s, peak %d MB' % (time.time() - t1, peak()), flush=True)
d.check('finished from a second pass without labels', (left, z.projection['status'], sorted(p.name for p in (folder / 'later').iterdir())), ([], 'complete', ['F_projection_2']))
handed = staged.handed(z)
(folder / 'receipts.json').write_text(json.dumps(dict(handed=handed, passed=True, n=n), indent=1), 'utf-8')
del z, view
t1 = time.time()
c, bad, st, ofc, held, line = K.verdict(folder, folder / 'later')
print('       acceptance %.0f s, peak %d MB; %s; %d values held back' % (time.time() - t1, peak(), line, len(held)), flush=True)
d.check('the records are accepted', (c, bad, st, ofc), (0, [], 'accepted', []))
sys.exit(d.done())
'''
(F / 'run_big40.py').write_text(t, 'utf-8', newline='\n')
t = (F / 'run_big40.py').read_text('utf-8')
sub("  run_big40.py seed <new folder> <seed> <n> <a complete seed folder, for the form of the choices>\n",
    "  run_big40.py seed <new folder> <seed> <n> <a complete seed folder, for the form of the choices> <real|few>\n")
sub("must", "must", 0)
sub("""    L = 0 if m < 31 else int(r.choice([0, 1, 2, 3, 5], p=[.4, .3, .2, .08, .02]))
    if m == 31 and i % 500 == 7: L = 33
""", """    if sys.argv[6] == 'few':
        L = 0 if m < 31 else int(r.choice([0, 1, 2, 3, 5], p=[.4, .3, .2, .08, .02]))
        return m, 33 if m == 31 and i % 500 == 7 else L
    # as counted on the real windows (report CL667): 3,247 of 5,858 have agents outside the 32 places, 1,084 more than 32; 96,660 agents outside in all
    m, u = (31, r.random()) if r.random() < 3247 / 5858 else (int(r.integers(0, 32)), None)
    L = 0 if u is None else 32 + min(200, 1 + int(r.exponential(29))) if u < 1084 / 3247 else 1 + int(r.binomial(31, r.beta(1.1, 1.5)))
""")
sub("OUT = ['x%02d' % j for j in range(40)]", "OUT = ['x%03d' % j for j in range(240)]")
sub(".3 * r.normal(size=41)[col]", ".3 * r.normal(size=241)[col]")
sub("json.dumps(dict(handed=handed, passed=True, n=n), indent=1)", "json.dumps(dict(handed=handed, passed=True, n=n, menus=sys.argv[6]), indent=1)")
sub("print('stream %.0f s' % (time.time() - t0), flush=True)", "print('       stream of F %.0f s, %d inputs, %d windows with an input to replace, %d with more than 32' % (time.time() - t0, sum(len(x) for x in stream_sizes), sum(L > 0 for L in lens), sum(L > 32 for L in lens)), flush=True)")
sub("        menus.append((m.sid, tuple(m.slots), tuple(m.outs), row.y)); lens.append(row.L); sp.append(row.v)\n",
    "        menus.append((m.sid, tuple(m.slots), tuple(m.outs), row.y)); lens.append(row.L); sp.append(row.v); stream_sizes.append(range(len(m.physical)))\n")
sub("    sp = []\n", "    sp, stream_sizes = [], []\n")
sub("    print('table %.0f s' % (time.time() - t0), gate['pass'], flush=True)\n", "")
sub("    print('fit stand-in %.0f s' % (time.time() - t0), {k: v for k, v in z.executed29.items() if k in ('absent', 'acted', 'empty')}, flush=True)\n", "")
(F / 'run_big40.py').write_text(t, 'utf-8', newline='\n')
