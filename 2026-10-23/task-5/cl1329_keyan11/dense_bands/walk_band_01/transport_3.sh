set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB - <<'PY'
"""Pooled candidate-range bands, shared core (DISPATCH_POOLED_BANDS_WOMD_20261223.md aed372f9...; research 11,
2026-12-23).  Sent to 241 as the first part of one here-document, followed by exactly one model part (band_dt.py,
band_ab.py or band_wf.py), which defines MODEL, ATTEMPT, ID, ROOT, ALLOWED, model_holds() and extract(read, version).
No execution on import.  Writes nothing on the host.  Reads no label and runs no model.

Per seed and flavour (raw: no fallback; abstain: with fallback), on the seed's ordered windows, the 14 per-window values
of statistics_core.candidate_alignment (stored, or recomputed by the model part from the stored per-action errors with
the registered function and the original window index) plus Uall-D = alignment_*_Uall - alignment_*_D:
 1. the registered reducer cl197_bootstrap runs once on these rows with the seed's M[0:2000] (E, H and Hcomb are set to
    1.0 in every row only because the reducer's fixed tail divides by them; those outputs are dropped).  For the 14
    stored keys: n, mean, median, q25 and q75 must equal the stored summary exactly, ci95 within 1e-9 mm (largest
    difference reported); a field the stored summary suppressed is not compared; a cell with support > 4 must carry
    mean and ci95;
 2. the replicate means of the eight differences (U1-D, U32-U1, Uall-U32, Uall-D per flavour) by the reducer's own
    lines; their 0.025/0.975 nanquantiles must equal the reducer's ci95 within 1e-9 mm;
 3. within the seed, the four differences of a flavour and its seven stored keys have one support (the same windows).
Any failure of 1-3 stops the run with the field name only (e.g. one seed's windows in another order fail 1).
Pooled, only when the three seeds hold one ordered window list and one draw matrix; otherwise the per-seed values stay
and the pooled part names the reason; with one list, a difference whose support is not the same window set in all three
seeds stops the run (pool.support).  Pooled point = equal-weight mean of the three seeds'
means; band = 0.025/0.975 nanquantiles of the row-wise mean of the three seeds' replicate means (rows of M[0:2000]
first, then the quantiles; never the mean of the three bands' ends); the pooled points of U1-D, U32-U1 and Uall-U32
must add up to the pooled Uall-D within 1e-9 mm, else stop.  Support <= 4: count only (the readers' small-cell rule).
Version r1 (research 11, 2026-12-23)."""
import hashlib
import importlib
import json
import math
import os
import re
import stat
import sys
from pathlib import Path

PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PY_SHA = '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
NUMPY = {'__init__.py': '6ae17b070c0f70a8e3cad89a510a256942e5a1f37ea5feb120cec167ed2a6236',
         '_core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so':
             'c634eaf05367af02b815cf3d2020fbeee9b47426af1fe26cf3189e4798932dc5'}
UID = 1000090
SEEDS = ('20261006', '20261007', '20261008')
FLAVOURS = ('raw', 'abstain')
PARTS = ('D', 'U1', 'U32', 'Uall', 'U1_minus_D', 'U32_minus_U1', 'Uall_minus_U32')
DIFFS = ('U1_minus_D', 'U32_minus_U1', 'Uall_minus_U32', 'Uall_minus_D')
STORED = tuple('alignment_%s_%s' % (f, p) for f in FLAVOURS for p in PARTS)
DKEYS = tuple('alignment_%s_%s' % (f, x) for f in FLAVOURS for x in DIFFS)
TAIL = ('E', 'H', 'Hcomb')
QUANT = ('mean', 'median', 'q25', 'q75')
TOL = 1e-9
SMALL = 4
CORE_STEPS = ('start', 'read', 'code', 'seeds', 'pool', 'output')
STEP = ['start']


class Hold(Exception):
    pass


def step(name):
    STEP[0] = name


def need(ok, field):
    if not ok:
        raise Hold(field)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def canon(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=True, allow_nan=False, separators=(',', ':')).encode('ascii')


