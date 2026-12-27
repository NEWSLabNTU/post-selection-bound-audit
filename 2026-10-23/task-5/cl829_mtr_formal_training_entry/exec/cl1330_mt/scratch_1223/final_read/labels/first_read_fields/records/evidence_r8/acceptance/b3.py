"""C stream broken at other places; one refused F record that drags a good one with it; an array under a known name."""
from common import *
import made35 as d
C = (S / 's06/C').read_bytes(); parts = list(rows(C)); cut = lambda k: parts[0][0] + b''.join(wire(r) + b for r, b in parts[1:1 + k])
assert cut(25) == C
gone = dict(C_product=None, C_profile=None)
case('C file empty', 's06', **gone, C=b''); case('C header only', 's06', **gone, C=cut(0)); case('C ends after 24 whole windows', 's06', **gone, C=cut(24))
case('C complete, nothing beside it', 's06', **gone, C=cut(25))
case('C ends after 24 windows, its two records there', 's06', C=cut(24))
FDE = np.array([1000.5 + 7.25 * i for i in range(d.n)])
case('F_statistics: N1|F0 holds the FDE of each window', 's06', F_statistics=arrays(lambda v: v['N1|F0'].__setitem__(slice(None), FDE)))
case('F_product alone not there, nothing else changed', 's06', F_product=None)
case('F_product: one unknown word, nothing else changed', 's06', F_product=head(lambda h: h['native27'].update(more=1)))
case('F_statistics alone not there', 's06', F_statistics=None)
case('F_profile alone not there', 's06', F_profile=None)
print('--- as the parent finds them after s06_write_none (both writes of each record failed)')
c = K.verdict(S / 's06_write_none'); print(c[0], c[1], c[2], c[3])
