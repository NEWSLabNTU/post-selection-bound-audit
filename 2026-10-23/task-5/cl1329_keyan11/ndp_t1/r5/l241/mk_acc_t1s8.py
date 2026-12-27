"""Make the r08 acceptance files from the r07 ones (research 11, 2026-12-24, PC only; plan
ACCEPTANCE_PLAN_T1_R5_20261224_supp03.md):
  acc_t1s8.py                 from acc_t1s7.py (155b4d80...): rows E1-E6 unchanged, plus E7, an independent scan of the
                              seal files written on 241 for truth coordinates and per-frame errors (SUPP02 section 2,
                              row 3: "文件里出现坐标，验收不过"), written here without importing seal37;
  run_acc_t1s8.template.sh    from run_acc_t1s7.template.sh: the program name and the plan name;
  build_acc_t1s8.py           from build_acc_t1s7.py: the names, attempts r08-r09.
Each replacement must occur exactly once; files are written exclusively."""
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()


def load(name, h):
    b = (HERE / name).read_bytes()
    assert sha(b) == h, name
    return b.decode('utf-8')


def rep(t, old, new, n=1):
    assert t.count(old) == n, (old[:70], t.count(old))
    return t.replace(old, new)


acc = load('acc_t1s7.py', '155b4d80faf382856f44bcf6461da316783b90f0f7c4f8a841fd0d92ccf14e69')
acc = rep(acc, '''section 2 acceptance table; owner ruling ORDER_OWNER_R07_NOW_20261224.md; plan ACCEPTANCE_PLAN_T1_R5_20261224_supp02.md).''',
          '''section 2 acceptance table; owner ruling ORDER_OWNER_R07_NOW_20261224.md; plan ACCEPTANCE_PLAN_T1_R5_20261224_supp02.md;
r08 version acc_t1s8.py: plan ACCEPTANCE_PLAN_T1_R5_20261224_supp03.md, row E7 added, rows E1-E6 unchanged).''')
acc = rep(acc, '''A must-fail case that is accepted makes its row FAIL (the check could not fail)."""''',
          ''' E7 (r08, SUPP02 section 2 row 3 "没有真值坐标，没有逐帧误差 ... 文件里出现坐标，验收不过"): every seal file on 241, scanned
    here independently of seal37: no key named like truth (TRUTH_KEYS), no list of exactly 30 items that are all numbers
    or all lists, except a row's top-level 'slots' or 'outside' whose every entry is an int (object ids), and no array
    of components.npz with a 30-long axis.  Prints counts and the key paths of hits only, never a value.  Must fail, on
    copies of the first seal row of the first seed: 'slots' as 30 floats, 'outside' with one float, a new field of 30
    pairs, a new field shaped (30, 6, 2), a key 'gt'; and an array (4, 30) added to the components.
A must-fail case that is accepted makes its row FAIL (the check could not fail)."""''')
E7 = '''
# ---- E7
TRUTH_KEYS = frozenset({'gt', 'target', 'targets', 'paths', 'Y', 'M6', 'history', 'residual', 'xy', 'truth', 'future',
                        'gt_xy', 'traj', 'trajectory', 'coords', 'per_frame'})
ID_FIELDS = ('slots', 'outside')


def _n(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def scan(x, path, hits, top=False):
    """Adds to hits the key paths (list positions shown as []) of truth-named keys and 30-long numeric or nested lists."""
    if isinstance(x, dict):
        for k, v in x.items():
            p = path + '.' + str(k)
            if str(k) in TRUTH_KEYS:
                hits.append(p + ' key')
            if top and k in ID_FIELDS and isinstance(v, list) and all(type(i) is int for i in v):
                continue
            scan(v, p, hits)
    elif isinstance(x, list):
        if len(x) == 30 and (all(_n(v) for v in x) or all(isinstance(v, list) for v in x)):
            hits.append(path + ' list30')
        for v in x:
            scan(v, path + '[]', hits)


def scan_seal(rows_iter, doc, arrays):
    hits = []
    n = 0
    for r in rows_iter:
        scan(r, 'row', hits, top=True)
        n += 1
    scan(doc, 'seed', hits)
    for k, shape in arrays:
        if 30 in shape:
            hits.append('components.' + k + ' axis30')
    return n, hits


def seal_rows(p):
    with open(p, 'rb') as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


why = []
first = None
import numpy as np
for s in SEEDS:
    d = ROOT / 'restricted' / 'early_seal' / s
    if not (d / 'actions.jsonl').is_file():
        why.append(s + ' no seal files')
        continue
    with np.load(d / 'components.npz', allow_pickle=False) as z:
        arrays = [(k, z[k].shape) for k in z.files]
    n, hits = scan_seal(seal_rows(d / 'actions.jsonl'), jl(d / 'seed.json'), arrays)
    paths = {}
    for h in hits:
        paths[h] = paths.get(h, 0) + 1
    print('E7', s, 'rows', n, 'arrays', len(arrays), 'hits', len(hits), 'paths', sorted(paths.items())[:20], flush=True)
    if n == 0 or hits:
        why.append(s + ' seal holds coordinate-like items' if hits else s + ' no rows')
    if first is None:
        first = (next(seal_rows(d / 'actions.jsonl')), arrays)
refused = {}
if first is not None:
    r0, arrays0 = first
    cases = {'slots_30_floats': dict(r0, slots=[0.5] * 30),
             'outside_one_float': dict(r0, outside=list(range(29)) + [0.5]),
             'field_30_pairs': dict(r0, extra=[[0.1, 0.2]] * 30),
             'field_30x6x2': dict(r0, extra=[[[0.1, 0.2]] * 6] * 30),
             'key_gt': dict(r0, gt=1)}
    print('E7 good copy hits', len(scan_seal(iter([r0]), {}, [])[1]), flush=True)
    for k, r in cases.items():
        refused[k] = bool(scan_seal(iter([r]), {}, [])[1])
    refused['array_4x30'] = bool(scan_seal(iter([]), {}, arrays0 + [('extra', (4, 30))])[1])
else:
    refused['cases_not_built'] = False
row('E7', why, refused)
print('ACC_RESULT', 'PASS' if all(ROWS.values()) and len(ROWS) == 7 else 'FAIL','''
acc = rep(acc, '''
print('ACC_RESULT', 'PASS' if all(ROWS.values()) and len(ROWS) == 6 else 'FAIL',''', E7)
assert '\r' not in acc

