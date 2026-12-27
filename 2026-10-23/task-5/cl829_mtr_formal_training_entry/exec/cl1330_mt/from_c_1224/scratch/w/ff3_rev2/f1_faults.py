"""Faults placed on the new statements of seed_stage. What is left of the seed?  One process, one case after another."""
import json, sys, time
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
sys.path.insert(0, str(F))
import made32 as d
import projection32, profile32, staged_r4 as staged
out = Path(__file__).resolve().parent / 'faults'
out.mkdir()
C, W = projection32.C, projection32.writers
good = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff3/s06')

def case(name, install):
    undo = []
    def patch(obj, attr, new):
        undo.append((obj, attr, getattr(obj, attr))); setattr(obj, attr, new)
    reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
    view, cert, order, binding = d.seed_inputs(d.SEEDS[0], 6, True, reads, 'raw')
    sink = d.Folder(out / name)
    install(patch, reads)
    z, err = None, None
    t = time.time()
    try:
        z = staged.seed_stage(d.SEEDS[0], d.ids, range(d.n), view, d.draws, cert, order, sink, binding)
    except BaseException as e:
        err = type(e).__name__
    for o, a, v in undo: setattr(o, a, v)
    same = {a: (out / name / a).read_bytes() == (good / a).read_bytes() if (out / name / a).exists() else 'no file' for a in ('F', 'F_product', 'F_statistics', 'C', 'C_product')}
    print('\n%s (%.0f s)\n  seed_stage: %s\n  reads %s\n  sealed %s\n  bytes equal to the good run %s\n  handed(out) %s' % (
        name, time.time() - t, 'returned' if z else 'RAISED ' + str(err), reads, [x[:-7] for x in sink.log if x.endswith(' sealed')], same,
        'available' if z else 'NOT available: no receipts for restore()'))
    if z: print('  projection', z.projection['status'], z.projection['failure'], '| 12b', z.profile['status'], z.profile['failure'], '| unrecorded', z.unrecorded)
    sys.stdout.flush()

def raiser(kind):
    def f(*a, **k): raise kind('made up')
    return f
def after_f(function, kind, reads):
    """Normal until the label stream has ended, then raises."""
    def f(*a, **k):
        if reads['F'] >= d.n and reads['second view'] >= d.n: raise kind('made up')
        return function(*a, **k)
    return f
case('memoryerror_in_stream', lambda patch, r: patch(projection32, 'window', raiser(MemoryError)))
case('line266_digest_raises', lambda patch, r: patch(C, 'donor_sequence_sha256', raiser(MemoryError)))
case('clean_raises_after_try', lambda patch, r: patch(W, '_clean', after_f(W._clean, MemoryError, r)))
case('program_file_unreadable_after_the_read', lambda patch, r: patch(C, 'sha256_file', after_f(C.sha256_file, OSError, r)))
case('interrupt_in_projection', lambda patch, r: patch(projection32, 'identity', raiser(KeyboardInterrupt)))
