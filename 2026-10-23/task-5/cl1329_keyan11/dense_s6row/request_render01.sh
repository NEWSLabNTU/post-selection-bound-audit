set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB - <<'PY'
"""Read-only extraction of the S6 whole row for DenseTNT-CL1330-T1-a01 (SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md,
ed9732bc..., section 3; the five items of NOTE_TO_COORDINATOR_S6_ROW_AND_POOLED_BANDS_20261223.md, 0e09adcd...,
section 2; research 11, 2026-12-23).  No execution on import.  Writes nothing on the host.

Derived from joinx_r2.py (a143fe75..., run once as ssh_log #10587, accepted c5ae8315...): the same host, interpreter and
numpy pins and the same single-read file discipline.  Reads exactly two files, both written by that run:
  SUPP/restricted/RECORD.json                (3c3ab0a9..., the record of the supplementary joint reading), and
  SUPP/restricted/joint_projection_supp.json (e5cd5ae9..., the return of the registered projected.site());
its 'seeds' part holds each interpretable seed's projection product as the registered build copies it (point,
intervals, support, suppressed), and its 'site' part the registered pooled values (site_summary: mean tree, tier,
intervals over the row-wise mean of the three seeds' replicates on the shared draw rows, seed qualifier, K range).
From the registered core in that run's code copy (cl485_core 67a947f1..., cl474_core 5998c8fe..., cl240_core
beca066f...), loaded by path and checked by digest: tier(n, d) for each seed's tier, ratio(n, d) for the share of
switched-mode deletions among harmful deletions (switch losses over primary losses), and equal_seed_tier(pairs), which
must reproduce the stored pooled tier.  Values hidden by the registered small-cell rule stay hidden (None); a derived
value with a hidden input is None.  Never opens seed.json, actions.jsonl, components.npz, private tables or labels.
Items: 1 per seed L, K with numerators and denominators, tier; 2 switch and stay cells and the switched share;
3 the top1 cell; 4 donor control counts on both sides, delta and TV, windows with an empty donor pool; 5 the pooled
values the registered functions give.  Any identity or digest mismatch stops with the field name only."""
import hashlib
import json
import math
import os
import re
import stat
import sys
from pathlib import Path

ATTEMPT = 'DenseTNT-CL1330-T1-a01'
ID = ATTEMPT + '-s6row-r1'
SOURCE = ATTEMPT + '-joinx-r2'
SUPP = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r2'
RESULT_SHA = 'e5cd5ae92ecb9efc65855e94da801af3f25a620735b3b7486556840a9e6638f9'
RECORD_SHA = '3c3ab0a981ffd8bc2f937ac4f6f71899dbf1eed236c8f6e96db2575cca8d7294'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PY_SHA = '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
NUMPY = {'__init__.py': '6ae17b070c0f70a8e3cad89a510a256942e5a1f37ea5feb120cec167ed2a6236',
         '_core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so':
             'c634eaf05367af02b815cf3d2020fbeee9b47426af1fe26cf3189e4798932dc5'}
DEV = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
CORE = {'frozen/cl485_core.py': '67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685',
        'frozen/cl474_core.py': '5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945',
        'cl298/cl240_core.py': 'beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138'}
SEEDS = ('20261006', '20261007', '20261008')
CELLS = ('primary', 'switch', 'stay', 'top1')
COUNTS = ('loss_hits', 'losses', 'certified', 'actions', 'agreement_hits')
RATES = ('L', 'K', 'p')
SIDES = ('own', 'donor')
SIGNS = ('gain_sign_counts', 'loss_sign_counts')
SCALARS = ('windows', 'contributing_windows', 'empty_pool_windows')
METRICS = ('L', 'K', 'p', 'TV_own', 'TV_donor')
SUPPORT = ('primary_L', 'primary_Kp', 'gain', 'band', 'donor_gain', 'donor_loss', 'switch_L', 'switch_Kp', 'stay_L',
           'stay_Kp', 'top1_L', 'top1_Kp', 'deletion')
TIERS = ('L>=0.80', '0.50<=L<0.80', 'L<0.50')
MARK = re.compile(r'[A-Za-z0-9_/]{1,120}')
UID = 1000090
ALLOWED = ('restricted/RECORD.json', 'restricted/joint_projection_supp.json')


class Hold(Exception):
    pass


STEPS = ('start', 'read', 'record', 'result', 'core', 'seeds', 'pooled', 'output')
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

    def stop(_):
        raise Hold(field)
    try:
        obj = json.loads(b.decode('utf8'), object_pairs_hook=unique, parse_constant=stop)
    except Exception:
        raise Hold(field) from None
    need(type(obj) is dict, field)
    return obj


def number(x, k):
    need(type(x) in (float, int) and math.isfinite(x), k)
    return x


def opt(x, k):
    return None if x is None else number(x, k)


def count(x, k):
    need(x is None or (type(x) is int and 0 <= x <= 10 ** 7), k)
    return x


