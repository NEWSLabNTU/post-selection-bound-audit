"""Pooled candidate-range bands for DenseTNT-CL1330-T1-a01 (DISPATCH_POOLED_BANDS_WOMD_20261223.md, aed372f9...;
research 11, 2026-12-23).  No execution on import.  Writes nothing on the host.  Reads no label.

Reads, each once, by a path without links: restricted/joint.json (pinned digest 3eef44c3..., the first read's joint),
the three restricted/<seed>/seed.json (each at the digest the joint's receipts name) and the three
restricted/<seed>/actions.jsonl (each at the digest its seed.json names under 'rows').  From each private row only
'id' and 'alignment' are used: the per-window values of statistics_core.candidate_alignment (14 keys, present only for
windows with at least 32 candidates), written by reader_r2 (public["alignment"]).  Registered code from the run's
own deployment (ROOT/code, pinned digests): womdr/draws.py build_matrix and matrix_digest (the shared draw matrix M,
whose digest each seed.json records), womdr/items18.py cl197_bootstrap (the registered reducer, M[0:2000]).

Per seed and per flavour (raw: no fallback; abstain: with fallback), the four differences U1-D, U32-U1, Uall-U32 (the
stored per-window keys) and Uall-D (per window alignment_*_Uall - alignment_*_D):
  1. the registered reducer cl197_bootstrap runs once on the seed's rows (each row: its 14 stored keys, the two Uall-D
     values, and E, H, Hcomb set to 1.0 only because the reducer's fixed tail divides by them; those outputs are
     dropped); for the 14 stored keys its n, mean, ci95, median, q25 and q75 must equal the seed.json summary (n,
     median, quartiles and mean exactly; ci95 within 1e-9 mm, the reported largest difference);
  2. the replicate means of the eight differences are formed by the reducer's own lines (counts of each row of
     M[0:2000], counts @ values / counts @ finite) and their 0.025/0.975 nanquantiles must equal the reducer's ci95;
Then, only if the three ordered window lists (census, ok windows, ordered_ids_sha256), the draw-matrix records and
the support of every difference are identical across the three seeds, and within each seed the four differences have
one support: pooled point = equal-weight mean of the three seeds' means; pooled band = 0.025/0.975 nanquantiles of the
row-wise mean of the three seeds' replicate means; the pooled points of U1-D, U32-U1 and Uall-U32 must add up to the
pooled Uall-D within 1e-9 mm.  A cell with support <= 4 keeps only its n (the reader's small-cell rule).
Any identity, digest or list mismatch stops with the field name only."""
import hashlib
import importlib.util
import json
import math
import os
import re
import stat
import sys
from pathlib import Path

ATTEMPT = 'DenseTNT-CL1330-T1-a01'
ID = ATTEMPT + '-bandx-r1'
ROOT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
JOINT_SHA = '3eef44c398b76c9c85f14d1d11a324d112554ff0f3e9b2185a1045398d46e1b4'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PY_SHA = '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
NUMPY = {'__init__.py': '6ae17b070c0f70a8e3cad89a510a256942e5a1f37ea5feb120cec167ed2a6236',
         '_core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so':
             'c634eaf05367af02b815cf3d2020fbeee9b47426af1fe26cf3189e4798932dc5'}
DEV = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
MODS = {'womdr/__init__.py': '4670e1564f1413c041abd5eb74f0c711deb2d88197ca93989881e49e33005fee',
        'womdr/common.py': '01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4',
        'womdr/draws.py': 'edc4aee1d9daab37eff39e51bbb8edecc86116e95ad5dfdb9976284e34c1ee90',
        'womdr/items18.py': '0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a'}
SEEDS = ('20261006', '20261007', '20261008')
FLAVOURS = ('raw', 'abstain')
PARTS = ('D', 'U1', 'U32', 'Uall', 'U1_minus_D', 'U32_minus_U1', 'Uall_minus_U32')
DIFFS = ('U1_minus_D', 'U32_minus_U1', 'Uall_minus_U32', 'Uall_minus_D')
STORED = tuple('alignment_%s_%s' % (f, p) for f in FLAVOURS for p in PARTS)
TAIL = ('E', 'H', 'Hcomb')
UID = 1000090
TOL = 1e-9
ALLOWED = ('restricted/joint.json',) + tuple('restricted/%s/%s' % (s, n) for s in SEEDS
                                              for n in ('seed.json', 'actions.jsonl'))


class Hold(Exception):
    pass


STEPS = ('start', 'read', 'code', 'seeds', 'reduce', 'pool', 'output')
STEP = ['start']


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
    except Exception:
        raise Hold(field) from None
    need(type(obj) is dict, field)
    return obj


# ------------------------------------------------------------------------------------- host and files (as joinx_r2)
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


def directory(st, field='directory'):
    need(stat.S_ISDIR(st.st_mode) and st.st_uid == UID and stat.S_IMODE(st.st_mode) & 0o077 == 0, field)


def regular(st, field='file'):
    need(stat.S_ISREG(st.st_mode) and st.st_uid == UID and st.st_nlink == 1 and
         stat.S_IMODE(st.st_mode) & 0o077 == 0 and st.st_size > 0, field)
    return st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns


