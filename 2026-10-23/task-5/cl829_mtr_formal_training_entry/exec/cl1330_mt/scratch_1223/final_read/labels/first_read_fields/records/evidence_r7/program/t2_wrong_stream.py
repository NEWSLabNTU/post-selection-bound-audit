"""finish() with a second opening that is not the F of this seed: window names and order are the same for the three seeds and both arms.
The process holds F_native and C.native, the S0 numbers of the first pass, so it could tell."""
from common7 import *
import check_records36
which = sys.argv[1]
if which == 'other_seed':
    [patch(f) for f in ('paths_stream', 'bias_stream')]
else:
    [patch(f) for f in ('paths_stream', 'ends_stream', 'bias_stream')]
z, box, _ = run('t2_' + which)
reset()
later = Box(HERE / 'runs' / ('t2_%s_later' % which))
if which == 'other_seed':  a, c, draws = F2(20261007), C2(20261007), d.draws
elif which == 'C_for_F':   a, c, draws = C2(), C2(), d.draws
else:                      a, c, draws = F2(), C2(), d.draws[::-1]
print('  finish() returns', staged.finish(z, later, draws, a, c), state(z), '| held', z.held is not None)
files = Files(box, later)
print('  records that are not those of the good run:', bytes_as_good(z, files, 's06'))
print('  check_records36 on the seed:', check_records36.verdict(box.base, later.base))