def triple(x, k, kind):
    if x is None:
        return None
    need(type(x) is list and len(x) == 3, k)
    return [count(v, k) if kind == 'count' else opt(v, k) for v in x]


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
    need(stat.S_ISDIR(st.st_mode) and st.st_uid == UID and stat.S_IMODE(st.st_mode) == 0o700, field)


def regular(st, field='file'):
    need(stat.S_ISREG(st.st_mode) and st.st_uid == UID and st.st_nlink == 1 and
         stat.S_IMODE(st.st_mode) == 0o600 and st.st_size > 0, field)
    return st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns


def real(p, field):
    need(p.resolve(strict=True) == p, field)
    return p


class Reader:
    """Each allowed file once, by a path without links; metadata compared before and after the read."""

    def __init__(self, root):
        self.root = real(Path(root), 'directory')
        directory(self.root.lstat())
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
        need(before[2] <= 64 * 1024 * 1024, 'size')
        with open(p, 'rb') as src:
            need(regular(os.fstat(src.fileno())) == before, 'file')
            b = src.read(before[2] + 1)
        need(len(b) == before[2] and regular(p.lstat()) == before, 'file')
        return b


def core():
    """The registered core of the joinx-r2 code copy, loaded by path, each module at its digest."""
    base = real(Path(SUPP) / 'code' / DEV, 'core')
    for name in ('cl485_core', 'cl474_core', 'cl240_core'):
        need(name not in sys.modules, 'core')
    sys.path[:0] = [str(base / 'frozen'), str(base / 'cl298')]
    import cl485_core as K
    loaded = {'frozen/cl485_core.py': K.__file__, 'frozen/cl474_core.py': K.ref.__file__,
              'cl298/cl240_core.py': K.ref.C.__file__}
    for rel, path in loaded.items():
        p = Path(path).resolve()
        need(p == (base / rel).resolve() and sha(p.read_bytes()) == CORE[rel], 'core')
    return K


# ------------------------------------------------------------------------------------- extraction
def cell(c, k):
    need(type(c) is dict and set(RATES) | set(COUNTS) <= set(c), k)
    return dict({r: opt(c[r], k) for r in RATES}, **{n: count(c[n], k) for n in COUNTS})


def mean_cell(c, k):
    need(type(c) is dict and set(RATES) | set(COUNTS) <= set(c), k)
    return {n: opt(c[n], k) for n in RATES + COUNTS}


def donor(d, k, pooled):
    need(type(d) is dict and set(SIDES) <= set(d), k)
    out = {}
    for side in SIDES:
        x = d[side]
        need(type(x) is dict and set(SIGNS) | {'delta', 'TV'} <= set(x), k)
        out[side] = {s: triple(x[s], k, 'mean' if pooled else 'count') for s in SIGNS}
        out[side].update(delta=triple(x['delta'], k, 'mean'), TV=opt(x['TV'], k))
    return out


def intervals(iv, k):
    if iv is None:
        return None
    need(type(iv) is dict and set(METRICS) <= set(iv), k)
    out = {}
    for m in METRICS:
        x = iv[m]
        need(type(x) is dict, k)
        if x.get('suppressed_small_cell') is True:
            out[m] = {'suppressed': True}
            continue
        b = x.get('interval')
        need(b is None or (type(b) is list and len(b) == 2 and number(b[0], k) <= number(b[1], k)), k)
        out[m] = dict(band=b, valid=count(x.get('valid'), k), na=count(x.get('na'), k))
    return out


def marks(x, k):
    need(type(x) in (dict, list) and len(x) <= 2000 and all(type(m) is str and MARK.fullmatch(m) for m in x), k)
    return sorted(x)


def seed_row(K, d, s):
    k = 'seeds.' + s
    need(type(d) is dict and d.get('status') == 'interpreted', k)
    pt = d.get('point')
    need(type(pt) is dict and type(pt.get('variants')) is dict, k + '.point')
    cells = {'primary': cell(pt.get('primary'), k + '.point')}
    for c in CELLS[1:]:
        cells[c] = cell(pt['variants'].get(c), k + '.point')
    prim, sw, st = cells['primary'], cells['switch'], cells['stay']
    tier = None if prim['loss_hits'] is None or prim['losses'] is None else K.tier(prim['loss_hits'], prim['losses'])
    need(tier is None or tier in TIERS, k + '.tier')
    share = None if sw['losses'] is None or prim['losses'] is None else K.ratio(sw['losses'], prim['losses'])
    add = None if None in (sw['losses'], st['losses'], prim['losses']) else sw['losses'] + st['losses'] == prim['losses']
    sup = d.get('support')
    need(type(sup) is dict and set(SUPPORT) <= set(sup), k + '.support')
    return dict(cells=cells, tier=tier,
                switch_share=dict(numerator=sw['losses'], denominator=prim['losses'], value=opt(share, k)),
                switch_and_stay_losses_sum_to_primary=add,
                donor=donor(pt.get('donor'), k + '.donor', False),
                scalars={n: count(pt.get(n), k + '.point') for n in SCALARS},
                intervals=intervals(d.get('intervals'), k + '.intervals'),
                support={n: count(sup[n], k + '.support') for n in SUPPORT},
                suppressed=marks(d.get('suppressed'), k + '.suppressed'))


