"""Research 11, CL1329. One synthetic zero-dose K6 group through the candidate entry
k6r3.series19.one() of a DenseTNT code tree. Timing only.

Every number in the world built here is drawn from a seeded generator inside this file.
No study file, table, label, ledger or checkpoint is opened. One process, CPU only.

Usage: python3 -I -B k6synth.py <tree> <out.jsonl> <N> <NE> <SUML> <SUMN> <limit GiB>
  N windows, NE of them with a non-empty outside list, SUML = sum of outside lengths,
  SUMN = sum of occupied slots over the other windows.
  Registered size: 5858 3247 97218 39162 (3,299,254 actions).
The three seeds share one sealed row bank (identical synthetic rows, per-seed targets),
so the bank is held once. The watchdog stops the process above <limit GiB> (RSS + bank).
"""
import os
for _k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_k] = "1"
os.environ["CUDA_VISIBLE_DEVICES"] = ""
import hashlib, json, math, platform, resource, sys, threading, time
from contextlib import ExitStack
from pathlib import Path
import numpy as np

T = 0.1 * np.arange(1, 31)
U = np.arange(1, 31) / 30.0
STATE = dict(bank=0, peak=0, stop=False)


def status():
    out = {}
    with open('/proc/self/status') as f:
        for line in f:
            k, _, v = line.partition(':')
            if k in ('VmRSS', 'VmHWM', 'VmPeak', 'RssAnon', 'RssShmem', 'RssFile'):
                out[k] = int(v.split()[0]) * 1024
    return out


def watchdog(limit, log):
    while not STATE['stop']:
        s = status()
        total = s['RssAnon'] + STATE['bank']
        STATE['peak'] = max(STATE['peak'], total)
        if total > limit:
            log(event='LIMIT', total=total, limit=limit, status=s)
            os._exit(9)
        time.sleep(2.0)


def spread(rng, count, total, low, high, draw):
    """Integers in [low, high] with the exact sum."""
    a = np.clip(np.rint(draw(count)), low, high).astype(np.int64)
    diff = int(total - a.sum())
    while diff:
        i = int(rng.integers(0, count))
        if diff > 0 and a[i] < high:
            a[i] += 1; diff -= 1
        elif diff < 0 and a[i] > low:
            a[i] -= 1; diff += 1
    return a


def build_world(N, NE, SUML, SUMN, common, rng):
    ids = ['k11s-%06d' % i for i in range(N)]
    eligible = np.zeros(N, bool)
    eligible[rng.permutation(N)[:NE]] = True
    mean = SUML / NE
    Ls = spread(rng, NE, SUML, 1, 10 ** 6, lambda c: rng.gamma(4.0, mean / 4.0, c))
    ns = spread(rng, N - NE, SUMN, 0, 31, lambda c: rng.integers(0, 32, c))
    speeds = np.where(rng.random(N) < 0.08, rng.uniform(0.0, 0.5, N),
                      np.where(rng.random(N) < 0.24, rng.uniform(0.5, 5.0, N), rng.uniform(5.0, 25.0, N)))
    k = np.arange(21) - 20
    ordered, params = [], {}
    ie = io = 0
    for i, w in enumerate(ids):
        if eligible[i]:
            n, L = 31, int(Ls[ie]); ie += 1
        else:
            n, L = int(ns[io]), 0; io += 1
        slots = ['s%02d' % j for j in range(n + 1)]
        outside = ['c%04d' % j for j in range(L)]
        v = float(speeds[i])
        heading = float(rng.uniform(-math.pi, math.pi))
        origin = rng.normal(0.0, 500.0, 2)
        c, s = math.cos(heading), math.sin(heading)
        rot = np.array([[c, -s], [s, c]])

        def trajs(count, ego):
            t = np.zeros((count, 21, 39))
            p0 = rng.normal(0.0, 25.0, (count, 2))
            vel = rng.normal(0.0, 4.0, (count, 2))
            if ego:
                p0[0] = 0.0
                vel[0] = (v, 0.0)
            t[:, :, 0:2] = p0[:, None, :] + vel[:, None, :] * (0.1 * k)[None, :, None]
            t[:, :, 6] = 1.0
            t[:, :, 32] = 0.1 * np.arange(21)
            t[:, :, 34] = 1.0
            t[:, :, 35] = np.hypot(vel[:, 0], vel[:, 1])[:, None]
            return t
        hist = dict(slot_ids=slots, cand_ids=outside,
                    s0_obj_trajs=trajs(32, True), s0_obj_trajs_mask=np.ones((32, 21), bool),
                    cand_obj_trajs=trajs(L, False) if L else np.empty((0, 21, 39)),
                    cand_obj_trajs_mask=np.ones((L, 21), bool) if L else np.empty((0, 21), bool))
        cv_local = np.column_stack([v * T, np.zeros(30)])
        m = dict(id=w, index_number=3 * i + 1, lexical=i, slots=slots, outside=outside,
                 actions=1 + 2 * n + 31 * L, heading=heading, origin=origin, speed=v,
                 context=rng.normal(0.0, 1.0, 18), fold=common.fold_of(w), history=hist,
                 cv=cv_local @ rot.T + origin)
        params[i] = (float(rng.normal(0.0, 0.8)), float(rng.normal(0.0, 0.002)), float(rng.normal(0.0, 0.05)), rot)
        ordered.append(m)
    return ordered, params


