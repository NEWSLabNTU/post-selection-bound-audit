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


"""DenseTNT part of the pooled candidate-range bands (follows bandcore.py in one here-document; research 11,
2026-12-23).  Restricted account: the response goes only into the owner-only event folder on the PC.
Reads, each once: restricted/joint.json (the first read's joint, digest 3eef44c3... as admin_join_10587.txt line 20),
restricted/<seed>/seed.json (at the digest the joint's receipts name) and restricted/<seed>/actions.jsonl (at the
digest its seed.json names under 'rows'), under /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1.  From each private row
only 'id' and 'alignment' are used: the stored per-window values of statistics_core.candidate_alignment (reader_r2
lines 166 and 177).  Registered code: the run's own copy (code/.../dev35/womdr: draws build_matrix, matrix_digest and
ids_digest; items18 cl197_bootstrap) at the digests its FILES.json binds.  Checks per seed: identity (DenseTNT, T1,
seed), ordered list = census ok windows with ordered_ids_sha256, rows in that order, the draw-matrix record
bootstrap{seed, shape, sha} equal to the rebuilt matrix, then bandcore.seed_part."""
MODEL = 'DenseTNT'
ATTEMPT = 'DenseTNT-CL1330-T1-a01'
ID = ATTEMPT + '-bandx-r1'
ROOT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
JOINT_SHA = '3eef44c398b76c9c85f14d1d11a324d112554ff0f3e9b2185a1045398d46e1b4'
DEV = 'code/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
PINS = {'womdr/__init__.py': '4670e1564f1413c041abd5eb74f0c711deb2d88197ca93989881e49e33005fee',
        'womdr/common.py': '01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4',
        'womdr/draws.py': 'edc4aee1d9daab37eff39e51bbb8edecc86116e95ad5dfdb9976284e34c1ee90',
        'womdr/items18.py': '0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a'}
MATRIX_SEED = 20261115
ALLOWED = ('restricted/joint.json',) + tuple('restricted/%s/%s' % (s, n) for s in SEEDS
                                              for n in ('seed.json', 'actions.jsonl'))


def model_holds():
    s = {'joint', 'rows.alignment'}
    for x in SEEDS:
        s.update('seeds.%s.%s' % (x, f) for f in ('seed_sha256', 'seed', 'identity', 'ids', 'rows'))
    return s


def census_ids(d, k):
    c = d.get('census')
    need(type(c) is list and 0 < len(c) <= 10 ** 6 and
         all(type(x) is list and len(x) == 2 and type(x[0]) is str and type(x[1]) is bool for x in c), k + '.ids')
    ids = [w for w, ok in c if ok]
    need(len(set(ids)) == len(ids), k + '.ids')
    return ids


def private_rows(raw, ids, k):
    lines = raw.split(b'\n')
    need(lines[-1] == b'' and len(lines) - 1 == len(ids), k + '.rows')
    out = []
    for i, w in enumerate(ids):
        try:
            r = json.loads(lines[i])
        except Exception:
            raise Hold(k + '.rows') from None
        lines[i] = None
        need(type(r) is dict and r.get('id') == w and 'alignment' in r, k + '.rows')
        out.append(with_total(r['alignment'], 'rows.alignment'))
    return out


def extract(read, version):
    step('read')
    jraw = read('restricted/joint.json')
    need(sha(jraw) == JOINT_SHA, 'joint')
    j = parse(jraw, 'joint')
    need(type(j.get('receipts')) is dict and set(j['receipts']) == set(SEEDS), 'joint')
    step('code')
    draws, I8, _ = registered(ROOT + '/' + DEV, PINS, ('.',))
    import numpy as np
    mats = Matrices(draws)
    step('seeds')
    parts = {}
    for s in SEEDS:
        k = 'seeds.' + s
        b = read('restricted/%s/seed.json' % s)
        need(sha(b) == j['receipts'][s], k + '.seed_sha256')
        d = parse(b, k + '.seed')
        need(d.get('model') == MODEL and d.get('scope') == 'T1' and type(d.get('seed')) is int and d['seed'] == int(s),
             k + '.identity')
        ids = census_ids(d, k)
        need(d.get('ordered_ids_sha256') == draws.ids_digest(ids), k + '.ids')
        raw = read('restricted/%s/actions.jsonl' % s)
        need(sha(raw) == d.get('rows'), k + '.rows')
        rows = private_rows(raw, ids, k)
        del raw
        M, digest = mats(len(ids))
        need(d.get('bootstrap') == dict(seed=MATRIX_SEED, shape=list(M.shape), sha=digest), k + '.matrix')
        parts[s] = seed_part(np, I8, s, ids, rows, d.get('summary'), M, digest)
    return assemble(np, parts, dict(root=ROOT, joint_sha256=JOINT_SHA, numpy=version,
                                    stored='private rows: per-window candidate_alignment values'))

raise SystemExit(run('01db578ecc862abd9537b4c5b0aca24782fb858b5a7f954c7e5cda1ffdfb4c90'))
PY
