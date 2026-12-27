"""endpoint40.together() over every state of three records and every set of passers, against the rule of supplement 06 section 2."""
import itertools
from kit import *
import endpoint40 as P
E = lambda f: json.loads((T40 / f / 'F_endpoint').read_bytes())['document']
S = d.SEEDS
good = {s: E(f) for s, f in zip(S, ('s06', 's07', 's08'))}
ref = {S[1]: E('s07_refused')}
three = lambda x: dict(x, cells={k: v for k, v in x['cells'].items() if k in P.NATIVE}, columns=list(P.NATIVE), replicates=[r[:3] for r in x['replicates']])
swapped = P.C.ids_digest([d.ids[1], d.ids[0], *d.ids[2:]]); other = P.C.ids_digest([d.ids[2], d.ids[0], d.ids[1], *d.ids[3:]])
def doc(s, state, passed):
    x = good[s] if passed else three(good[s])
    return dict(own=x, swap=dict(x, order_sha256=swapped), other=dict(x, order_sha256=other), none=None, failed=P.not_run(s, 'unexpected_ValueError'),
                nolist=dict(x, order_sha256=None), short=dict(x, windows=24, cells={k: dict(v, support=24) for k, v in x['cells'].items()}))[state]
STATES = ('own', 'swap', 'other', 'none', 'failed', 'nolist', 'short')
wrong, n, masked = [], 0, []
for joint_ids, lab in ((d.ids, 'own'), ((d.ids[1], d.ids[0], *d.ids[2:]), 'swap')):
    for k in range(4):
        for passers in itertools.combinations(S, k):
            for st in itertools.product(STATES, repeat=3):
                docs = {s: doc(s, q, s in passers) for s, q in zip(S, st)}
                x = P.together(docs, joint_ids, passers); n += 1
                p = [q for s, q in zip(S, st) if s in passers]
                pool = len(p) >= 2 and all(q == lab for q in p)
                there = all(q not in ('none', 'failed') for q in st)
                differ = len(p) >= 2 and all(q not in ('none', 'failed') for q in p) and not pool
                complete = there and not differ
                if (x['pooled'] is not None, x['status'] == 'complete') != (pool, complete): wrong.append((lab, passers, st, x['status'], x['failure'], x['pooled'] is not None))
                if x['pooled'] is not None:
                    ok = all(abs(x['pooled'][f]['point'] - sum(good[s]['cells'][f]['point'] for s in passers) / k) < 1e-12 and len(x['pooled'][f]['ci95']) == 2 for f in P.NATIVE + P.PAIRS)
                    if not ok: wrong.append(('value', passers, st))
                if x['pooled'] is None and x['status'] == 'complete' and len(p) >= 2: wrong.append(('silent', st))
                if differ and x['failure']['category'] != 'window_lists_differ': masked.append((passers, st, x['failure'], x['reason']))
                if 'replicates' in json.dumps(x): wrong.append(('means', st))
print('states', n, 'wrong', len(wrong), wrong[:5])
print('lists differ, but the failure names something else:', len(masked), masked[0] if masked else '')
print('ids as list, tuple, generator-made tuple:', [P.together(good, t(d.ids), S)['pooled'] is not None for t in (list, tuple, lambda x: tuple(i for i in x))])