class Raw:
    """Synthetic six-mode rows of one window, regenerated from the window's own seed."""
    name = 'DenseTNT'

    def __init__(self, seed, checkpoint, params, reader):
        self.seed, self.checkpoint, self.params, self.reader = seed, checkpoint, params, reader

    def window(self, m):
        acc, kap, lat, rot = self.params[m['lexical']]
        rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([1329, 11, m['lexical']])))
        n, L, A = len(m['slots']) - 1, len(m['outside']), m['actions']
        bx = m['speed'] * T + 0.5 * acc * T * T
        base = np.column_stack([bx, 0.5 * kap * bx * bx + lat * T])
        modes = base[None] + rng.normal(0.0, 1.0, (6, 1, 2)) * np.array([0.5, 0.4]) * (U ** 1.5)[None, :, None]
        s0 = rng.normal(0.0, 1.0, 6)
        amp = np.empty(A)
        amp[0] = 0.0
        amp[1:1 + n] = np.abs(rng.normal(0.0, 0.015, n))
        amp[1 + n:1 + n + n * L] = np.minimum(np.exp(rng.normal(math.log(0.025), 1.0, n * L)), 1.5)
        amp[1 + n + n * L:] = np.abs(rng.normal(0.0, 0.010, n))
        ang = rng.uniform(0.0, 2 * math.pi, A)
        pert = amp[:, None, None] * U[None, :, None] * np.column_stack([np.cos(ang), np.sin(ang)])[:, None, :]
        pert += rng.normal(0.0, 0.001, (A, 30, 2))
        pert[0] = 0.0
        scores = s0[None] + rng.normal(0.0, 0.12, (A, 6))
        scores[0] = s0
        world = (modes[None] + pert[:, None]) @ rot.T + m['origin']
        top = scores.argmax(1)
        keys = self.reader.menu(m['slots'], m['outside'], self.reader.MODELS['DenseTNT'])
        return [(key, world[i], scores[i], int(top[i])) for i, key in enumerate(keys)]


class Timers:
    def __init__(self):
        self.t, self.n = {}, {}

    def wrap(self, owner, name, label=None):
        fn = getattr(owner, name)
        label = label or name

        def timed(*a, **k):
            t0 = time.perf_counter()
            try:
                return fn(*a, **k)
            finally:
                self.t[label] = self.t.get(label, 0.0) + time.perf_counter() - t0
                self.n[label] = self.n.get(label, 0) + 1
        setattr(owner, name, timed)

    def take(self):
        out = {k: [self.n[k], round(v, 6)] for k, v in self.t.items()}
        self.t, self.n = {}, {}
        return out


