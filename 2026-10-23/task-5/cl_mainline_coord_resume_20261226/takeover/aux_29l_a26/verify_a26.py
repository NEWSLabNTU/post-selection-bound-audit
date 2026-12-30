"""Only invented A26 rows. Independent rational means and paired quantiles."""
from dataclasses import replace
from fractions import Fraction
from hashlib import sha256
from math import isclose
from pathlib import Path
import sys

D = Path(__file__).resolve().parent
T = D.parents[2]
U = T / 'cl1329_keyan11'
checks = 0


def check(label, got, expected, *, numeric=False):
    global checks
    print(label, 'observed', got, 'expected', expected, flush=True)
    ok = got == expected
    if numeric and got is not None and expected is not None:
        ok = isclose(got, expected, abs_tol=1e-12, rel_tol=1e-12)
    if not ok:
        raise AssertionError(label)
    checks += 1


sources = [
    (U/'aux_28i/aux_i.py', 'b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d'),
    (U/'aux_28i_key/aux_i_key.py', '125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd'),
    (U/'aux_nd_28j/cells_j.py', '8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825'),
    (U/'aux_nd_28j/reuse_j.py', '1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0'),
    (U/'aux_nd_28k/cell_k.py', '3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea'),
    (U/'aux_nd_28k_pass/one_pass_k.py', 'fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c'),
    (D/'admit_a26.py', '7a966289d73dc1a41ca8ccdf7b3117e26fab39fa70306b9236f72d4bdcb38a9f'),
    (Path(__file__).resolve(), sys.argv[1])
]


def hashes(phase):
    for path, pin in sources:
        check(phase + '-' + path.name, sha256(path.read_bytes()).hexdigest(), pin)


hashes('before')
order = D.parent/'ORDER_SEPARATE_CELLS_29C.md'
receipt = D.parent/'CLAIMS_ORDER_SEPARATE_CELLS_29C.txt'
oh = '017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0'
check('order', sha256(order.read_bytes()).hexdigest(), oh)
rc = receipt.read_bytes()
check('receipt', sha256(rc).hexdigest(), '884d5953a5fa25b72305d58400f0291c3c33096e6f18b7e228dd5f6f7d66fc38')
check('binding', rc.decode().splitlines()[1], 'draft sha256 after fill: '+oh)
check('last', rc.decode().splitlines()[-1], 'RESULT: PASS')
sys.path[:0] = list(dict.fromkeys(str(p.parent) for p, _ in sources))
import aux_i, aux_i_key, cells_j, reuse_j, cell_k, one_pass_k as O, admit_a26 as H
for module, (path, _) in zip((aux_i, aux_i_key, cells_j, reuse_j, cell_k, O, H), sources):
    check(module.__name__, Path(module.__file__).resolve(), path)

KEYS = tuple('ABCDEFGH')
SEEDS = ('20261006', '20261007', '20261008')
FAMILY = ('NDPNet', 'DenseTNT', 'AutoBot', 'Wayformer')
COUNT = (0, 1, 2, 2, 5, 6, 7, 8)
COMMON = (False, False, False, False, True, True, True, True)
OTHER = (False, True, True, True, False, False, False, False)
ARMS = {'CG': (0, 4, -3, 2, 5, 1, -4, 2),
        'N6': (0, 1, 3, -1, -2, 0, 8, 7),
        'S': (0, 5, 2, 7, 4, -3, 0, 9)}
COLS = frozenset('scenario_id fold C_eval_minus_S0_mm S_F0_increment_mm '
                 'N6_F0_increment_mm S_F0_total_mm N6_F0_total_mm CG_F0_total_mm replaceable'.split())
DRAWS = ((1,2,3,4,5,6,7,0), (1,1,1,2,2,7,0,0),
         (4,4,5,6,6,7,3,0), (6,2,7,2,3,0,5,5))
EMPTY = ((0,1,1,2,2,3,3,1), (0,4,5,5,5,6,7,7), (0,)*8)


def basis(draws):
    a = aux_i_key.Axis('AutoBot', KEYS, SEEDS, (True,False,True),
                       tuple(('trial', i) for i in range(len(draws))), draws)
    return O.Bound('toy-only-29L', a)


def rows(s, counts):
    # The middle seed must not affect any of the three contrasts.
    def stream():
        for i in reversed(range(8)):
            k = KEYS[i]
            b = 40 + s + i
            x = ARMS['S'][i] + (3,97,-3)[s] * i
            y = ARMS['N6'][i]
            z = ARMS['CG'][i]
            f = int.from_bytes(sha256(('womd-fold-v1|'+k).encode()).digest(),'big') % 5
            yield dict(scenario_id=k, fold=f, C_eval_minus_S0_mm=b, replaceable=int(i>0),
                       S_F0_increment_mm=x, N6_F0_increment_mm=y, S_F0_total_mm=b+x,
                       N6_F0_total_mm=b+y, CG_F0_total_mm=b+z)
    return SEEDS[s], s != 1, stream(), dict(zip(KEYS,COUNT)) if counts else None


