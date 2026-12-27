"""endpoint36.together for every pattern of gate (passed or not) and record (complete, failed, absent) of three seeds: 2^3 x 3^3."""
from common7 import *
import endpoint34, itertools
from math import fsum
head = lambda p: json.loads(p.read_bytes().split(b'\n', 1)[0])['document']
P = {s: head(SEALED / ('s%02d' % (s % 100)) / 'F_endpoint') for s in d.SEEDS}
Q = {s: head(SEALED / ('s%02d_refused' % (s % 100)) / 'F_endpoint') for s in d.SEEDS}
bad = 0; count = {}
for gate in itertools.product((True, False), repeat=3):
    for rec in itertools.product(('complete', 'failed', 'absent'), repeat=3):
        good = {s: (P if g else Q)[s] for s, g in zip(d.SEEDS, gate)}
        docs = {s: good[s] if r == 'complete' else None if r == 'absent' else endpoint36.not_run(s, 'x', 'call') for s, r in zip(d.SEEDS, rec)}
        passers = tuple(s for s, g in zip(d.SEEDS, gate) if g)
        new, old = endpoint36.together(docs, passers), endpoint34.together(docs, passers)
        there = {s for s, r in zip(d.SEEDS, rec) if r == 'complete'}
        want = len(passers) >= 2 and set(passers) <= there
        ok = (new['pooled'] is not None) == want and (new['status'] == 'complete') == (len(there) == 3)
        if want:                                        # by hand
            for j, k in enumerate(('E_FDE', 'H_FDE', 'Hdel_FDE', 'W4_FDE', 'W2_FDE')):
                m = np.mean([[r[j] for r in good[s]['replicates']] for s in passers], axis=0)
                ok &= new['pooled'][k]['point'] == fsum(good[s]['cells'][k]['point'] for s in passers) / len(passers)
                ok &= np.allclose(new['pooled'][k]['ci95'], np.quantile(m, [.025, .975]), rtol=1e-13, atol=0) and set(new['pooled'][k]) == {'point', 'unit', 'support', 'ci95'}
        if len(there) == 3: ok &= new == old            # nothing else changed
        else: ok &= new['failure']['seeds'] == [str(s) for s in d.SEEDS if s not in there] and old['pooled'] is None
        ok &= new['reason'] is None if len(passers) >= 2 else bool(new['reason'])
        ok &= 'replicates' not in json.dumps(new)
        key = (len(passers), len(there), new['status'], new['pooled'] is not None)
        count[key] = count.get(key, 0) + 1
        if not ok: bad += 1; print('BAD', gate, rec, new['status'], new['failure'], new['pooled'])
print('patterns 216, not as expected', bad); [print('  passed %d, complete records %d: %s, pooled %s: %d patterns' % (*k, v)) for k, v in sorted(count.items())]
# damaged documents that say complete
for name, change in (('windows of one passing seed differ', lambda x: x[d.SEEDS[1]].update(windows=24)), ('seed number', lambda x: x[d.SEEDS[1]].update(seed=20261006)),
                     ('one cell away', lambda x: x[d.SEEDS[1]]['cells'].pop('W4_FDE')), ('replicates cut', lambda x: x[d.SEEDS[1]].update(replicates=x[d.SEEDS[1]]['replicates'][:-1])),
                     ('no replicates', lambda x: x[d.SEEDS[1]].pop('replicates')), ('empty document', lambda x: x.update({d.SEEDS[1]: {}})), ):
    x = copy.deepcopy(P); change(x); y = endpoint36.together(x, d.SEEDS); print('  damaged,', name, '->', y['status'], y['failure'], y['pooled'])
