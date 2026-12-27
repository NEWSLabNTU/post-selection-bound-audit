"""Reviewer's check 4: what the joint documents say for 3, 2, 1, 0 passing seeds, and what 12b says about a failed gate."""
import json, sys
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
sys.path[:0] = [str(F)]
import made32 as d
import numpy as np
import projection32 as P, profile32
R = Path(sys.argv[1])
doc = lambda t, a: json.loads((R / t / a).read_bytes().split(b'\n', 1)[0])['document']
S = P.C.SEEDS
good = {s: doc(t, 'F_projection') for s, t in zip(S, ('s06', 's07', 's08'))}
sha = {s: json.loads((R / t / 'receipts.json').read_bytes())['handed']['item12'] for s, t in zip(S, ('s06', 's07', 's08'))}
for ok in (S, S[:2], S[1:2], ()):
    docs = {s: good[s] if s in ok else P.not_run(s, 'usability_gate') for s in S}
    x = P.together(docs, {s: sha[s] if s in ok else None for s in S}, d.ids, ok)
    t = x['site']
    print(len(ok), 'passers:', x['status'], '| tier', t['tier'], '| text', t['reading_text'], '| label', t['label'], '| reason', t['reason'])
    print('    seeds', {k: v['status'] for k, v in x['seeds'].items()}, 'analysis_status', x['analysis_status'])
x = P.together(good, sha, d.ids, S)
print('keys', sorted(x)); print('note:', x['note']); print('disclosure:', x['disclosure'][:200], '...')
print('site keys', sorted(x['site'])); print('K mean', x['site']['mean']['primary']['K'], 'range', x['site']['K_seed_range'])
text = json.dumps(x)
for w in ('tie', 'lowest', 'retained', 'raw ID', 'plan', '12a', 'certificate', 'S1', 'S5', 'independent sample'):
    print('   mentions %r: %s' % (w, w in text))
b = json.loads((R / 'jointB/aggregate/MTR_F_PROFILE_PRIVATE.json').read_bytes())
for s in b['seeds']:
    v = b['seeds'][s]
    print('12b', s, {k: v[k] for k in v if k != 'cells'}, v['cells']['top1_30_all'])
print('12b joint keys', sorted(b))
e = json.loads((R / 'jointB/aggregate/MTR_F_EXIT.json').read_bytes())
print('exit passers', e['passers'])
# softmax stored as float32: size of the missing renormalisation at 3 s, 120 m ahead
rng = np.random.default_rng(0)
z = rng.normal(scale=3, size=(20000, 64)).astype(np.float32)
p = np.exp(z - z.max(1, keepdims=True)); p = (p / p.sum(1, keepdims=True)).astype(np.float32).astype(float)
print('largest |sum p - 1| of float32 softmax', abs(p.sum(1) - 1).max(), '-> metres at x = 120 m', 120 * abs(p.sum(1) - 1).max(), '; at the reader limit 1e-6:', 1.2e-4)