def call(label, draws, proof, proposed, *, by_count=False, failure=None, calls=1):
    bound = basis(draws)
    fields = COLS | {'nR'} if by_count else COLS
    scope = O.Scope(bound, frozenset({'A26'}), fields)
    used = []
    def take(request):
        used.append(request)
        check(label+'-fields', sorted(request), sorted(fields))
        if len(used) > 1:
            raise AssertionError('reopen')
        return tuple(rows(i, by_count) for i in range(3))
    source = O.Source(basis(draws), fields, take)
    reason = None
    answer = None
    try:
        support = H.admit(scope, proof, proposed)
        answer = O.reduce_once(scope, source, ('A26',), support=support)['A26']
    except ValueError as err:
        reason = str(err)
    check(label+'-rejection', reason, failure)
    check(label+'-opens', len(used), calls)
    return answer


def band(values):
    if None in values:
        return None
    ordered = sorted(values)
    def q(p):
        t = (len(values)-1)*p
        lo = int(t)
        return float(ordered[lo]+(t-lo)*(ordered[min(lo+1,len(values)-1)]-ordered[lo]))
    return q(Fraction(1,40)), q(Fraction(39,40))


def oracle(label, result, draws):
    check(label+'-sizes', (result['common']['n'], result['other']['n']), (4,3))
    for k in ('CG-N6', 'S-CG', 'S-N6'):
        x, y = k.split('-')
        by_group = {g: [] for g in ('common', 'other', 'common_minus_other')}
        for draw in (tuple(range(8)),)+draws:
            means = []
            for g, idx in [('common', (4,5,6,7)), ('other', (1,2,3))]:
                v = [ARMS[x][i]-ARMS[y][i] for i in draw if i in idx]
                means.append(Fraction(sum(v),len(v)) if v else None)
                by_group[g].append(means[-1])
            by_group['common_minus_other'].append(None if None in means else means[0]-means[1])
        for g, values in by_group.items():
            tag = label+'-'+g+'-'+k
            got = result[g][k]
            check(tag+'-point', got['point'], float(values[0]), numeric=True)
            check(tag+'-empty', got['invalid_draws'], values[1:].count(None))
            q = band(values[1:])
            if q is None:
                check(tag+'-band', got['A95'], None)
            else:
                for j in range(2):
                    check(tag+'-q'+str(j), got['A95'][j], q[j], numeric=True)


def direct(draws):
    return O.Masks(basis(draws), COMMON, OTHER)


def historical(draws):
    return H.OriginalH(FAMILY, direct(draws))


def projected(draws):
    return H.OriginalH(FAMILY, H.SameLayer(basis(draws),'toy-full-vector',0,True))


p = historical(DRAWS)
v = direct(DRAWS)
w = projected(DRAWS)
s = O.SameSet(basis(DRAWS), 'toy-full-vector')
oracle('original', call('original', DRAWS, p, v), DRAWS)
oracle('tied-count', call('tied-count', DRAWS, w, s, by_count=True), DRAWS)
empty = DRAWS+EMPTY
oracle('empty-union',call('empty-union',empty,historical(empty),None),empty)
left = DRAWS + EMPTY[:1]
oracle('left-empty',call('left-empty',left,projected(left),None,by_count=True),left)
check('unproven-missing',call('no-proof', DRAWS, None, None, calls=0),
      {'missing':'original-H-or-bound-same-set'})

# Each fault varies one item. A wrong but exhaustive split is one grouped object.
def reject(k, proof, proposal, why, calls=0):
    call(k,DRAWS,proof,proposal,failure=why,calls=calls)

swapped = replace(v.bound.axis, keys=('A','B','C','E','D','F','G','H'))
reject('ordered-keys',p,replace(v,bound=replace(v.bound,axis=swapped)),'axis-keys')
reject('other-subset',p,replace(v,other=(False,True,True,False,False,False,False,False)),'H-other')
reject('different-groups',p,O.Masks(v.bound, (False,False,False,True,False,True,True,True),
                                             (False,True,True,False,True,False,False,False)), 'H-common')
reject('three-even-if-equal',replace(p,models=('NDPNet','AutoBot','Wayformer')),v,'H-original-family')
reject('three-in-layer',replace(w,models=('NDPNet','AutoBot','Wayformer')),s,'H-original-family')
reject('no-evidence',None,v,'H-unverified')
reject('text-only',replace(w,groups=s),s,'H-original-route')
reject('false-comparison',replace(w,groups=replace(w.groups,same_set=False)),s,'H-same-layer')
reject('wrong-layer',replace(w,groups=replace(w.groups,layer=1)),s,'H-same-layer')
reject('reference',w,replace(s,reference='toy-counts-only'),'H-reference')
reject('fallback',w,v,'H-route')
reject('overlap',replace(p,groups=replace(v,other=(False,True,True,True,True,False,False,False))),
       None,'H-overlap')
reject('own-gap',replace(p,groups=replace(v,other=(False,True,True,False,False,False,False,False))),
       None,'H-partition',1)
hashes('after')
print('checks',checks)
print('RESULT: PASS')