def parse(b, field):
    def unique(pairs):
        obj = dict(pairs)
        need(len(obj) == len(pairs), field)
        return obj
    try:
        obj = json.loads(b.decode('utf8'), object_pairs_hook=unique)
    except Hold:
        raise
    except Exception:
        raise Hold(field) from None
    need(type(obj) is dict, field)
    return obj


# ------------------------------------------------------------------------------------------- host, files, code
def host():
    import pwd
    import socket
    need(__debug__ and sys.flags.isolated and sys.dont_write_bytecode and
         socket.gethostname() == 'newslab-server-241' and os.getuid() == os.geteuid() == UID and
         pwd.getpwuid(UID).pw_name == 'thsxw', 'host')


def interpreter():
    need(sys.executable == PY and sha(Path(PY).resolve(strict=True).read_bytes()) == PY_SHA, 'interpreter')
    need(os.environ.get('CUDA_VISIBLE_DEVICES') == '' and
         all(os.environ.get(k) == '1' for k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS')),
         'interpreter')
    import numpy
    p = Path(numpy.__file__).resolve()
    for rel, h in NUMPY.items():
        need(sha((p.parent / rel).read_bytes()) == h, 'numpy')
    return numpy.__version__


def directory(st):
    need(stat.S_ISDIR(st.st_mode) and st.st_uid == UID and stat.S_IMODE(st.st_mode) & 0o077 == 0, 'directory')


def regular(st):
    need(stat.S_ISREG(st.st_mode) and st.st_uid == UID and st.st_nlink == 1 and
         stat.S_IMODE(st.st_mode) & 0o077 == 0 and st.st_size > 0, 'file')
    return st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns


def real(p, field):
    need(p.resolve(strict=True) == p, field)
    return p


class Reader:
    """Each allowed file at most once, by a path without links, owner-only; metadata compared before and after."""

    def __init__(self, root, allowed, limit=1 << 30):
        self.root = real(Path(root), 'directory')
        directory(self.root.lstat())
        self.allowed, self.limit, self.seen = frozenset(allowed), limit, set()

    def __call__(self, rel):
        need(rel in self.allowed and rel not in self.seen, 'path')
        self.seen.add(rel)
        p = self.root / rel
        q = p.parent
        while q != self.root:
            directory(real(q, 'directory').lstat())
            q = q.parent
        real(p, 'file')
        before = regular(p.lstat())
        need(before[2] <= self.limit, 'size')
        with open(p, 'rb') as src:
            need(regular(os.fstat(src.fileno())) == before, 'file')
            b = src.read(before[2] + 1)
        need(len(b) == before[2] and regular(p.lstat()) == before, 'file')
        return b


def registered(base, pins, paths):
    """Check every pinned file of a deployed code folder, then import draws and items18 (package womdr) and, when
    pinned, statistics_core (flat, from frozen/); each loaded module must come from that folder."""
    base = real(Path(base), 'code')
    for rel, h in pins.items():
        need(sha(real(base / rel, 'code').read_bytes()) == h, 'code')
    need(not any(n == 'womdr' or n.startswith('womdr.') or n == 'statistics_core' for n in sys.modules), 'code')
    for rel in reversed(paths):
        sys.path.insert(0, str(base / rel))
    draws = importlib.import_module('womdr.draws')
    I8 = importlib.import_module('womdr.items18')
    loaded = [(draws, 'womdr/draws.py'), (I8, 'womdr/items18.py'), (sys.modules['womdr.common'], 'womdr/common.py')]
    SC = None
    if 'frozen/statistics_core.py' in pins:
        SC = importlib.import_module('statistics_core')
        loaded.append((SC, 'frozen/statistics_core.py'))
        for name in ('cl155_posthoc', 'cl172_analysis'):
            loaded.append((sys.modules[name], 'frozen/%s.py' % name))
    for m, rel in loaded:
        need(rel in pins and Path(m.__file__).resolve() == (base / rel).resolve(), 'code')
    # every module imported from the folder (the helpers statistics_core pulls in included) is a pinned file
    for m in list(sys.modules.values()):
        f = getattr(m, '__file__', None)
        if f and base in Path(f).resolve().parents:
            need(Path(f).resolve().relative_to(base).as_posix() in pins, 'code')
    return draws, I8, SC


class Matrices:
    """M = draws.build_matrix(n), once per n, with its registered digest."""

    def __init__(self, draws):
        self.draws, self.cache = draws, {}

    def __call__(self, n):
        if n not in self.cache:
            M = self.draws.build_matrix(n)
            self.cache[n] = (M, self.draws.matrix_digest(M))
        return self.cache[n]


# ------------------------------------------------------------------------------------------- per-window rows
def with_total(a, field):
    """Stored or recomputed alignment dict of one window -> row with the 14 keys (or none) and Uall-D per flavour."""
    need(type(a) is dict and set(a) in (set(), set(STORED)), field)
    row = {}
    for k, v in a.items():
        need(type(v) in (int, float) and not isinstance(v, bool) and math.isfinite(v), field)
        row[k] = float(v)
    if row:
        for f in FLAVOURS:
            row['alignment_%s_Uall_minus_D' % f] = row['alignment_%s_Uall' % f] - row['alignment_%s_D' % f]
    return row


def recompute(np, SC, J, n_occ, L, width, k):
    """window_row_items18's lines for D and deletions (width = 14 for AutoBot, 31 for Wayformer), then the registered
    candidate_alignment with the original window index k."""
    J = np.asarray(J, dtype=np.float64)
    deletions = J[0] - J[1:1 + n_occ]
    D = (J[0] - J[1 + n_occ:]).reshape(width, L) if L else np.zeros((width, 0))
    return SC.candidate_alignment(D, deletions, k)


# ------------------------------------------------------------------------------------------- per seed
def replicates(np, rows, keys, P):
    """items18.cl197_bootstrap's own lines: replicate means of each key over the rows of P."""
    N = len(rows)
    values = np.array([[np.nan if r.get(k) is None else r[k] for k in keys] for r in rows], float)
    counts = np.array([np.bincount(idx, minlength=N) for idx in P], dtype=float)
    finite = np.isfinite(values)
    den = counts @ finite.astype(float)
    with np.errstate(divide='ignore', invalid='ignore'):
        boot = (counts @ np.nan_to_num(values, nan=0)) / den
    return finite, boot


def seed_part(np, I8, label, ids, rows, stored, M, digest):
    """Reproduce the seed's stored cells, then its replicate means; returns the seed's part."""
    k = 'seeds.' + label
    N = len(rows)
    need(N == len(ids) > SMALL and M.shape == (20000, N), k + '.matrix')
    P = M[:2000]
    st = I8.cl197_bootstrap([dict(r, **dict.fromkeys(TAIL, 1.0)) for r in rows], P)
    need(type(stored) is dict, k + '.summary')
    worst = 0.0
    for key in STORED:
        got, have = st.get(key), stored.get(key)
        need(type(got) is dict and type(have) is dict and type(have.get('n')) is int and have['n'] == got['n'],
             k + '.reproduce')
        if got['n'] == 0:
            continue
        if got['n'] > SMALL:
            need(all(f in have for f in QUANT + ('ci95',)), k + '.reproduce')
        for f in QUANT:
            if f in have:
                need(have[f] == got[f], k + '.reproduce')
        if 'ci95' in have:
            need(type(have['ci95']) is list and len(have['ci95']) == 2 and
                 all(type(x) is float for x in have['ci95']), k + '.reproduce')
            worst = max([worst] + [abs(x - y) for x, y in zip(have['ci95'], got['ci95'])])
    need(worst <= TOL, k + '.reproduce')
    finite, boot = replicates(np, rows, DKEYS, P)
    worst2 = 0.0
    cells = {}
    for j, key in enumerate(DKEYS):
        n = int(finite[:, j].sum())
        need(n == st[key]['n'], k + '.replicates')
        if n:
            lo, hi = np.nanquantile(boot[:, j], [.025, .975])
            worst2 = max(worst2, abs(float(lo) - st[key]['ci95'][0]), abs(float(hi) - st[key]['ci95'][1]))
        cells[key] = {'n': n} if n <= SMALL else dict(n=n, mean=st[key]['mean'], ci95=st[key]['ci95'])
    need(worst2 <= TOL, k + '.replicates')
    for f in FLAVOURS:
        masks = [finite[:, j] for j, key in enumerate(DKEYS) if key.startswith('alignment_%s_' % f)]
        masks += [np.array([key in r for r in rows]) for key in STORED if key.startswith('alignment_%s_' % f)]
        need(all((m == masks[0]).all() for m in masks), k + '.support')
    return dict(ids=list(ids), N=N, finite=finite, boot=boot, cells=cells, matrix=digest,
                aligned=int(finite[:, 0].sum()),
                reproduce=dict(stored_keys=len(STORED), ci95_largest_difference=worst,
                               replicate_band_largest_difference=worst2))


def pool(np, parts):
    first = parts[SEEDS[0]]
    reasons = []
    if any(parts[s]['ids'] != first['ids'] for s in SEEDS[1:]):
        reasons.append('ordered window lists differ')
    if any(parts[s]['matrix'] != first['matrix'] for s in SEEDS[1:]):
        reasons.append('draw matrices differ')
    if reasons:
        return dict(status='not pooled', reasons=reasons)
    # one window list, one matrix: each difference must then have one support in all three seeds
    need(all((parts[s]['finite'] == first['finite']).all() for s in SEEDS[1:]), 'pool.support')
    cells = {}
    for j, key in enumerate(DKEYS):
        n = int(first['finite'][:, j].sum())
        if n <= SMALL:
            cells[key] = {'n': n}
            continue
        point = math.fsum(parts[s]['cells'][key]['mean'] for s in SEEDS) / len(SEEDS)
        rowmean = np.mean(np.stack([parts[s]['boot'][:, j] for s in SEEDS]), axis=0)
        lo, hi = np.nanquantile(rowmean, [.025, .975])
        cells[key] = dict(n=n, point=point, band=[float(lo), float(hi)])
    for f in FLAVOURS:
        names = ['alignment_%s_%s' % (f, x) for x in DIFFS]
        if all('point' in cells[x] for x in names):
            need(abs(math.fsum(cells[x]['point'] for x in names[:3]) - cells[names[3]]['point']) <= TOL,
                 'pool.additive')
    return dict(status='pooled', cells=cells, windows=first['N'], aligned=first['aligned'])


def assemble(np, parts, source):
    step('pool')
    pooled = pool(np, parts)
    return dict(model=MODEL, source=source, pooled=pooled,
                seeds={s: dict(windows=parts[s]['N'], aligned=parts[s]['aligned'], cells=parts[s]['cells'],
                               matrix_sha256=parts[s]['matrix'], reproduce=parts[s]['reproduce']) for s in SEEDS},
                ordered_ids_same=all(parts[s]['ids'] == parts[SEEDS[0]]['ids'] for s in SEEDS))


# ------------------------------------------------------------------------------------------- entry
def holds():
    s = {'schema', 'host', 'interpreter', 'numpy', 'file', 'directory', 'path', 'size', 'code', 'pool.additive',
         'pool.support', 'output'}
    s.update('schema.' + x for x in CORE_STEPS)
    for x in SEEDS:
        k = 'seeds.' + x
        s.update({k + '.matrix', k + '.summary', k + '.reproduce', k + '.replicates', k + '.support'})
    return s | model_holds()


def run(binding):
    field = 'schema'
    try:
        need(type(binding) is str and re.fullmatch('[a-f0-9]{64}', binding), 'schema')
        host()
        version = interpreter()
        read = Reader(ROOT, ALLOWED)
        data = extract(read, version)
        step('output')
        need(read.seen == set(ALLOWED), 'path')
        out = canon(dict(extraction=ID, attempt=ATTEMPT, binding=binding, groups=data))
        need(len(out) <= 262144, 'output')
    except Hold as e:
        field = e.args[0]
    except Exception:
        field = 'schema.' + STEP[0]
    else:
        sys.stdout.buffer.write(b'BAND ' + out + b'\n')
        return 0
    sys.stdout.buffer.write(b'HOLD ' + field.encode('ascii') + b'\n')
    return 1


"""Wayformer part of the pooled candidate-range bands (follows bandcore.py in one here-document; research 11,
2026-12-23).  The Wayformer WOMD first read (CL1313 attempt a01, all three seeds passed).
Reads, each once: WF-MAIN-CL1313-0{6,7,8}-a01/private/REDUCED.bin under /home/thsxw/WF-MAIN-CL1313-a01, the private
reduction the read wrote (wf16/reduced.py pack: (seed, draw16, prelog, gate and W fields, loss, pair, stats, mu,
receipt, rows, arms, b7)).  Decoded by a copy of wf16/reduced.py load (no pickle).  Used: seed, draw16 = (roster pin,
numpy version, digest of the whole draw matrix, digest of its first 2000 rows; parent.py matrix_proof), the gate, b7
(ordered window ids, the read's own order), rows (slots, outs, per-action Top-1 ADE J, ...; reduced.py pack lines 69-70,
J = native.losses(...).J) and stats (the read's own items18_k31.cl197_bootstrap output on these windows with
shared[:2000]; native.py line 131, paper_r2.py line 68).  Per window i (its position in the ordered list, main.py line
40): m = number of filled slots minus 1, L = number of outs (native.py line 72), items18_k31 lines 79-80
deletions = J[0]-J[1:1+m], D = (J[0]-J[1+m:]).reshape(31, L), then the registered statistics_core.candidate_alignment
(D, deletions, i) (line 92).  Code: the AutoBot deploy dev35 (frozen statistics_core ccbc5d38, which the Wayformer copy
readers39/statistics_core.py f1e09120 equals except its two relative import lines; items18 0d06e9c3, whose
cl197_bootstrap lines equal those of items18_k31; womdr draws), every imported file pinned; the reproduce check of the
stored stats is the test that the recompute matches what the read computed."""
import struct
MODEL = 'Wayformer'
ATTEMPT = 'WF-MAIN-CL1313-a01'
ID = 'Wayformer-WOMD-CL1313-bandx-r1'
ROOT = '/home/thsxw/WF-MAIN-CL1313-a01'
DEPLOY = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35'
WIDTH = 31
N = 5858
PINS = {'womdr/__init__.py': '4670e1564f1413c041abd5eb74f0c711deb2d88197ca93989881e49e33005fee',
        'womdr/common.py': '01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4',
        'womdr/draws.py': '526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85',
        'womdr/items18.py': '0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a',
        'frozen/statistics_core.py': 'ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c',
        'frozen/cl155_posthoc.py': '4ae24d7d31d4bcfb439c609bb118b48a79329ebad95acb7bfdeb146875495640',
        'frozen/cl172_analysis.py': '60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f',
        'frozen/cl172_sampler.py': 'e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08',
        'cl131/__init__.py': '989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126',
        'cl131/cache_build.py': 'b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3',
        'cl131/ledger.py': '45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5',
        'cl131/scoring.py': '3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231',
        'cl131/semantics.py': 'ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289',
        'cl131/common.py': '26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa',
        'cl131/model_adapter.py': '24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb',
        'cl131/native_rows.py': 'a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa'}
FILES = {s: 'WF-MAIN-CL1313-%s-a01/private/REDUCED.bin' % s[-2:] for s in SEEDS}
ALLOWED = tuple(FILES[s] for s in SEEDS)


def model_holds():
    s = {'reduced', 'rows.alignment', 'draw'}
    for x in SEEDS:
        s.update('seeds.%s.%s' % (x, f) for f in ('identity', 'ids', 'rows', 'draw'))
    return s


def load(np, data):
    """wf16/reduced.py load, with this program's need() (field 'reduced')."""
    def ok(c):
        need(c, 'reduced')
    size = struct.unpack('>Q', data[:8])[0]
    pos = 8 + size
    ok(pos <= len(data))

    def dec(x):
        nonlocal pos
        if type(x) != list:
            ok(x is None or type(x) in (str, bool, int) or (type(x) == float and math.isfinite(x)))
            return x
        if x[0] == 'a':
            _, d, shape = x
            dtype = np.dtype(d)
            ok(dtype.kind in 'fiub' and all(type(i) == int and i >= 0 for i in shape))
            n = math.prod(shape)
            end = pos + dtype.itemsize * n
            ok(end <= len(data))
            a = np.frombuffer(data, dtype=dtype, count=n, offset=pos).reshape(shape).copy()
            pos = end
            ok(not np.isinf(a).any())
            return a
        tag, items = x
        if tag == 'map':
            out = {}
            for key, v in items:
                k = dec(key)
                ok(k not in out)
                out[k] = dec(v)
            return out
        ok(tag in ('t', 'l'))
        return (list if tag == 'l' else tuple)(map(dec, items))
    try:
        head = json.loads(data[8:pos])
    except Exception:
        raise Hold('reduced') from None
    z = dec(head)
    ok(pos == len(data))
    return z


def extract(read, version):
    step('code')
    draws, I8, SC = registered(DEPLOY, PINS, ('.', 'frozen'))
    import numpy as np
    M, digest = Matrices(draws)(N)
    first = sha(np.ascontiguousarray(M[:2000], dtype='<i8').tobytes())
    step('seeds')
    parts, draw = {}, {}
    for s in SEEDS:
        k = 'seeds.' + s
        step('read')
        z = load(np, read(FILES[s]))
        step('seeds')
        need(type(z) is tuple and len(z) == 12, 'reduced')
        seed, d, prelog, gate, loss, pair, stats, mu, receipt, rows, arms, b7 = z
        del z
        need(seed == int(s) and type(gate) is dict and type(gate.get('gate')) is dict and
             gate['gate'].get('pass') is True and type(rows) is list and type(b7) in (list, tuple), k + '.identity')
        need(type(d) is tuple and len(d) == 4 and all(type(x) is str for x in d) and d[2] == digest and
             d[3] == first, k + '.draw')
        draw[s] = d
        ids = [t[0] if type(t) is tuple and len(t) == 6 else None for t in b7]
        need(len(ids) == len(rows) == N and len(set(ids)) == N and all(type(w) is str for w in ids), k + '.ids')
        out = []
        for i, (t, r) in enumerate(zip(b7, rows)):
            need(type(r) is tuple and len(r) == 6, k + '.rows')
            slots, outs, J = r[0], r[1], r[2]
            need(type(slots) in (list, tuple) and type(outs) in (list, tuple) and type(J) is np.ndarray and
                 J.dtype == np.float64 and J.ndim == 1 and bool(np.isfinite(J).all()), k + '.rows')
            m = sum(x is not None for x in slots) - 1
            L = len(outs)
            need(m >= 0 and t[1] == L and len(J) == 1 + m + WIDTH * L, k + '.rows')
            out.append(with_total(recompute(np, SC, J, m, L, WIDTH, i), 'rows.alignment'))
        del rows, arms, loss
        parts[s] = seed_part(np, I8, s, ids, out, stats, M, digest)
    need(all(draw[s] == draw[SEEDS[0]] for s in SEEDS), 'draw')
    return assemble(np, parts, dict(root=ROOT, numpy=version, width=WIDTH, read_numpy=draw[SEEDS[0]][1],
                                    stored='per-action Top-1 ADE in REDUCED.bin rows; alignment recomputed'))

raise SystemExit(run('f22d34a9e40a41a66ae46246d288a37bf0a5f93e31475e2efcf02ee210640781'))
PY
