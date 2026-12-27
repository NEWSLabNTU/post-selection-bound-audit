"""staged_r9.py, the acceptance programs and the tests of version 39 from version 38 (kept): names, the registration page
as the basis, the window list of the endpoint record, and what supplement 05 asks to be refused."""
from pathlib import Path
import re
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
T = {}
for old in ('staged_r8.py', 'check_records38.py', 'check_extra38.py', 'make_shapes38.py', 'check_code38.py', 'drive38.py', 'run_endpoint38.py', 'run_finish38.py',
            'run_joint38.py', 'run_missing38.py', 'run_records38.py', 'run_refuse38.py', 'run_seed38.py'):
    t = (F / old).read_text('utf-8')
    for a, b in (('staged_r8', 'staged_r9'), ('projection33', 'projection39'), ('profile33', 'profile39'), ('endpoint36', 'endpoint39'), ('mtr_sink34', 'mtr_sink39'),
                 ('check_records38', 'check_records39'), ('check_extra38', 'check_extra39'), ('SHAPES38', 'SHAPES39'), ('make_shapes38', 'make_shapes39'),
                 ('check_code38', 'check_code39'), ('drive38', 'drive39')):
        t = t.replace(a, b)
    T[old.replace('38', '39').replace('staged_r8', 'staged_r9')] = re.sub(r'\b(run_(?:endpoint|finish|joint|missing|records|refuse|seed))38\b', r'\g<1>39', t)


def sub(name, old, new, n=1):
    assert T[name].count(old) == n, (name, T[name].count(old), old[:90])
    T[name] = T[name].replace(old, new)


s = 'staged_r9.py'
sub(s, 'Supersedes staged_r7.py back to staged_r2.py', 'Supersedes staged_r8.py back to staged_r2.py')
sub(s, '''  F_projection  supplement 02: projection and sign at site S7 (projection39), registered summaries only
  F_profile     supplement 02: item 12b, evaluation side (profile39), registered summaries only
''', '''  F_projection  projection and sign at site S7 (projection39), summaries only: registration supplement MTR WOMD S7, Part A
  F_profile     item 12b, evaluation side (profile39), registered summaries only
''')
sub(s, '''  F_endpoint    supplement 04: five endpoint aggregates (endpoint39), cells and replicate means only
''', '''  F_endpoint    five endpoint aggregates (endpoint39), cells and replicate means only: the same page, Part B
''')
sub(s, 'Reply 03 and supplement 04: the F and C journals (version 2) hold', 'The F and C journals (version 2) hold')
sub(s, '"""Supplements 02 and 04 and reply 03 on complete rows. Whatever', '"""Projection, item 12b and endpoint aggregates on complete rows. Whatever')
sub(s, '"""Supplements 02 and 04 and reply 03, after combined(). Adds', '"""Projection, item 12b and endpoint aggregates, after combined(). Adds')
sub(s, 'endpoint39.seed(out.seed,n,h.rows.ends,draws,', 'endpoint39.seed(out.seed,h.ids,h.rows.ends,draws,')

s = 'check_records39.py'
sub(s, 'Supersedes check_records36.py (kept).', 'Supersedes check_records38.py (kept).')
sub(s, '''  F_projection  intervals = the registered function on the stored replicates; counts and ratios agree
''', '''  F_projection  intervals = the registered function on the stored replicates; counts and ratios agree; what is not computed
                stands there as absent, never as a number
''')
sub(s, '''  F_endpoint    the replicates belong to the cells; E_FDE = S0 FDE of the native totals
''', '''  F_endpoint    the replicates belong to the cells; E_FDE = S0 FDE of the native totals
  F_projection and F_endpoint name the ordered window list of the F journal
''')
sub(s, "def projection(d, n, seed, bad, held):\n    who = 'F_projection: '\n", '''def window_list(who, d, ids, bad):
    if d['order_sha256'] != P3.C.ids_digest(ids):
        bad.append(who + 'another window list than the F journal')


def projection(d, ids, seed, bad, held):
    who, n = 'F_projection: ', len(ids)
    window_list(who, d, ids, bad)
''')
sub(s, "def endpoint(d, n, seed, passed, native, bad, held):\n    want, who = FIVE if passed else FIVE[:3], 'F_endpoint: '\n",
    "def endpoint(d, ids, seed, passed, native, bad, held):\n    want, who, n = FIVE if passed else FIVE[:3], 'F_endpoint: ', len(ids)\n    window_list(who, d, ids, bad)\n")
sub(s, "        self.n, self.seed, self.pin = len(self.rows), self.head['seed'], sha(self.F)\n",
    "        self.n, self.seed, self.pin = len(self.rows), self.head['seed'], sha(self.F)\n        self.ids = [r['sid'] for r, _ in self.rows]\n")
