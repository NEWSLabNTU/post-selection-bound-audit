"""Is read_again what the file system saw? The real labels41.Converted and seed41.Truth on the made-up scenes of labels_try42. Usage: count_try.py <new folder>"""
import contextlib, io, json, sys
from pathlib import Path
M = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(M / 'first_read_final/rehearsal'), str(M / 'first_read_final/code'), str(M / 'first_read_final/watch'), str(M / 'first_read_fields')]
import numpy as np
import labels_try42 as T
import labels41 as L
import look41
import seed41
from store41 import Refused

here = Path(sys.argv[1]); here.mkdir(parents=True)
ds, route = T.native()
scenes = [T.scene(i, n, i not in (3, 6), d) for i, (n, d) in enumerate([(12, np.float32), (12, np.float32), (5, np.float64), (9, np.float32)])]
with contextlib.redirect_stdout(io.StringIO()):
    inp, counts = T.inputs(here / 'inputs', ds, route, scenes)
src = T.reader(inp, counts)
entry, _ = T.labels(here / 'right', scenes)
L.Converted.PAUSE_S = 0.
NOTES = entry['annotations']['path']


def run(name, faults, asks, parse=0, torn=0):
    """faults: list of (test on the path, word, times). asks: how often take() is given (stage ordered again after a failure)."""
    t = T.truth(here / ('run_' + name), src, entry)
    get, opened, left, delivered = src.files.get, {}, [f[2] for f in faults], {}

    def seen(path, pin):
        p = str(path)
        if p == NOTES or p.endswith('.pkl'):
            opened[p] = opened.get(p, 0) + 1
            for i, (test, word, _) in enumerate(faults):
                if left[i] and test(p):
                    left[i] -= 1
                    raise Refused(word)
            delivered[p] = delivered.get(p, 0) + 1
        return get(path, pin)
    src.files.get = seen
    m = [parse]
    if parse:
        framed = L.framed

        def bad(data):
            if m[0]:
                m[0] -= 1
                raise MemoryError('made-up')
            return framed(data)
        L.framed = bad
    if torn:                                             # a disk that is full in the middle of the line
        k = [torn]

        def half(path, mode):
            f = open(path, mode, buffering=0)
            if not k[0]:
                return f
            k[0] -= 1

            class F:
                def write(self, b): f.write(b[:40]); raise OSError(28, 'made-up')
                def __enter__(self): return self
                def __exit__(self, *_): f.close()
            return F()
        seed41.open = half
    out = []
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            for _ in range(asks):
                try:
                    t.take(); out.append('read')
                except (Refused, MemoryError) as e:
                    out.append('%s; scanned %s' % (e, t.scanned is not None))
    finally:
        del src.files.get
        if parse:
            L.framed = framed
        if torn:
            del seed41.open
    path = t.r.path('ACCESS', T.SEED)
    rows = look41.rows(path)
    print('==', name)
    print('   takes:', out)
    print('   label files asked for %d times, %d files, so again: %d   (annotation file asked for %d times, given whole %d times)' % (
        sum(opened.values()), len(opened), sum(opened.values()) - len(opened), opened.get(NOTES, 0), delivered.get(NOTES, 0)))
    print('   lines behind the access record as look41 reads them:', [(x['state'], x['read_again']) for x in rows[1:]])
    print('   look41 says: %s; asked for again %s times' % (rows[-1].get('state', 'label files still being read'), rows[-1].get('read_again', '-')))
    if torn:
        print('   raw tail:', path.read_bytes().split(b'\n', 1)[1])


notes = lambda p: p == NOTES
third = lambda p: scenes[2]['id'] in p
run('nothing_wrong', [], 1)
run('scene_twice_notes_twice', [(third, 'file_unreadable', 2), (notes, 'file_unreadable', 2)], 1)
run('notes_ten_times_then_stage', [(notes, 'file_unreadable', 10)], 2)
run('notes_twenty_times_then_stage_stage', [(notes, 'file_unreadable', 20)], 3)
run('notes_other_digest_once_then_stage', [(notes, 'file_digest', 1)], 2)
run('no_memory_behind_the_notes_then_stage', [], 2, parse=1)
run('line_torn_once_then_stage', [(notes, 'file_unreadable', 10)], 2, torn=1)
run('line_torn_once_label_read', [], 1, torn=1)