def real(p, field):
    need(p.resolve(strict=True) == p, field)
    return p


class Reader:
    """Each allowed file once, by a path without links; metadata compared before and after the read."""

    def __init__(self, root):
        self.root = real(Path(root), 'directory')
        self.seen = set()

    def __call__(self, rel):
        need(rel in ALLOWED and rel not in self.seen, 'path')
        self.seen.add(rel)
        p = self.root / rel
        q = p.parent
        while q != self.root:
            directory(real(q, 'directory').lstat())
            q = q.parent
        real(p, 'file')
        before = regular(p.lstat())
        need(before[2] <= 1024 * 1024 * 1024, 'size')
        with open(p, 'rb') as src:
            need(regular(os.fstat(src.fileno())) == before, 'file')
            b = src.read(before[2] + 1)
        need(len(b) == before[2] and regular(p.lstat()) == before, 'file')
        return b


def code():
    """draws (package womdr) and items18 of the run's own deployment, each module at its pinned digest."""
    base = real(Path(ROOT) / 'code' / DEV, 'code')
    for rel, h in MODS.items():
        need(sha(real(base / rel, 'code').read_bytes()) == h, 'code')
    need('womdr' not in sys.modules, 'code')
    sys.path.insert(0, str(base))
    from womdr import draws
    spec = importlib.util.spec_from_file_location('items18_bandx', str(base / 'womdr/items18.py'))
    I8 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(I8)
    for m, rel in ((draws, 'womdr/draws.py'), (sys.modules['womdr.common'], 'womdr/common.py'), (I8, 'womdr/items18.py')):
        need(Path(m.__file__).resolve() == (base / rel).resolve(), 'code')
    return draws, I8


# ------------------------------------------------------------------------------------- per seed
def windows(d):
    c = d.get('census')
    need(type(c) is list and 0 < len(c) <= 10 ** 6 and
         all(type(x) is list and len(x) == 2 and type(x[0]) is str and type(x[1]) is bool for x in c), 'roster')
    return [w for w, ok in c if ok]


def values_of(raw, ids):
    """[{14 stored keys present in the row's alignment, + Uall_minus_D per flavour}] in row order."""
    lines = raw.split(b'\n')
    need(lines[-1] == b'' and len(lines) - 1 == len(ids), 'rows')
    out = []
    for i, line in enumerate(lines[:-1]):
        r = json.loads(line)
        need(type(r) is dict and r.get('id') == ids[i] and type(r.get('alignment')) is dict, 'rows')
        a = r['alignment']
        need(set(a) in (set(), set(STORED)), 'rows.alignment')
        row = {}
        for k, v in a.items():
            need(type(v) in (int, float) and math.isfinite(v), 'rows.alignment')
            row[k] = float(v)
        if a:
            for f in FLAVOURS:
                row['alignment_%s_Uall_minus_D' % f] = row['alignment_%s_Uall' % f] - row['alignment_%s_D' % f]
        out.append(row)
    return out


def replicates(np, rows, keys, P):
    """The reducer's own lines (items18.cl197_bootstrap): replicate means of each key over the rows of P."""
    N = len(rows)
    values = np.array([[np.nan if r.get(k) is None else r[k] for k in keys] for r in rows], float)
    counts = np.array([np.bincount(idx, minlength=N) for idx in P], dtype=float)
    finite = np.isfinite(values)
    den = counts @ finite.astype(float)
    with np.errstate(divide='ignore', invalid='ignore'):
        boot = (counts @ np.nan_to_num(values, nan=0)) / den
    return values, finite, boot