sub(s, "endpoint(doc('F_endpoint'), n, self.seed,", "endpoint(doc('F_endpoint'), self.ids, self.seed,")
sub(s, "projection(doc('F_projection'), n, self.seed,", "projection(doc('F_projection'), self.ids, self.seed,")
sub('check_extra39.py', 'Supersedes check_extra36.py (kept).', 'Supersedes check_extra38.py (kept).')

s = 'run_seed39.py'
sub(s, 'def keep_fit(number, n, held, M, fit=None):', 'def keep_fit(number, ids, held, M, fit=None):')
sub(s, 'return real_ends(number, n, held, M, fit)', 'return real_ends(number, ids, held, M, fit)')

s = 'run_records39.py'
sub(s, "if passed:\n    cross =", '''ABSENTEES = ('fixed6', 'replace', 'magnitude_motion', 'sign_motion')
variant('two windows exchanged in the window list of F_endpoint', 'F_endpoint', document(lambda x: x.update(order_sha256=K.P3.C.ids_digest([d.ids[1], d.ids[0], *d.ids[2:]]))))
variant('window list of F_endpoint gone', 'F_endpoint', document(lambda x: x.pop('order_sha256')))
if passed:
    for k in ABSENTEES:
        variant('%s not computed, but its reason replaced by 0' % k, 'F_projection', document(lambda x: x['absent'].update({k: 0})))
        variant('%s no longer named as absent' % k, 'F_projection', document(lambda x: x['absent'].pop(k)))
    for k in ABSENTEES[2:]:
        variant('%s written as 0' % k, 'F_projection', document(lambda x: x['companion']['min6']['delete'].update({k: 0})))
    variant('fixed6 written as 0', 'F_projection', document(lambda x: x['companion'].update(fixed6=0)))
    variant('replacement group written as 0', 'F_projection', document(lambda x: x['companion']['top1'].update(replace=0)))
    cross =''')

s = 'run_refuse39.py'
sub(s, "docs = {a: ends(good[0]), b: ends(runs / 's07_refused'), c: ends(good[2])}\n", '''docs = {a: ends(good[0]), b: ends(good[1]), c: ends(good[2])}
# registration page, B3: passing seeds whose ordered window lists differ give no pooled band
swapped = projection39.C.ids_digest([d.ids[1], d.ids[0], *d.ids[2:]])
same, other = (endpoint39.together({**docs, b: x}, [a, b, c]) for x in (docs[b], {**docs[b], 'order_sha256': swapped}))
bands = lambda x: [x['pooled'][k]['ci95'] is not None for k in endpoint39.NATIVE + endpoint39.PAIRS]
d.check('4c same window list: five pooled bands', (same['status'], bands(same), same['reason']), ('complete', [True] * 5, None))
d.check('4c two windows exchanged in one passing seed, the same number of windows: no pooled band, the reason given, the points kept',
        (other['status'], other['failure'], bands(other), other['reason'], [other['pooled'][k]['point'] == same['pooled'][k]['point'] for k in same['pooled']]),
        ('failed', {'stage': 'joint', 'category': 'window_lists_differ'}, [False] * 5,
         'the ordered window lists of the passing seeds differ: points only, no pooled band', [True] * 5))
fewer = endpoint39.together({**docs, b: {**docs[b], 'windows': d.n - 1, 'cells': {k: dict(v, support=d.n - 1) for k, v in docs[b]['cells'].items()}}}, [a, b, c])
d.check('4c one window fewer in one passing seed: nothing pooled', (fewer['status'], fewer['pooled']), ('failed', None))
docs = {a: ends(good[0]), b: ends(runs / 's07_refused'), c: ends(good[2])}
''')
sub(s, "        ('digest of the window list changed', 'projection',", '''        ('2,000 replicate means in the pooled part', 'endpoint', lambda x: x['pooled']['W4_FDE'].update(replicates=[r[3] for r in ends(good[0])['replicates']])),
        ('2,000 replicate means in the part of one seed', 'endpoint', lambda x: P(x).update(replicates=ends(good[1])['replicates'])),
        ('window list of one seed changed', 'endpoint', lambda x: P(x).update(order_sha256='f' * 64)),
        *[('%s written as 0 instead of absent' % k, 'projection', lambda x, k=k: x['absent'].update({k: 0})) for k in projection39.ABSENT],
        *[('%s written as 0 in the means' % k, 'projection', lambda x, k=k: x['site']['companion_mean']['min6']['delete'].update({k: 0})) for k in ('magnitude_motion', 'sign_motion')],
        ('fixed6 written as 0 in the means', 'projection', lambda x: x['site']['companion_mean'].update(fixed6=0)),
        ('replacement group written as 0 in the means', 'projection', lambda x: x['site']['companion_mean']['min6'].update(replace=0)),
        ('what is absent is no longer named', 'projection', lambda x: x.pop('absent')),
        ('digest of the window list changed', 'projection',''')
if __name__ == '__main__':
    for name, t in T.items():
        (F / name).write_text(t, 'utf-8', newline='\n')
    print(sorted(T))
