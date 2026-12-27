"""The same made-up seed through staged_r6 (the version reviewed before) and staged_r7: bytes, reads, and traced memory in the C stage."""
import tracemalloc
from common7 import *
import staged_r6, endpoint34
which, good = sys.argv[1], sys.argv[2] == 'good'
M = dict(r6=staged_r6, r7=staged)[which]
marks = {}
real_begin = Box.begin_exclusive
def begin(self, seed, arm):
    gc.collect(); marks[arm] = tracemalloc.get_traced_memory()[0]
    return real_begin(self, seed, arm)
Box.begin_exclusive = begin
tracemalloc.start()
z, box, reads = run('t5_%s_%s' % (which, good), good=good, module=M)
ref = SEALED / ('s06' if good else 's06_refused')
print('  same bytes as ff7:', {p.name: p.read_bytes() == (ref / p.name).read_bytes() for p in sorted(box.base.iterdir())})
print('  log', box.log)
print('  traced MB when each record is opened:', {k: round(v / 1e6, 2) for k, v in marks.items()})
gc.collect(); print('  traced MB after the return: %.2f' % (tracemalloc.get_traced_memory()[0] / 1e6), '| peak %.2f' % (tracemalloc.get_traced_memory()[1] / 1e6))