def seed_part(np, draws, I8, s, d, raw, jg):
    k = 'seeds.' + s
    ids = windows(d)
    need(d.get('model') == 'DenseTNT' and d.get('seed') == int(s) and d.get('scope') == 'T1', k + '.identity')
    need(d.get('ordered_ids_sha256') == draws.ids_digest(ids) if hasattr(draws, 'ids_digest') else True, k + '.ids')
    need(sha(raw) == d.get('rows'), k + '.rows')
    rows = values_of(raw, ids)
    N = len(rows)
    M = draws.build_matrix(N)
    b = d.get('bootstrap')
    need(type(b) is dict and b.get('sha') == draws.matrix_digest(M) and b.get('shape') == list(M.shape), k + '.matrix')
    P = M[:2000]
    # 1. the registered reducer on the seed's rows; compare with the stored summary
    st = I8.cl197_bootstrap([dict(r, **dict.fromkeys(TAIL, 1.0)) for r in rows], P)
    summ = d.get('summary')
    need(type(summ) is dict, k + '.summary')
    worst = 0.0
    for key in STORED:
        got, have = st[key], summ.get(key)
        need(type(have) is dict and have.get('n') == got['n'], k + '.reproduce')
        if set(have) == {'n'}:
            need(got['n'] <= 4, k + '.reproduce')
            continue
        for f in ('mean', 'median', 'q25', 'q75'):
            need(have.get(f) == got[f], k + '.reproduce')
        need(type(have.get('ci95')) is list and len(have['ci95']) == 2, k + '.reproduce')
        for x, y in zip(have['ci95'], got['ci95']):
            worst = max(worst, abs(x - y))
    need(worst <= TOL, k + '.reproduce')
    # 2. replicate means of the eight differences by the reducer's lines; their band must be the reducer's
    keys = tuple('alignment_%s_%s' % (f, x) for f in FLAVOURS for x in DIFFS)
    values, finite, boot = replicates(np, rows, keys, P)
    worst2 = 0.0
    cells = {}
    for j, key in enumerate(keys):
        lo, hi = np.nanquantile(boot[:, j], [.025, .975]) if finite[:, j].any() else (None, None)
        if finite[:, j].any():
            worst2 = max(worst2, abs(lo - st[key]['ci95'][0]), abs(hi - st[key]['ci95'][1]))
        n = int(finite[:, j].sum())
        cells[key] = {'n': n} if n <= 4 else dict(n=n, mean=st[key]['mean'], ci95=st[key]['ci95'])
    need(worst2 <= TOL, k + '.replicates')
    supports = {f: [finite[:, j] for j, key in enumerate(keys) if key.startswith('alignment_' + f + '_')]
                for f in FLAVOURS}
    for f in FLAVOURS:
        need(all((m == supports[f][0]).all() for m in supports[f]), k + '.support')
    return dict(ids=ids, N=N, boot=boot, finite=finite, keys=keys, cells=cells, bootstrap=b,
                reproduce=dict(stored_keys=len(STORED), ci95_largest_difference=worst,
                               replicate_band_largest_difference=worst2))


def pool(np, parts):
    first = parts[SEEDS[0]]
    for s in SEEDS[1:]:
        p = parts[s]
        need(p['ids'] == first['ids'], 'pool.roster')
        need(p['bootstrap'] == first['bootstrap'], 'pool.matrix')
        need((p['finite'] == first['finite']).all(), 'pool.support')
    keys = first['keys']
    out = {}
    for j, key in enumerate(keys):
        n = int(first['finite'][:, j].sum())
        if n <= 4:
            out[key] = {'n': n}
            continue
        point = math.fsum(parts[s]['cells'][key]['mean'] for s in SEEDS) / 3
        rows = np.mean(np.stack([parts[s]['boot'][:, j] for s in SEEDS]), axis=0)
        lo, hi = np.nanquantile(rows, [.025, .975])
        out[key] = dict(n=n, point=point, band=[float(lo), float(hi)])
    for f in FLAVOURS:
        names = ['alignment_%s_%s' % (f, x) for x in DIFFS]
        if all('point' in out[x] for x in names):
            need(abs(sum(out[x]['point'] for x in names[:3]) - out[names[3]]['point']) <= TOL, 'pool.additive')
    return out


def extract(read, binding, version):
    step('read')
    jraw = read('restricted/joint.json')
    need(sha(jraw) == JOINT_SHA, 'joint')
    j = parse(jraw, 'joint')
    need(type(j.get('receipts')) is dict and set(j['receipts']) == set(SEEDS), 'joint')
    docs, raws = {}, {}
    for s in SEEDS:
        b = read('restricted/%s/seed.json' % s)
        need(sha(b) == j['receipts'][s], 'seeds.' + s + '.seed_sha256')
        docs[s] = parse(b, 'seeds.' + s + '.seed')
        raws[s] = read('restricted/%s/actions.jsonl' % s)
    step('code')
    draws, I8 = code()
    import numpy as np
    step('seeds')
    parts = {s: seed_part(np, draws, I8, s, docs[s], raws[s], j) for s in SEEDS}
    del raws
    step('pool')
    pooled = pool(np, parts)
    return dict(seeds={s: dict(windows=parts[s]['N'], cells=parts[s]['cells'], reproduce=parts[s]['reproduce'])
                       for s in SEEDS},
                pooled=pooled, roster=dict(windows=parts[SEEDS[0]]['N'], same_across_seeds=True),
                source=dict(root=ROOT, joint_sha256=JOINT_SHA, numpy=version,
                            reducer='womdr/items18.py cl197_bootstrap (M[0:2000])',
                            band='0.025/0.975 nanquantiles of the row-wise mean of the three seeds replicate means'))


def holds():
    s = {'schema', 'host', 'interpreter', 'numpy', 'file', 'directory', 'path', 'size', 'joint', 'code', 'roster',
         'rows', 'rows.alignment', 'pool.roster', 'pool.matrix', 'pool.support', 'pool.additive', 'output'}
    s.update('schema.' + x for x in STEPS)
    for x in SEEDS:
        k = 'seeds.' + x
        s.update({k + '.seed_sha256', k + '.seed', k + '.identity', k + '.ids', k + '.rows', k + '.matrix',
                  k + '.summary', k + '.reproduce', k + '.replicates', k + '.support'})
    return s


def run(binding):
    field = 'schema'
    try:
        need(type(binding) is str and re.fullmatch('[a-f0-9]{64}', binding), 'schema')
        host()
        version = interpreter()
        read = Reader(ROOT)
        data = extract(read, binding, version)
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
