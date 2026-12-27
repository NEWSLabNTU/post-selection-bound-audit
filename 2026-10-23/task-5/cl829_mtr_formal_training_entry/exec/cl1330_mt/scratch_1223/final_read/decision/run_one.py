"""One made-up seed through seed_stage. Usage: run_one.py <new folder> <seed> <good|bad> <raw|six> [write faults: record names] [take | second | score]
take, second: a fault inside the new module; score: the fit itself fails and must fail as before. Prints counts, never a value."""
import json
import time

from setup_test import *

folder, seed, good, kind, faults = Path(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5:]
plain, state = cl298_core.score_ext, np.random.get_state()[1].copy()


def stop(*_, **__):
    raise MemoryError('made-up fault')


if 'take' in faults or 'second' in faults:
    import decision41
    setattr(decision41, 'take' if 'take' in faults else 'second', stop)
if 'score' in faults:
    cl298_core.score_ext = plain = stop
reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
view, cert, order, binding = d.seed_inputs(seed, 6, good == 'good', reads, kind)
t = time.time()
try:
    z = staged.seed_stage(seed, d.ids, range(d.n), view, d.draws, cert, order, d.Folder(folder, faults), binding)
except MemoryError as e:
    d.check('a fault of the fit itself ends the stage as before, and the port is taken away', ('score' in faults, cl298_core.score_ext is plain), (True, True))
    sys.exit(d.done())
d.check('score_ext is the registered one again; the shared random state was not touched', (cl298_core.score_ext is plain, np.array_equal(state, np.random.get_state()[1])), (True, True))
(folder / 'receipts.json').write_text(json.dumps(dict(handed=staged.handed(z), passed=bool(z.product.gate['pass']), reads=reads, unfinished=staged.unfinished(z), held=z.held is not None),
                                                 indent=1, sort_keys=True), 'utf-8', newline='\n')
print(SIDE, seed, 'gate', z.product.gate['pass'], 'records', len(z.receipts), 'unrecorded', z.unrecorded, 'unfinished', staged.unfinished(z), 'held', z.held is not None, 'reads', reads, 'seconds %.1f' % (time.time() - t))
sys.exit(d.done())
