"""Supersedes rehearse_toff.py: the stand-in tables now share one replaceability column, as real seeds do.
Research 11, CL1329. Linux rehearsal of the whole T_off request path on synthetic tables.
Runs on a host that is NOT 241, inside a fresh private folder. Stand-in copies of the worker,
arm20 and toff29_r2 differ from the real ones only in literals (host, interpreter, root, input
digests, order digest, expected points). No real table, no real root, no SSH.
Usage: python -I -B rehearse_toff.py <fresh root> <folder holding the five source files>
"""
import base64, contextlib, csv, hashlib, io, json, os, random, re, socket, sys, time
from math import fsum
from pathlib import Path

ROOT, SRC = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
SEEDS = (20261006, 20261007, 20261008)
WORKER = 'arm241_toff_r2.py'
count = failed = 0


def check(name, ok):
    global count, failed
    count += 1
    failed += not ok
    print('%s %s' % ('PASS' if ok else 'FAIL', name), flush=True)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def once(text, pattern, new):
    out, n = re.subn(pattern, lambda m: new, text, flags=re.S)
    assert n == 1, pattern
    return out


def table(rng, ids, repls):
    buf = io.StringIO()
    cols = ['scenario_id', 'compact_ordinal', 'fold', 'replaceable', 'S0_ADE_mm', 'C_train_minus_S0_mm',
            'C_eval_minus_S0_mm', 'S_F0_total_mm', 'S_F0_increment_mm', 'N6_F0_total_mm', 'N6_F0_increment_mm',
            'S_F0_action_row']
    w = csv.writer(buf)
    w.writerow(cols)
    x, y, d, on, off = [], [], [], [], []
    for i, key in enumerate(ids):
        repl = repls[i]
        act = repl and rng.random() < 0.4
        c = rng.gauss(0, 3)
        n = c + (rng.gauss(0.5, 4) if repl else 0.)
        s = n + rng.gauss(0.3, 5) if repl else n
        w.writerow([key, i, i % 5, repl, repr(rng.uniform(100, 900)), repr(rng.gauss(0, 2)), repr(c),
                    repr(s), repr(s - c), repr(n), repr(n - c), rng.randrange(32, 900) if act else -1])
        x.append(s - c); y.append(n - c); d.append(s - n)
        on.append(s - n if act else 0.); off.append(0. if act else abs(s - n))
    m = len(ids)
    return buf.getvalue().encode('utf-8'), tuple(fsum(v) / m for v in (x, y, d)), fsum(on) / m, fsum(off) / m


def world(root, name, da_shift=0.0, damage=None):
    """Build one stand-in site under root/name and return (scope, worker_sha, bundle, truth)."""
    rng = random.Random(1329)
    ids = ['w%05d' % i for i in range(5858)]
    repls = [int(rng.random() < 0.55) for _ in ids]    # replaceability is the same in every seed
    parent = root / name / 'cl436_womd_reader'
    seed_root = parent / 'formal_dev35_evo20/run-root/seed'
    pins, points, da, toff = [], [], [], []
    for s in SEEDS:
        raw, p, a, t = table(rng, ids, repls)
        (seed_root / str(s)).mkdir(parents=True, mode=0o700)
        pins.append(sha(raw)); points.append(p); da.append(a); toff.append(t)
        (seed_root / str(s) / 'ARM_GAINS.csv').write_bytes(raw + (b'x' if damage == s else b''))
    pooled = tuple(fsum(v) / 3 for v in zip(*points))
    order = sha(json.dumps(ids, ensure_ascii=False, separators=(',', ':')).encode())
    arm = (SRC / 'arm20.py').read_text()
    arm = once(arm, r"PINS=\(.*?\)\n", 'PINS=%r\n' % (tuple(pins),))
    arm = once(arm, r"ORDER='[0-9a-f]{64}'", 'ORDER=%r' % order)
    arm = once(arm, r"POINTS=\([^)]*\)", 'POINTS=%r' % (pooled,))
    tf = (SRC / 'toff29_r2.py').read_text()
    tf = once(tf, r"W2 = \([^)]*\)", 'W2 = %r' % (tuple(p[2] for p in points),))
    tf = once(tf, r"D_A = \([^)]*\)", 'D_A = %r' % ((da[0], da[1] + da_shift, da[2]),))
    files = {'gain20.py': (SRC / 'gain20.py').read_bytes(), 'arm20.py': arm.encode(),
             'tables21.py': (SRC / 'tables21.py').read_bytes(), 'toff29_r2.py': tf.encode()}
    wk = (SRC / WORKER).read_text()
    wk = once(wk, r"HOST = '[^']*'", 'HOST = %r' % socket.gethostname())
    wk = once(wk, r"PYTHON = '[^']*'", 'PYTHON = %r' % sys.executable)
    wk = once(wk, r"PARENT = Path\('[^']*'\)", 'PARENT = Path(%r)' % str(parent))
    wk = once(wk, r"PINS = \(.*?\n\)\n", 'PINS = %r\n' % (tuple(pins),))
    assert files['toff29_r2.py'] != (SRC / 'toff29_r2.py').read_bytes() and files['arm20.py'] != (SRC / 'arm20.py').read_bytes()
    for nm in ('arm20.py', 'toff29_r2.py'):
        wk = once(wk, r"'%s': '[0-9a-f]{64}'" % re.escape(nm), '%r: %r' % (nm, sha(files[nm])))
    worker = wk.encode()
    scope = {'__name__': 'arm241_toff_rehearsal'}
    exec(compile(worker, WORKER, 'exec'), scope)
    bundle = {k: base64.b16encode(v).decode() for k, v in files.items()}
    bundle[WORKER] = base64.b16encode(worker).decode()
    return scope, sha(worker), bundle, (toff, da, [p[2] for p in points])