tpl = load('run_acc_t1s7.template.sh', '6867d225ea4bf87f20ca2a27e849ad5dfc16aa1c6c04ac174f2c61b109f4b6e8')
tpl = rep(tpl, '43ab8a21 section 2; plan ACCEPTANCE_PLAN_T1_R5_20261224_supp02.md).',
          '43ab8a21 section 2; plan ACCEPTANCE_PLAN_T1_R5_20261224_supp03.md; r08 version with row E7).')
tpl = rep(tpl, 'acc_t1s7.py', 'acc_t1s8.py', 4)

bld = load('build_acc_t1s7.py', 'aa372b69f1920146da36d9576320b362ddc4f2dd41bdb7cb55331b7588fd4d08')
bld = rep(bld, '"""Render run_acc_t1s7_<NN>.sh from run_acc_t1s7.template.sh',
          '"""Render run_acc_t1s8_<NN>.sh from run_acc_t1s8.template.sh')
bld = rep(bld, 'usage: python -I -B build_acc_t1s7.py <attempt e.g. NDPNet-T1-REHEARSAL-r07> <NN>',
          'usage: python -I -B build_acc_t1s8.py <attempt e.g. NDPNet-T1-REHEARSAL-r08> <NN>\n(r08 version of build_acc_t1s7.py: acc_t1s8.py with row E7, attempts r08 and r09.)')
bld = rep(bld, 'Embeds acc_t1s7.py and', 'Embeds acc_t1s8.py and')
bld = rep(bld, "'NDPNet-T1-REHEARSAL-r0[7-9]'", "'NDPNet-T1-REHEARSAL-r0[89]'")
bld = rep(bld, "acc = (HERE / 'acc_t1s7.py').read_bytes()", "acc = (HERE / 'acc_t1s8.py').read_bytes()")
bld = rep(bld, "t = (HERE / 'run_acc_t1s7.template.sh')", "t = (HERE / 'run_acc_t1s8.template.sh')")
bld = rep(bld, "out = HERE / ('run_acc_t1s7_%s.sh' % NN)", "out = HERE / ('run_acc_t1s8_%s.sh' % NN)")
for name, text in (('acc_t1s8.py', acc), ('run_acc_t1s8.template.sh', tpl), ('build_acc_t1s8.py', bld)):
    assert '\r' not in text
    with open(HERE / name, 'xb') as f:
        f.write(text.encode('utf-8'))
    print(name, sha(text.encode('utf-8')))