def pooled_row(K, site, rows):
    k = 'site'
    need(type(site) is dict and type(site.get('mean')) is dict, k)
    m = site['mean']
    need(type(m.get('variants')) is dict, k + '.mean')
    cells = {'primary': mean_cell(m.get('primary'), k + '.mean')}
    for c in CELLS[1:]:
        cells[c] = mean_cell(m['variants'].get(c), k + '.mean')
    tier = site.get('tier')
    need(tier is None or tier in TIERS, k + '.tier')
    pairs = [(rows[s]['cells']['primary']['loss_hits'], rows[s]['cells']['primary']['losses']) for s in SEEDS]
    if all(None not in p for p in pairs):
        need(K.equal_seed_tier(pairs) == tier, k + '.tier')
    kr = site.get('K_seed_range')
    need(kr is None or (type(kr) is dict and {'min', 'max'} <= set(kr)), k + '.K_seed_range')
    q = site.get('seed_qualifier')
    need(q is None or type(q) is bool, k + '.seed_qualifier')
    need(site.get('windows_aligned') is True, k + '.windows_aligned')
    label = site.get('label')
    need(label is None or (type(label) is str and len(label) <= 300), k + '.label')
    return dict(cells=cells, tier=tier, seed_qualifier=q,
                K_seed_range=None if kr is None else dict(min=opt(kr['min'], k), max=opt(kr['max'], k)),
                donor=donor(m.get('donor'), k + '.donor', True),
                scalars={n: opt(m.get(n), k + '.mean') for n in SCALARS},
                intervals=intervals(site.get('intervals'), k + '.intervals'),
                suppressed=marks(site.get('suppressed'), k + '.suppressed'), label=label,
                windows_aligned=True, function='cl485_core.site_summary via projected.site (stored by ' + SOURCE + ')')


def extract(read, binding, version):
    step('read')
    rec_raw = read('restricted/RECORD.json')
    res_raw = read('restricted/joint_projection_supp.json')
    step('record')
    need(sha(rec_raw) == RECORD_SHA, 'record')
    rec = parse(rec_raw, 'record')
    need(rec.get('extraction') == SOURCE and rec.get('attempt') == ATTEMPT and rec.get('state') == 'finished' and
         type(rec.get('result')) is dict and rec['result'].get('file') == SUPP + '/restricted/joint_projection_supp.json'
         and rec['result'].get('sha256') == RESULT_SHA and rec['result'].get('status') == 'complete', 'record')
    step('result')
    need(sha(res_raw) == RESULT_SHA, 'result')
    r = parse(res_raw, 'result')
    need(r.get('status') == 'complete' and r.get('n_passing') == 3 and r.get('passing') == [int(s) for s in SEEDS]
         and type(r.get('seeds')) is dict and set(r['seeds']) == set(SEEDS) and type(r.get('site')) is dict, 'result')
    step('core')
    K = core()
    step('seeds')
    rows = {s: seed_row(K, r['seeds'][s], s) for s in SEEDS}
    step('pooled')
    pooled = pooled_row(K, r['site'], rows)
    return dict(seeds=rows, pooled=pooled,
                source=dict(extraction=SOURCE, folder=SUPP, result_sha256=RESULT_SHA, record_sha256=RECORD_SHA,
                            numpy=version))


def holds():
    """Every field this program can hold on (the PC receiver accepts no other)."""
    s = {'schema', 'host', 'interpreter', 'numpy', 'file', 'directory', 'path', 'size', 'record', 'result', 'core',
         'site', 'site.mean', 'site.tier', 'site.K_seed_range', 'site.seed_qualifier', 'site.windows_aligned',
         'site.label', 'site.donor', 'site.intervals', 'site.suppressed', 'output'}
    s.update('schema.' + x for x in STEPS)
    for x in SEEDS:
        k = 'seeds.' + x
        s.update({k, k + '.point', k + '.tier', k + '.support', k + '.donor', k + '.intervals', k + '.suppressed'})
    return s


def run(binding):
    field = 'schema'
    try:
        need(type(binding) is str and re.fullmatch('[a-f0-9]{64}', binding), 'schema')
        host()
        version = interpreter()
        read = Reader(SUPP)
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
        sys.stdout.buffer.write(b'ROW ' + out + b'\n')
        return 0
    sys.stdout.buffer.write(b'HOLD ' + field.encode('ascii') + b'\n')
    return 1

raise SystemExit(run('ca7768854f0a08164aa440d38d0eb15398ad830e32848429ae35764a7c0e292f'))
PY
