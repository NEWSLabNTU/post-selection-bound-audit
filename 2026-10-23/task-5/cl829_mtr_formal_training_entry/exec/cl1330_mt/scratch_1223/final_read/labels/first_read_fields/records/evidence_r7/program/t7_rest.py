"""1. the defect of t1 seen by the acceptance program, by an interrupt, and the way back while the process lives. 2. F_endpoint r6 against r7. 3. size of rows and truth."""
from common7 import *
import check_records36, tracemalloc
base, later = HERE / 'runs/t1_proj', HERE / 'runs/t1_proj_later'
print('check_records36 on the seed and the folder of finish():', check_records36.verdict(base, later))
print('check_records36 on the seed folder alone:', check_records36.verdict(base))
patch('paths_compute'); z, box, _ = run('t7_int'); reset()
y = snap(z)
def stop(name):
    raise KeyboardInterrupt
try: staged.finish(y, Box(HERE / 'runs/t7_int_later', stop), d.draws)
except KeyboardInterrupt: print('interrupt in the write of finish(): unfinished', staged.unfinished(y), '| held', y.held is not None, '| stored', [k for k in y.receipts if 'projection' in k], state(y)['proj'])
y = snap(z)
staged.finish(y, Box(HERE / 'runs/t7_two', ('F_projection_2', 'F_projection_3')), d.draws)
b = Box(HERE / 'runs/t7_by_hand'); staged.keep(y, b, 'F_projection', lambda: staged.supplement_record(y, y.projection))
print('written by hand from out.projection, which nothing names:', bytes_as_good(y, Files(box, b), 's06'))
a, b = (json.loads((HERE / ('runs/t5_%s_True' % v) / 'F_endpoint').read_bytes().split(b'\n', 1)[0]) for v in ('r6', 'r7'))
print('F_endpoint r6 / r7 differ in', [k for k in b['document'] if a['document'].get(k) != b['document'][k]], [k for k in b if a[k] != b[k] and k != 'document'])
win = [(m, staged.native.decode('MTR', m.slots, m.outs, m.physical, raw), y) for m, raw, y, *_ in (d.window(20261006, i, 0, True, 'raw') for i in range(4, 22))]
for n in ('paths', 'bias', 'ends', 'truth'):
    tracemalloc.start(); r = staged.Rows(z.held.core); t = []; s = tracemalloc.get_traced_memory()[0]
    for m, x, y in win: dict(paths=lambda: r.paths.add(m, x, y), bias=lambda: r.bias.add(x, y, m.history, 1.), ends=lambda: r.ends.add(m, x, y), truth=lambda: t.append(np.array(y)))[n]()
    gc.collect(); print('  %s: %.1f kB a window, %.0f MB for 5,858' % (n, (tracemalloc.get_traced_memory()[0] - s) / len(win) / 1e3, (tracemalloc.get_traced_memory()[0] - s) / len(win) * 5858 / 1e6)); tracemalloc.stop()
