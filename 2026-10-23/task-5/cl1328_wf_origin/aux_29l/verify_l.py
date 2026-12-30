"""Run the new in-memory path with invented cells only; no other entrypoints."""
import hashlib
from pathlib import Path
import sys
from dataclasses import replace
from types import ModuleType
import numpy as np

D = Path(__file__).resolve().parent
ROOT = D.parents[1]
CODE = [
  [
    "cl1329_keyan11/aux_28i/aux_i.py",
    "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
  ],
  [
    "cl1329_keyan11/aux_28i_key/aux_i_key.py",
    "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
  ],
  [
    "cl1329_keyan11/aux_nd_28j/cells_j.py",
    "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
  ],
  [
    "cl1329_keyan11/aux_nd_28j/reuse_j.py",
    "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
  ],
  [
    "cl1329_keyan11/aux_nd_28k/cell_k.py",
    "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
  ],
  [
    "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
    "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover/aux_ratio_29b/ratio29.py",
    "35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a"
  ],
  [
    "cl1328_wf_origin/aux_29l/wf_once_l.py",
    "e613749194dc5a05701ab7c0a91db36d52d5e2f267c4ede9a1dcddcb4dac10a2"
  ]
]
TOTAL = 0


def compare(name, expected, actual, close=False):
    global TOTAL
    same = (np.allclose(actual, expected, rtol=0., atol=1e-12)
            if close else actual == expected)
    print(name, 'expected', expected, 'observed', actual, 'MATCH' if same else 'HOLD',
          file=out, flush=True)
    if not same:
        raise SystemExit(2)
    TOTAL += 1


def pinned(install):
    for rel, expected in CODE:
        src = ROOT / rel
        raw = src.read_bytes()
        name = src.stem
        compare(('before-' if install else 'after-') + name, expected,
                hashlib.sha256(raw).hexdigest())
        if install:
            mod = ModuleType(name)
            mod.__file__ = str(src)
            sys.modules[name] = mod
            exec(compile(raw, str(src), 'exec'), mod.__dict__)


KEYS = ('toy-a','toy-b','toy-c','toy-d')
SEEDS = ('20261006','20261007','20261008')
PASS = (True,False,True)
EVERY = frozenset(('A25','A27','ratio'))
FIELDS = frozenset(('b7.key','b7.L','arms[2]','arms[12]','arms[1]','baseline','nR','b7[3]'))
ORDERS = ((2,0,3,1),(1,2,0,3),(3,2,1,0))
# Native H, S, N6, CG increments. The ineligible row is first on the common axis.
X = ((0,4,0,6),(0,100,200,300),(0,0,0,2))
Y = ((0,0,2,4),(0,400,500,600),(0,2,0,0))
Z = ((0,2,2,1),(0,700,800,900),(0,0,0,1))
H = ((0,4,0,2),(0,55,22,88),(0,2,0,4))


class ReadOnce:
    def __init__(self, values, used, shape=None):
        self.values = values
        self.used = used
        self.shape = shape

    def __getitem__(self, addr):
        if addr not in self.values:
            raise RuntimeError('undeclared access or reuse')
        self.used.append(addr)
        return self.values.pop(addr)


class Input:
    def __init__(self, change):
        self.change = change
        self.calls = 0
        self.access = []
        self.nseed = self.nrow = 0
        self.fields = frozenset()

    def take(self, fields):
        self.calls += 1
        if self.calls > 1:
            raise RuntimeError('second take')
        self.fields = fields
        return self.blocks()

    def blocks(self):
        for t, seed in enumerate(SEEDS):
            self.nseed += 1
            passed = not PASS[t] if t == 0 and self.change == 'gate' else PASS[t]
            yield seed, passed, self.rows(t)

    def rows(self, t):
        order = ORDERS[t]
        keys = tuple(KEYS[j] for j in order)
        def b7():
            for j in order:
                self.nrow += 1
                key = KEYS[3] if (self.change == 'key' and t == 0 and j == 2) else KEYS[j]
                row = {0:key, 1:j}
                if 'b7[3]' in self.fields:
                    row[3] = H[t][j]
                yield ReadOnce(row, self.access)
        A = {}
        for i, j in enumerate(order):
            A[i,2], A[i,12] = X[t][j], Y[t][j]
            if 'arms[1]' in self.fields:
                A[i,1] = Z[t][j]
        arm = ReadOnce(A, self.access, (4,18))
        B = None
        if 'baseline' in self.fields:
            B = ReadOnce({(i,0): 11+j+t for i,j in enumerate(order)}, self.access, (4,8))
        counts = dict(zip(KEYS,(0.,31.,62.,93.))) if 'nR' in self.fields else None
        if t == 0 and self.change == 'ineligible':
            counts[KEYS[1]] = 0
        if t == 0 and self.change == 'wrong-count':
            counts[KEYS[1]] = 62
        for i, (key, cells) in enumerate(W.indexed(self.fields, keys, b7(), arm,
                                                  dual0=B, counts=counts)):
            if t == 0 and i == 0 and self.change == 'source-offset':
                # Same number of cells, same b7 table, wrong physical column.
                cells[(11,2)] = cells.pop((11,3))
            if t == 0 and i == 0 and self.change == 'arm-offset':
                cells[(10,3)] = cells.pop((10,2))
            yield key, cells


