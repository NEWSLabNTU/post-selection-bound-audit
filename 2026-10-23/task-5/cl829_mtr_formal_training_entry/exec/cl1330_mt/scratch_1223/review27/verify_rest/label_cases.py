"""labels41.Converted through seed41.Truth on made-up scenes: a want of memory behind the reading; future frames that are not valid. label_cases.py <package> <new folder>"""
import contextlib, io, json, sys
from pathlib import Path
Q = Path(sys.argv[1]); OUT = Path(sys.argv[2]); OUT.mkdir()
sys.path.insert(0, str(Q / 'rehearsal'))
import numpy as np
import labels_try42 as T
L = T.L
L.Converted.PAUSE_S = 0.
ds, route = T.native()
scenes = [T.scene(i, n, i not in (3, 6), d) for i, (n, d) in enumerate([(12, np.float32), (12, np.float32), (5, np.float64), (9, np.float32), (40, np.float32), (45, np.float64), (0, np.float32)])]
with contextlib.redirect_stdout(io.StringIO()):
    inp, counts = T.inputs(OUT / 'inputs', ds, route, scenes)
src = T.reader(inp, counts)
entry, _ = T.labels(OUT / 'right', scenes)
y = T.truth(OUT / 'r0', src, entry).take()


def outcome(t):
    try:
        got = t.take()
        return 'given out, right: %s' % all(np.array_equal(a, b) for a, b in zip(got, y))
    except BaseException as e:
        return '%s %s' % (type(e).__name__, e)


def show(what, t):
    print('###', what, '\n    first:', outcome(t), '| opened', t.opened, '| scanned', t.scanned is not None, '| wrong', dict(t.source.wrong), '| read again', t.source.fit['read_again'], '| compared', t.source.fit['windows'], 'of', len(scenes))
    print('    words the HOLD would offer:', ('stage', 'end') if t.scanned is not None else ('end',))
    print('    asked again:', outcome(t))


real = L.states
left = [0]


def short(tracks):
    if left[0] and len(tracks) == len(scenes[4]['tracks']):
        left[0] -= 1
        raise MemoryError
    return real(tracks)
L.states = short
left[0] = 1
show('one MemoryError while the tracks of window 4 are stacked', T.truth(OUT / 'm1', src, entry))
L.states = real
load = L.Scene.load
class Scene(L.Scene):
    def load(self):
        if left[0]:
            left[0] -= 1
            raise MemoryError
        return super().load()
keep, L.Scene = L.Scene, Scene
left[0] = 1
show('one MemoryError in the unpickling', T.truth(OUT / 'm2', src, entry))
L.Scene = keep
get = src.files.get
def g(path, pin):
    if path.endswith('.pkl') and left[0]:
        left[0] -= 1
        raise MemoryError
    return get(path, pin)
src.files.get = g
left[0] = 1
show('control: one MemoryError in the reading of the bytes', T.truth(OUT / 'm3', src, entry))
del src.files.get


def bad(s, a):
    for k in (1, 4):
        a[k]['tracks'][a[k]['metadata']['sdc_id']]['state']['valid'][35] = False
    T.turned(a[5], 1)
show('windows 1 and 4 with a future frame that is not valid, window 5 turned by 1 degree', T.truth(OUT / 'f1', src, T.labels(OUT / 'f1_files', scenes, T.one(0, bad)(scenes))[0]))
def bad2(s, a):
    a[1]['tracks'][a[1]['metadata']['sdc_id']]['state']['position'][35, 0] = np.nan
show('window 1 with a coordinate that is no number', T.truth(OUT / 'f2', src, T.labels(OUT / 'f2_files', scenes, T.one(0, bad2)(scenes))[0]))
