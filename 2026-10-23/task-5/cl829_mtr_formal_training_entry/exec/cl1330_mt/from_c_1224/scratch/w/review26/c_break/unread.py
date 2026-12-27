"""What a first-stage record that cannot be read for a moment does to the comparison. Usage: unread.py <run folder with stage_01 and stage_02 alike>"""
import sys
from pathlib import Path
M = Path(__file__).resolve().parent
sys.path[:0] = [str(M / 'pkg/code')]
import seed41
r = Path(sys.argv[1]).resolve() / 'root/records_20261006'
one, two = [r / 'stage_01'], [r / 'stage_02']
a, b = seed41.sealed(one), seed41.sealed(two)
print('both readable: unlike', seed41.unlike(a, b), 'gives_back', seed41.gives_back(a, b))
right = seed41.opened
def broken(p):
    if Path(p).name == 'F_endpoint' and Path(p).parent.name == 'stage_01':
        raise OSError('made-up')
    return right(p)
seed41.opened = broken
a = seed41.sealed(one)
print('F_endpoint of the first cannot be read: unlike', seed41.unlike(a, b), 'gives_back', seed41.gives_back(a, b))
seed41.opened = right
b['F_statistics'] = b.pop('F_statistics')[:1] + ('0' * 64, '0' * 64)
print('another number in F_statistics: unlike', seed41.unlike(seed41.sealed(one), b))
del b['F_statistics']
print('F_statistics not written again: gives_back', seed41.gives_back(seed41.sealed(one), b))
