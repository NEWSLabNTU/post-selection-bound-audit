"""The label-free pass of one seed in this process; case none: as it is; taken: the three quantities cannot be taken. nodec.py <package> <case> <new folder>"""
import json, sys
from pathlib import Path
pkg, case, out = Path(sys.argv[1]).resolve(), sys.argv[2], Path(sys.argv[3]).resolve()
sys.path[:0] = [str(pkg / 'rehearsal'), str(pkg / 'code')]
import free41, parent41, prelabel41, decision42, common41
import staged_r11 as staged
if case == 'taken':
    def fails(*a):
        raise ValueError('made-up')
    decision42.taken = fails
right = common41.stage
def spy(*a, **k):
    z = right(*a, **k)
    print('IN THE STAGE unrecorded', z.unrecorded, '| unfinished', staged.unfinished(z), '| receipts', sorted(z.receipts))
    return z
common41.stage = spy
out.mkdir(parents=True)
path, pin = free41.issue(out, Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/run41/v2/varied_ppp'))
rel = parent41.c.release(str(path), pin)
r = parent41.prepare(rel, path)
prelabel41.run(rel, 20261007)
b = r.path('PRELABEL', 20261007).read_bytes()
print('RECEIPT names F_decision:', b'F_decision' in b, '| names unrecorded:', b'unrecorded' in b, '|', len(json.loads(b)), 'keys', sorted(json.loads(b)))
print('RECEIPT unrecorded =', json.loads(b).get('unrecorded', 'no such key'))