def plain(x):
    if isinstance(x, dict):
        return {str(k): plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [plain(v) for v in x]
    if isinstance(x, np.generic):
        return x.item()
    if isinstance(x, np.ndarray):
        return x.tolist()
    return x


def main():
    tree = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2])
    N, NE, SUML, SUMN = (int(v) for v in sys.argv[3:7])
    limit = int(float(sys.argv[7]) * 2 ** 30)
    stream = out.open('x')

    def log(**data):
        line = json.dumps(plain(data), sort_keys=True)
        print(line, flush=True)
        print(line, file=stream, flush=True)
    wall0 = time.time()
    sys.path[:0] = [str(tree), str(tree / 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main')]
    import main_candidate_CL1318 as main
    from k6r3 import series19, targets19, orthogonal19, capture19
    import policies, projected
    r, common, draws = main.r, main.common, main.draws
    with open('/proc/cpuinfo') as f:
        cpu = next(line.split(':', 1)[1].strip() for line in f if line.startswith('model name'))
    rows = NE * 63 + 31 * SUML + (N - NE) + 2 * SUMN
    log(event='start', at=time.strftime('%Y-%m-%dT%H:%M:%S%z'), host=platform.node(), kernel=platform.release(),
        cpu=cpu, python=sys.version.split()[0], numpy=np.__version__, tree=str(tree),
        driver=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), N=N, NE=NE, SUML=SUML, SUMN=SUMN,
        rows=rows, limit=limit, scope='synthetic rows only, one process, CPU', bank='one bank shared by three seeds',
        threads={k: os.environ.get(k) for k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS')},
        loadavg=open('/proc/loadavg').read().split()[:3])
    threading.Thread(target=watchdog, args=(limit, log), daemon=True).start()
    rng = np.random.default_rng(1329)
    t0 = time.perf_counter()
    ordered, params = build_world(N, NE, SUML, SUMN, common, rng)
    assert sum(m['actions'] for m in ordered) == rows and sum(bool(m['outside']) for m in ordered) == NE
    log(event='world', seconds=time.perf_counter() - t0, status=status(),
        folds=np.bincount([m['fold'] for m in ordered], minlength=5),
        eligible_folds=np.bincount([m['fold'] for m in ordered if m['outside']], minlength=5),
        tiers=np.bincount([r.C.speed_tier(m['speed']) for m in ordered], minlength=3),
        L_quartiles=np.percentile([len(m['outside']) for m in ordered if m['outside']], [0, 25, 50, 75, 100]))
    timers = Timers()
    seeds = tuple(main.SEEDS)
    with ExitStack() as stack:
        t0 = time.perf_counter(); c0 = time.process_time()
        checkpoints = {s: hashlib.sha256(('k11 synthetic %d' % s).encode()).hexdigest() for s in seeds}
        first = targets19.Cache(main, ordered, Raw(seeds[0], checkpoints[seeds[0]], params, r), stack)
        bank = next(iter(first.raw.values())).bank
        STATE['bank'] = os.fstat(bank.fd).st_size
        inputs = {}
        cuts = np.quantile([m['speed'] for m in ordered], [i / 10 for i in range(1, 10)])
        for s in seeds:
            if s == seeds[0]:
                db = first
            else:
                db = object.__new__(targets19.Cache)
                db.seed, db.checkpoint, db.raw, db.bins, db.desc = s, checkpoints[s], first.raw, first.bins, first.desc
            table = dict(model='DenseTNT', seed=s, checkpoint=checkpoints[s], support=np.full(10, 50),
                         cuts=cuts, values=np.random.default_rng(s).normal(0.0, 0.01, (10, 30, 2)))
            assert r.training(table, 'DenseTNT', s, checkpoints[s]) is not None
            inputs[s] = db, dict(calibration=table)
        log(event='cache', seconds=time.perf_counter() - t0, cpu_seconds=time.process_time() - c0,
            bank_bytes=STATE['bank'], desc=first.desc, status=status(),
            note='one seed built; the candidate builds three, so its I is about three times this plus input checks')
        for owner, name in ((main, 'prepare'), (main, 'reconcile'), (main, 'profiles'), (main, 'swap_paths'),
                            (main, 'joint'), (r, 'score_prepared'), (r, 'ratios'), (r, 'fit'),
                            (r.items18, 'cl197_bootstrap'), (r.items18, 'usability_gate'),
                            (r.cl298_core, 'score_ext'), (draws, 'build_matrix'), (draws, 'matrix_digest'),
                            (projected, 'seed'), (projected, 'joint'), (policies, 'tables'),
                            (policies, 'second'), (policies, 'paired'), (policies.core, 'nested'),
                            (policies.core, 'setup_torch'), (capture19, 'retained_controls'),
                            (main.basis1308, 'combine'), (main, 'ws'), (main, 'average_ratios'), (main, 'align')):
            timers.wrap(owner, name, owner.__name__.split('.')[-1] + '.' + name)
        plan = series19.groups()
        key = plan[0]
        assert key == (1, 'P0', 0, 0)
        oracle = orthogonal19.Check(main, None)
        pin = hashlib.sha256(b'k11 synthetic binding').hexdigest()
        base = {}
        times, nested, marks = [], [], []
        ready = time.monotonic_ns()
        cpu_ready = time.process_time()

        def stamp(stage, start_ns=None, end_ns=None):
            if start_ns is None:
                times.append((stage, time.monotonic_ns() - ready))
                marks.append((stage, time.process_time() - cpu_ready, status(), timers.take()))
                log(event='stage', stage=stage, at_s=times[-1][1] / 1e9, cpu_s=marks[-1][1], status=marks[-1][2],
                    inside=marks[-1][3])
            else:
                nested.append((stage, start_ns - ready, end_ns - ready))
                log(event='nested', stage=stage, seconds=(end_ns - start_ns) / 1e9)
        result = series19.one(key, main, ordered, inputs, pin, base, oracle, stamp)
        end = time.monotonic_ns()
        cpu_end = time.process_time()
        tail = timers.take()
        # Same receipt arithmetic as runtime24 (canonical form and digest), kept in memory.
        t0 = time.perf_counter()
        scope = {}
        exec((tree / 'runtime24.py').read_text().split('class Execution:')[0], scope)
        value = scope['digest'](scope['canon'](result))
        record = json.dumps(dict(group=key, value=value), sort_keys=True, separators=(',', ':')).encode()
        receipt = time.perf_counter() - t0
        times.append(('receipt_checked', end - ready))
        cuts_ns = [0] + [ns for _, ns in times]
        assert cuts_ns == sorted(cuts_ns) and len(times) == 18
        assert [k for k, _ in times] == ["seed_start", "score_both", "controls", "cross", "independent"] * 3 + \
            ["joint_start", "joint_checked", "receipt_checked"]
        assert [v[0] for v in nested] == ["fit", "refit", "tap"] * 6
        spans = [(label, (ns - cuts_ns[j]) / 1e9) for j, (label, ns) in enumerate(times)]
        by = {}
        for label, sec in spans:
            by[label] = by.get(label, 0.0) + sec
        inner = {}
        for label, a, b in nested:
            inner[label] = inner.get(label, 0.0) + (b - a) / 1e9
        log(event='group', key=key, G_seconds=(end - ready) / 1e9, G_cpu_seconds=cpu_end - cpu_ready,
            receipt_seconds=receipt, receipt_bytes=len(record), spans=spans, by_stage=by,
            nested=[(label, (b - a) / 1e9) for label, a, b in nested], nested_total=inner, tail=tail,
            slowest_stage=max(by, key=by.get), slowest_nested=max(inner, key=inner.get))
        log(event='result', passing=result['passing'], choices={'%d|%s' % k: v for k, v in result['choices'].items()},
            cells={'%s|%s' % k: {m: [z.U, z.W0, z.g11, z.g10, z.g01, z.g00] for m, z in v.items()}
                   for k, v in result['cells'].items()},
            windows={str(s): v['windows'] for s, v in result['moves'].items()},
            note='synthetic values, no scientific meaning')
        STATE['stop'] = True
        s = status()
        log(event='memory', status=s, ru_maxrss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024,
            bank_bytes=STATE['bank'], peak_anon_plus_bank=max(STATE['peak'], s['RssAnon'] + STATE['bank']),
            three_bank_equivalent=max(STATE['peak'], s['RssAnon'] + STATE['bank']) + 2 * STATE['bank'],
            note='peak_anon_plus_bank is sampled every 2 s; three_bank_equivalent adds two more banks by arithmetic')
    log(event='end', wall_seconds=time.time() - wall0, at=time.strftime('%Y-%m-%dT%H:%M:%S%z'),
        loadavg=open('/proc/loadavg').read().split()[:3], complete=True)


if __name__ == '__main__':
    main()
