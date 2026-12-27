"""Would the numbers the process already holds tell a wrong second stream? Exact comparison of S0's three losses with F_native and C.native."""
from common7 import *
patch('paths_stream'); patch('bias_stream'); z, box, _ = run('t9'); reset()
def guard(stream, ref):
    for i, (m, raw) in enumerate(stream):
        b = staged.native.losses(staged.native.decode('MTR', m.slots, m.outs, m.physical, raw), z.held.truth[i])
        if not np.array_equal([b.J[0], b.weighted[0], b.minimum[0]], ref[i]): return 'refused at window %d' % i
    return 'taken, %d windows equal bit for bit' % (i + 1)
for name, s, ref in (('F of this seed', F2(), z.F_native), ('C of this seed', C2(), z.C.native), ('F of seed 07 as F', F2(20261007), z.F_native),
                     ('C as F', C2(), z.F_native), ('F as C', F2(), z.C.native)): print(' ', name, '->', guard(s, ref))
for name, x in (('the shared draws', d.draws), ('their rows reversed', d.draws[::-1])):
    try: staged.main.independent.compare_indices(x, d.n); print('  draws,', name, '-> taken')
    except Exception as e: print('  draws,', name, '->', type(e).__name__)
