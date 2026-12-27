"""Combined faults and wrong return values in seed_stage: what ends the seed, what changes F, C and their products."""
from common2 import *
R = dict(pw=projection33.window, ew=endpoint34.window, bw=profile33.window, ps=projection33.seed, es=endpoint34.seed, bs=profile33.seed, ag=profile33.again,
         clean=projection33.writers._clean, dig=projection33.C.donor_sequence_sha256)
def reset():
    projection33.window, endpoint34.window, profile33.window = R['pw'], R['ew'], R['bw']
    projection33.seed, endpoint34.seed, profile33.seed, profile33.again = R['ps'], R['es'], R['bs'], R['ag']
    projection33.writers._clean = R['clean']; projection33.C.donor_sequence_sha256 = R['dig']
def oom(*a, **k): raise MemoryError()
def last(f):          # raises at the last window only
    c = []
    def inner(*a):
        c.append(1)
        if len(c) == d.n: raise MemoryError()
        return f(*a)
    return inner
MAIN = ('F', 'F_product', 'F_statistics', 'C', 'C_product')
def go(name, **kw):
    z, box, reads = run('t7_' + name, **kw); reset()
    print('    main records same bytes as the good seed:', same(HERE / ('t7_' + name), MAIN))
    return z
which = sys.argv[1]
if which == 'a':
    projection33.window, endpoint34.window, profile33.window = last(R['pw']), last(R['ew']), last(R['bw'])
    z = go('all_streams')
    print('    held rows', {k: getattr(v, 'rows', '-') and len(getattr(v, 'rows', [])) if hasattr(v, 'rows') else type(v).__name__ for k, v in z.held.items()})
    projection33.writers._clean = oom
    go('clean_oom_and_writes', refuse=('F_projection', 'F_projection_2', 'F_endpoint', 'F_endpoint_2'))
    projection33.C.donor_sequence_sha256 = lambda *a: None
    go('digest_none')
    projection33.seed = endpoint34.seed = profile33.seed = oom
    go('all_calls_and_C_breaks', broken=True)
if which == 'b':
    projection33.seed = lambda *a: None
    go('projection_returns_none')
    profile33.seed = lambda *a: {}
    go('profile_returns_empty')
    endpoint34.seed = lambda *a: None
    go('endpoint_returns_none')
    profile33.seed = lambda *a: None if 'C' in a[4:] else R['bs'](*a)
    go('C_profile_returns_none')