def call(scope, mode, worker_sha, bundle=None):
    buf = io.BytesIO()
    real = sys.stdout

    class Out:
        buffer = buf
    sys.stdout = Out()
    try:
        rc = scope['request'](mode, worker_sha, bundle)
    finally:
        sys.stdout = real
    return rc, json.loads(buf.getvalue())


def finish(scope, worker_sha):
    for _ in range(300):
        rc, out = call(scope, 'status', worker_sha)
        if out['status'] != 'pending':
            return rc, out
        time.sleep(0.2)
    return rc, out


ROOT.mkdir(mode=0o700)
print('host %s python %s' % (socket.gethostname(), sys.version.split()[0]))
for nm in (WORKER, 'toff29_r2.py', 'gain20.py', 'arm20.py', 'tables21.py'):
    print('source %s %s' % (nm, sha((SRC / nm).read_bytes())))

scope, ws, bundle, (toff, da, w2) = world(ROOT, 'ok')
rc, out = call(scope, 'launch', ws, bundle)
check('launch accepted', rc == 0 and out['status'] == 'launched' and out['premark']['job'] == 'CL1329_ARM_TOFF_241')
rc, out = finish(scope, ws)
check('status complete', rc == 0 and out['status'] == 'complete' and out['exit']['exit_code'] == 0)
check('three reads, one each, digests match',
      [r['read']['matches'] for r in out['reads']] == [True] * 3 and [r['seed'] for r in out['reads']] == list(SEEDS))
check('flags true', out.get('reproduced') == {'W2': [True] * 3, 'D_A': [True] * 3})
check('T_off equals the independent sum', out.get('T_off_mm') is not None and
      all(abs(a - b) <= 1e-12 for a, b in zip(out['T_off_mm'], toff + [fsum(toff) / 3])))
agg = scope['projection'](out)
check('aggregate digest binds the projection', sha(scope['dump'](agg)) == out['exit']['aggregates_sha256'])
task = scope['TASK']
names = sorted(os.listdir(task))
check('task folder holds only the expected names', names == sorted(
    ['PREMARK.json', 'SUPERVISOR.json', 'WORKER.json', 'EXIT.json', 'AGGREGATES.json', WORKER, 'gain20.py',
     'arm20.py', 'tables21.py', 'toff29_r2.py'] + ['%d.%s.json' % (s, k) for s in SEEDS for k in ('intent', 'read')]))
check('published file has two keys', set(json.loads((task / 'AGGREGATES.json').read_bytes())) == {'T_off_mm', 'reproduced'})
rc, again = call(scope, 'launch', ws, bundle)
check('second launch refused, nothing re-read', rc == 4 and again['status'] == 'held' and
      sorted(os.listdir(task)) == names)

scope, ws, bundle, _ = world(ROOT, 'da_off', da_shift=1e-6)
rc, out = call(scope, 'launch', ws, bundle)
rc, out = finish(scope, ws)
check('D_A mismatch: complete, T_off withheld, flag false', out['status'] == 'complete' and
      out.get('T_off_mm') is None and out['reproduced'] == {'W2': [True] * 3, 'D_A': [True, False, True]})

scope, ws, bundle, _ = world(ROOT, 'bad_input', damage=SEEDS[1])
rc, out = call(scope, 'launch', ws, bundle)
rc, out = finish(scope, ws)
check('changed table: held at input digest, third table never opened', out['status'] == 'held' and
      out['hold']['code'] == 'input_sha256' and out['hold']['seed'] == SEEDS[1] and
      out['reads'][2]['intent'] is None and 'T_off_mm' not in out)
print('checks=%d failed=%d' % (count, failed))
sys.exit(1 if failed else 0)