def sample(label, *, held=FIELDS, grant=FIELDS, purposes=EVERY,
           items=('A25','A27'), change=None, reason=None, want_calls=1, ratio=True):
    axis = old.Axis('Wayformer', KEYS, SEEDS, PASS, ('toy-x','toy-y'),
                    np.array([[0,1,2,2],[3,3,2,0]],dtype=int))
    independently = replace(axis, draws=axis.draws.copy())
    if change == 'draw':
        independently.draws[0,2] = 1
    issued = P.Scope(P.Bound('example', axis), purposes, grant)
    once = Input(change)
    source = P.Source(P.Bound('example', independently), held, once.take)
    result = diagnostic = None
    try:
        result = W.reduce_wf(issued, source, items, ratio=ratio)
    except ValueError as exc:
        diagnostic = str(exc)
    compare(label + '-decision',reason,diagnostic)
    compare(label + '-request-count',want_calls,once.calls)
    if reason is not None:
        compare(label + '-no-release',None,result)
    elif want_calls:
        compare(label + '-seed-row-once',(3,12),(once.nseed,once.nrow))
    return result, once


def exercise():
    result, log = sample('full')
    compare('all-terms', ('A25','A27','ratio'),tuple(sorted(result)))
    compare('all-fields',True,log.fields == FIELDS)
    compare('sparse-reads',84,len(log.access))
    x,y,z = result['A25'],result['A27'],result['ratio']
    compare('two-proxies',(4,'N6',('proxy','proxy'),'proxy'),
            (x['n'],x['comparator'],x['sources'],x['gate_kind']))
    compare('A25-pieces',(.75,.25,-.5,.5,1.),
            tuple(x[q]['point'] for q in ('B_S','D_I','O_k','S-k','D_A')))
    compare('A27-n',(1,1,1),tuple(j['n'] for j in y['layers']))
    compare('A27-CG-baseline',(1.,-1.,3.),tuple(j['S-CG']['point'] for j in y['layers']))
    compare('A27-kinds',('proxy','missing','proxy'),
            tuple(y['layers'][0]['rates'][q]['source'] for q in ('S','CG','N6')))
    compare('ratio-point',.5,z['point'])
    compare('ratio-invalid',0,z['invalid_draws'])
    compare('ratio-A95',(-73/240,193/240),z['A95'],True)
    partial, no_h = sample('no-H',held=FIELDS-{'b7[3]'})
    compare('missing-H',('b7[3]',),partial['ratio']['missing'])
    compare('no-H-preserves-A25-A27',True,partial['A25']==x and partial['A27']==y)
    compare('no-H-reads',72,len(no_h.access))
    partial, no_nr = sample('no-count',held=FIELDS-{'nR'})
    compare('missing-count',('nR',),partial['A27']['missing'])
    compare('no-count-preserves-A25-ratio',True,partial['A25']==x and partial['ratio']==z)
    compare('no-count-no-baseline',True,no_nr.fields == FIELDS-{'nR','baseline'})
    partial, none = sample('no-primary',held=FIELDS-{'nR'},items=('A27',),want_calls=0)
    compare('no-ratio-only','no-shared-projection',partial['ratio']['missing'])
    partial, narrow = sample('no-H-grant',grant=FIELDS-{'b7[3]'})
    compare('no-H-request',True,'b7[3]' not in narrow.fields and
            partial['ratio']['missing']==('b7[3]',))
    sample('purpose',purposes=EVERY-{'ratio'},reason='wf-ratio-purpose',want_calls=0)
    sample('draw',change='draw',reason='axis-draws',want_calls=0)
    for change, reason in (('gate','wf-seed'),('key','wf-physical-key'),
                           ('ineligible','wf-eligibility'),('wrong-count','wf-R-count'),
                           ('source-offset','wf-offsets'),('arm-offset','wf-offsets')):
        sample(change,change=change,reason=reason)


if __name__ == '__main__':
    with (D/'records/verify_l.txt').open('x', encoding='utf-8', newline='\n') as out:
        pinned(True)
        import aux_i as old, one_pass_k as P, wf_once_l as W
        exercise()
        pinned(False)
        print('MATCHES', TOTAL, 'PASS',file=out)
    print('29L new WF joint route only',TOTAL,'PASS')
