from rv_common import *
import copy
out = R / 'e'; out.mkdir()
S6, S7, S8 = d.SEEDS
# where does the one non-trivial hit sit
g = J(W / 'jointB/aggregate/MTR_F_STATISTICS_PRIVATE.json')['gates']
print('6.3887298 sits in', [(s, k, q) for s in g for k, v in g[s].items() for q, x in v.items() if x == 6.388729800715737 or (isinstance(x, list) and 6.388729800715737 in x)])
# a result without certificate_failed (the writer's text calls that field optional)
parts = {s: stored(n) for s, n in ((S6, 's06'), (S7, 's07'), (S8, 's08'))}
r = st.combined(parts, d.ids, d.draws, d.index); p = st.paired(r, parts, d.draws)
del r.certificate_failed
o = base.Origin(out / 'noflag'); t = iter(range(9))
rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, o, base.Store(), lambda: next(t), offered=d.SEEDS, paired=p)
f = o.root / sink.NAMES['statistics']
print('no certificate_failed | rc', rc[:2], '| note', J(o.root / sink.NAMES['exit'])['statistics_note'], '| beside', J(f)['beside_the_tables'], '| check exit', check_statistics30.verdict(f)[0], '| C status', list(J(o.root / sink.NAMES['certificate'])['seeds'].values())[0]['state'])
# a seed with no window of 32 or more
q, _ = stage(S6, out / 's', large=0, with_cert=False)
tab = fields30.table(q.gate)
print('no large window | alignment names in the bootstrap output', [k for k in q.gate if k.startswith('alignment')], '| absent by the check', len([a for a in fields30.missing({'gates': {str(s): tab for s in d.SEEDS}})[0] if a[0] == S6]))
print('choices names', sorted(json.loads((W / 's06/F_statistics').read_bytes().split(b'\n', 1)[0])['choices']))
