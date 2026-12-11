"""CL436 supplement 12, section 6: the same listing as x01_expected_leaves.py, for the boundary ledgers of test 2.

Why a second script: x01 and x02 show that the six full-entry runs of test 1 have no suppressed cell, so items 1 and 2
change nothing there. The boundary ledgers of dev32 (s12/records/dev32_boundary) have cells at support 0, 4 and 5 and
site means over marked cells. The functions below are those of x01, unchanged in what they decide.

Writes s12/tests/t33_boundary_leaves.py (new): per stored file its digest and every path that must differ under dev33,
with the value dev32 wrote; the value that dev33 must write there is null. Besides these, only binding digests may
differ. Written before dev33 exists.
"""
import collections
import hashlib
import json
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent.parent
ROOT = S / 'records/dev32_boundary/t32/boundary'
OUT = S / 'tests/t33_boundary_leaves.py'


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


def small_n(doc):
    if doc.get('status') != 'complete' or 'support' not in doc:
        return
    for name, support in (('band_D_mm', 'band'), ('B_mm', 'primary_Kp')):
        units = doc['support'][support]
        if 1 <= units <= 4:
            need(doc['point'][name]['n'] is not None, 'small distribution n already null')
            yield ('point', name, 'n'), doc['point'][name]['n']


def stored(rel):
    data = (ROOT / rel).read_bytes()
    return json.loads(data.decode('utf-8')), hashlib.sha256(data).hexdigest()


need(not OUT.exists(), 'output exists')
files = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob('PROJECTION_SIGN*.json'))
need(files, 'no stored file')
expected, tally = {}, collections.Counter()
for rel in files:
    doc, digest = stored(rel)
    rows = []
    if '/seed/' in rel:
        for p, old in small_n(doc):
            rows.append(('/'.join(p), old))
            tally['item1'] += 1
    else:
        base = rel.split('/joint/')[0]
        docs = {}
        for s, block in doc['seeds'].items():
            if 'point' in block:
                docs[s] = stored('%s/seed/%s/PROJECTION_SIGN.json' % (base, s))[0]
                for p, old in small_n(docs[s]):
                    rows.append(('/'.join(('seeds', s) + p), old))
                    tally['item1_joint_copy'] += 1
        site = doc['site']
        if site['mean'] is not None:
            passers = [str(s) for s in doc['passing']]
            marked = set().union(*[set(docs[s]['suppressed']) for s in passers])
            need(sorted(marked) == site['suppressed'], 'site markers ' + rel)
            small = set().union(*[{p for p, _ in small_n(docs[s])} for s in passers])
            for tree, marker_of in (('mean', point_marker), ('companion_mean', companion_marker)):
                for p, old in leaves(site[tree]):
                    by_item1 = tree == 'mean' and ('point',) + p in small
                    if old is not None and (by_item1 or marker_of(p) in marked):
                        rows.append(('/'.join(('site', tree) + p), old))
                        tally['item2'] += 1
                        tally['item2_old_value_zero' if old == 0 else 'item2_old_value_nonzero'] += 1
    expected[rel] = (digest, sorted(rows))

lines = ['"""CL436 supplement 12: boundary ledgers of test 2, the leaves that must differ from dev32. Generated before dev33',
         'existed by s12/check/x03_expected_boundary_leaves.py from what dev32 wrote for hand-made ledgers. No real data.',
         'Entries: file below <tests root>/boundary: (digest of dev32\'s file, [(path, JSON text of dev32\'s value)]).',
         'Value under dev33 at each path: null."""',
         'LEAVES = {']
for rel, (digest, rows) in expected.items():
    lines.append('    %r: (%r, [' % (rel, digest))
    for path, old in rows:
        lines.append('        (%r, %r),' % (path, json.dumps(old)))
    lines.append('    ]),')
lines.append('}')
text = '\n'.join(lines) + '\n'
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)

print('files', len(files), '| files with a differing leaf', sum(1 for _, r in expected.values() if r))
for rel, (_, rows) in expected.items():
    if rows:
        print('%4d %s' % (len(rows), rel))
        for path, old in rows[:5]:
            print('       %s  %s -> null' % (path, json.dumps(old)))
print('tally', json.dumps(dict(tally), sort_keys=True), '| total', sum(len(r) for _, r in expected.values()))
print('wrote s12/tests/t33_boundary_leaves.py', hashlib.sha256(text.encode('utf-8')).hexdigest())
