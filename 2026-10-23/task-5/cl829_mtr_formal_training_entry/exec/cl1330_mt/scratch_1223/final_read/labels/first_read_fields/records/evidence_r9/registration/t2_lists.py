"""(a) Ordered window lists. My own cases, through endpoint39.seed()/together() and staged.combined()/beside()."""
import copy, json, sys
from pathlib import Path
import made35 as d
import numpy as np
import endpoint39 as E, projection39 as P
import staged_r9 as staged
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff9_t4')
J = lambda p: json.loads(Path(p).read_bytes())
doc = lambda f, arm: json.loads((W / f / arm).read_bytes().partition(b'\n')[0])['document']
a, b, c = d.SEEDS
D = {a: doc('s06', 'F_endpoint'), b: doc('s07', 'F_endpoint'), c: doc('s08', 'F_endpoint')}
bad7 = doc('s07_refused', 'F_endpoint')
ids = list(d.ids)
swap = ids[:]; swap[3], swap[4] = swap[4], swap[3]
sw = P.C.ids_digest(swap)
print('digest right', P.C.ids_digest(ids) == D[a]['order_sha256'])
def show(name, x):
    p = x['pooled']
    print('%-58s status=%s failure=%s' % (name, x['status'], x['failure']))
    print('      pooled=%s bands=%s reason=%r label=%r' % (None if p is None else sorted(p), None if p is None else [v.get('ci95', 'NOKEY') is not None for v in p.values()], x['reason'], x['label']))
with_ = lambda s, **k: {**D, s: {**D[s], **k}}
show('good', E.together(D, d.SEEDS))
show('two windows exchanged in 07', E.together(with_(b, order_sha256=sw), d.SEEDS))
show('two passers (06,08), lists differ, 07 failed gate', E.together({a: D[a], b: bad7, c: {**D[c], 'order_sha256': sw}}, (a, c)))
show('two passers, same, the failed one has another list', E.together({a: D[a], b: {**bad7, 'order_sha256': sw}, c: D[c]}, (a, c)))
show('two passers differ, third record absent', E.together({a: D[a], b: None, c: {**D[c], 'order_sha256': sw}}, (a, c)))
show('three pass, one record absent, other two differ', E.together({a: D[a], b: None, c: {**D[c], 'order_sha256': sw}}, (a, b, c)))
show('all three agree on a list that is not the joint one', E.together({s: {**D[s], 'order_sha256': sw} for s in d.SEEDS}, d.SEEDS))
show('no digest at all (a record of version 8) in one', E.together({**D, b: {k: v for k, v in D[b].items() if k != 'order_sha256'}}, d.SEEDS))
show('digest None in all three', E.together({s: {**D[s], 'order_sha256': None} for s in d.SEEDS}, d.SEEDS))
show('digest None in one', E.together(with_(b, order_sha256=None), d.SEEDS))
# the whole joint step: records whose list was exchanged in all three seeds, the joint list is the right one
state = lambda f: J(W / f / 'receipts.json')['handed']
def joint(change, ids_):
    parts = {}
    for f in ('s06', 's07', 's08'):
        x = staged.restore(state(f), lambda arm, f=f: (W / f / arm).read_bytes(), d.index)
        change(x); parts[x.seed] = x
    r = staged.combined(parts, ids_, d.draws, d.index); staged.beside(r, parts, ids_)
    return r
r = joint(lambda x: x.endpoint.update(order_sha256=sw), d.ids)
show('beside(): all endpoint records agree, not with the joint list', r.endpoint)
r = joint(lambda x: None, tuple(swap))
show('beside(): the joint list has two windows exchanged, records right', r.endpoint)
print('      projection of the same call:', r.projection['status'], r.projection.get('analysis_status'))
