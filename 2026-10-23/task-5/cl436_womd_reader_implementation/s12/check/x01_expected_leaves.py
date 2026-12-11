"""CL436 supplement 12, section 6: which leaves may differ from dev32 in test 1, listed before dev33 exists.

Reads only the stored dev32 stand-in S1 products (s12/records/dev32_s1, manifests checked) and the two rules of
supplement 12 section 3, items 1 and 2. It imports no reader and no adapter. The rule is written in the direction
"leaf -> marker that governs it", from the table of amendment 01 section 3:

  item 1  band_D_mm.n and B_mm.n of a seed (and its copy in the cross-seed file) are null at 1 to 4 supporting scenes
  item 2  a leaf of site/mean or site/companion_mean whose governing marker is in any averaged seed's `suppressed` is null

Support counts (top_windows, the correlation's n, the sign cell's windows) and the registered scene counts are governed
by no marker. An unknown path stops the script.

Writes s12/tests/t33_leaves.py (new): for each run and file, every path with the value that dev32 wrote; the value that
dev33 must write there is null. Outside this list, only the binding digests may differ.
"""
import hashlib
import json
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent.parent
ROOT = S / 'records/dev32_s1/t32/runs'
OUT = S / 'tests/t33_leaves.py'
RUNS = ('dev32_4', 'base160', 'two110', 'one110', 'zero110', 'large600')
SEEDS = ('20261006', '20261007', '20261008')


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def leaves(v, path=()):
    if isinstance(v, dict) and v:
        for k in sorted(v):
            for x in leaves(v[k], path + (k,)):
                yield x
    elif isinstance(v, list) and v:
        for i, item in enumerate(v):
            for x in leaves(item, path + ('[%d]' % i,)):
                yield x
    else:
        yield path, v


def point_marker(p):
    k = p[0]
    if k in ('primary', 'variants'):
        cell, field = (k, p[1]) if k == 'primary' else (p[1], p[2])
        if field in ('L', 'loss_hits', 'losses'):
            return 'point/%s/L' % cell
        need(field in ('K', 'p', 'certified', 'actions', 'agreement_hits'), 'path %r' % (p,))
        return 'point/%s/Kp' % cell
    if k == 'donor':
        part = {'gain_sign_counts': 'gain', 'loss_sign_counts': 'loss', 'delta': 'TV', 'TV': 'TV'}[p[2]]
        return 'point/donor/%s/%s' % (p[1], part)
    if k in ('band_D_mm', 'B_mm', 'gain_side', 'max_bound_violation_mm'):
        return 'point/' + k
    if k in ('g_zero', 'zero_error_time_pairs'):
        return 'point/zero_counts'
    need(k in ('windows', 'empty_pool_windows', 'contributing_windows', 'label'), 'path %r' % (p,))
    return None


def companion_marker(p):
    if p[0] == 'label':
        return None
    group, k = 'companion/%s/%s' % (p[0], p[1]), p[2]
    if k in ('pearson', 'spearman'):
        return None if p[3] == 'n' else '%s/%s' % (group, k)
    if k == 'sign':
        cell = '%s/sign/%s/%s' % (group, p[3], p[4])
        if p[5] == 'windows':
            return None
        if p[5] == 'actions':
            return cell
        need(p[5] in ('action', 'window') and p[6] in ('hit', 'majority', 'donor'), 'path %r' % (p,))
        return '%s/%s%s' % (cell, p[5], '/donor' if p[6] == 'donor' else '')
    if k == 'top_windows':
        return None
    need(k in ('actions', 'windows', 'switch_rate', 'top_agreement', 'pooled', 'magnitude_motion', 'sign_motion'),
         'path %r' % (p,))
    return group


def load(run, rel, manifest):
    path = ROOT / run / 'run' / rel
    data = path.read_bytes()
    lines = (ROOT / run / 'run' / manifest).read_text(encoding='utf-8').splitlines()
    listed = {x.split('  ', 1)[1]: x[:64] for x in lines if x.strip()}
    need(listed.get(rel) == hashlib.sha256(data).hexdigest(), 'manifest of %s %s' % (run, rel))
    return json.loads(data.decode('utf-8'))


def small_n(doc):
    for name, support in (('band_D_mm', 'band'), ('B_mm', 'primary_Kp')):
        units = doc['support'][support]
        old = doc['point'][name]['n']
        if 1 <= units <= 4:
            need(old is not None, 'small distribution n already null')
            yield ('point', name, 'n'), old, units


need(not OUT.exists(), 'output exists')
expected, manifests, tally = {}, 0, {'item1': 0, 'item1_joint_copy': 0, 'item2': 0}
for run in RUNS:
    status = json.loads((ROOT / run / 'run/run/STATUS.json').read_text(encoding='utf-8'))['seeds']
    docs = {}
    for s in SEEDS:
        m = 'seed/%s/SHA256SUMS.txt' % s
        need(hashlib.sha256((ROOT / run / 'run' / m).read_bytes()).hexdigest() == status[s]['products_sha256'],
             'status record %s %s' % (run, s))
        manifests += 1
        rel = 'seed/%s/PROJECTION_SIGN.json' % s
        docs[s] = load(run, rel, m)
        rows = [('/'.join(p), old) for p, old, _ in small_n(docs[s])]
        tally['item1'] += len(rows)
        expected[(run, rel)] = rows

    rel = 'joint/PROJECTION_SIGN.json'
    joint = load(run, rel, 'joint/SHA256SUMS.txt')
    rows = []
    for s in SEEDS:
        if 'point' in joint['seeds'][s]:
            for p, old, _ in small_n(docs[s]):
                rows.append(('/'.join(('seeds', s) + p), old))
                tally['item1_joint_copy'] += 1
    site = joint['site']
    if site['mean'] is not None:
        passers = [str(s) for s in joint['passing']]
        marked = set().union(*[set(docs[s]['suppressed']) for s in passers])
        need(sorted(marked) == site['suppressed'], 'site markers %s' % run)
        small = set().union(*[{p for p, _, _ in small_n(docs[s])} for s in passers])
        for tree, marker_of in (('mean', point_marker), ('companion_mean', companion_marker)):
            for p, old in leaves(site[tree]):
                by_item1 = tree == 'mean' and ('point',) + p in small
                if old is not None and (by_item1 or marker_of(p) in marked):
                    rows.append(('/'.join(('site', tree) + p), old))
                    tally['item2'] += 1
    expected[(run, rel)] = rows

lines = ['"""CL436 supplement 12: the leaves of test 1 that may differ from dev32. Generated before dev33 existed by',
         's12/check/x01_expected_leaves.py from the stored dev32 stand-in products. Value under dev33 at each path: null.',
         'Entries: (run of dev32, file): [(path, JSON text of the value dev32 wrote)]. Nothing here is real data."""',
         'LEAVES = {']
for (run, rel), rows in expected.items():
    lines.append('    (%r, %r): [' % (run, rel))
    for path, old in sorted(rows):
        lines.append('        (%r, %r),' % (path, json.dumps(old)))
    lines.append('    ],')
lines.append('}')
text = '\n'.join(lines) + '\n'
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)

print('runs', len(RUNS), '| files', len(expected), '| seed manifests checked against status', manifests)
for (run, rel), rows in expected.items():
    print('%-9s %-42s expected differing leaves %d' % (run, rel, len(rows)))
print('tally', json.dumps(tally, sort_keys=True), '| total', sum(len(v) for v in expected.values()))
print('wrote s12/tests/t33_leaves.py', hashlib.sha256(text.encode('utf-8')).hexdigest())
