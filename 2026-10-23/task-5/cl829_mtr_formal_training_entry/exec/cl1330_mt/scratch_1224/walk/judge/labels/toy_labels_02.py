"""Toy checks for findings 2, 3, 4, 5, 11. Made-up scenes only; nothing real is opened. Usage: toy_labels_01.py <new folder below judge/labels>"""
import contextlib
import importlib
import io
import json
import os
import pickle
import sys
import types
from pathlib import Path
from types import SimpleNamespace as NS

FINAL = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
sys.path.insert(0, str(FINAL / 'rehearsal'))
import numpy as np
import labels_try42 as T                                  # puts code/ and watch/ on the path

L, seed41, look41 = T.L, T.seed41, T.look41
common41 = seed41.c
from store41 import Refused, sha, wire

base = Path(sys.argv[1]).resolve()
assert base.parent == Path(__file__).resolve().parent and not base.exists()
base.mkdir()


def say(name, *got):
    sys.__stdout__.write('%s\n    %s\n' % (name, ' | '.join(map(str, got))))
    sys.__stdout__.flush()


ds, route = T.native()
scenes = [T.scene(i, n, i not in (3, 6), np.float32) for i, n in enumerate([12, 12, 5, 9, 36, 8, 0, 7, 6])]
with contextlib.redirect_stdout(io.StringIO()):
    inp, counts = T.inputs(base / 'inputs', ds, route, scenes)
src = T.reader(inp, counts)
entry, expected = T.labels(base / 'right', scenes)
ids = [s['id'] for s in scenes]
L.Converted.PAUSE_S = 0.
quiet = contextlib.redirect_stdout


def through_run(t):
    """seed41.Seed.run() itself, with a stage that only asks for the truth, and a person who gives 'stage' while it is offered, at most twice."""
    s, held, orders = object.__new__(seed41.Seed), [], [0]
    s.truth, s.folders, s.r, s.seed = t, [], t.r, T.SEED

    class Done(BaseException):
        pass

    def stage():
        t.take()
        raise Done

    def wait(state, allowed, **more):
        if more['fault']['kind'] == 'Done':
            raise Done
        held.append((state, allowed, more['fault']['kind'], more['fault']['category'], more.get('windows')))
        orders[0] += 1
        return dict(action='stage' if 'stage' in allowed and orders[0] <= 2 else 'end')
    s.stage, s.wait = stage, wait
    with quiet(io.StringIO()):
        try:
            code = s.run()
        except Done:
            code = 'the stage went on with the truth'
    return code, held


def faults(folder, plan, kind=lambda: Refused('file_unreadable')):
    """plan: {index of the scene or 'notes': how often its file cannot be read}"""
    t, get, seen, left = T.truth(base / folder, src, entry), src.files.get, [], dict(plan)

    def broken(path, pin):
        for k in left:
            if (k == 'notes' and path == entry['annotations']['path']) or (k != 'notes' and ids[k] in path and path.endswith('.pkl')):
                if left[k]:
                    left[k] -= 1
                    raise kind()
        if path.endswith('.pkl') or path == entry['annotations']['path']:
            seen.append(path)
        return get(path, pin)
    src.files.get = broken
    try:
        code, held = through_run(t)
    finally:
        del src.files.get
    return t, code, held, seen


# ---- finding 2
six = {k: 9 for k in range(6)}
t, code, held, seen = faults('f2_sixty', {**six, 6: 6})
say('2a six files read at the 10th time, a seventh at the 7th: 60 repeats, all others good', code, held, 'read_again', t.source.fit['read_again'], 'left', t.source.pauses)
t, code, held, seen = faults('f2_sixty_one', {**six, 6: 6, 7: 1})
say('2b the same, and ONE single fault of an eighth file', code, held, 'read_again', t.source.fit['read_again'], 'left', t.source.pauses, 'scene files read well', len({p for p in seen if p.endswith('.pkl')}), 'of', len(ids))
t, code, held, seen = faults('f2_notes', {**six, 6: 6, 'notes': 1})
say('2c the 60 used up by scenes, then one fault of the annotation file', code, held, 'read_again', t.source.fit['read_again'])
t, code, held, seen = faults('f2_memory', {**six, 6: 6, 7: 1}, lambda: MemoryError('made-up'))
say('2d as 2b with no memory instead of unreadable', code, held, 'read_again', t.source.fit['read_again'], 'scene files read well', len({p for p in seen if p.endswith('.pkl')}), 'of', len(ids))

# ---- finding 3: a second class of the converter's package, which is importable at the top only
top = base / 'site'
(top / 'metadrive').mkdir(parents=True)
(top / 'metadrive' / '__init__.py').write_text('')
name = 'metadrive.made_up.second'


def with_second(where):
    """All scenes carry one object of a second class; the module is gone when they are read."""
    mods = {'metadrive': types.ModuleType('metadrive'), 'metadrive.made_up': types.ModuleType('metadrive.made_up'), name: types.ModuleType(name)}
    mods[name].Second = type('Second', (dict,), dict(__module__=name))
    sys.modules.update(mods)
    was, T.kept = T.kept, lambda s: pickle.dumps(s, protocol=pickle.HIGHEST_PROTOCOL)
    try:
        out = []
        for s in scenes:
            s = pickle.loads(pickle.dumps(s))
            s['metadata']['more'] = mods[name].Second(a=1)
            out.append(s)
        return T.labels(base / where, scenes, out)[0]
    finally:
        T.kept = was
        for k in mods:
            sys.modules.pop(k, None)


e3 = with_second('f3')
sys.path.insert(0, str(top))
importlib.invalidate_caches()
m = importlib.import_module('metadrive')
t = T.truth(base / 'run_f3', src, e3)
code, held = through_run(t)
say('3a top of the package loads (%s), the submodule of a second class does not' % bool(m), code, held)
(top / 'metadrive' / 'made_up').mkdir()
(top / 'metadrive' / 'made_up' / '__init__.py').write_text('')
(top / 'metadrive' / 'made_up' / 'second.py').write_text('Other = 1\n')
importlib.invalidate_caches()
t = T.truth(base / 'run_f3b', src, e3)
code, held = through_run(t)
say('3b the submodule loads too, the class is not in it', code, held)
(top / 'metadrive' / 'made_up' / 'second.py').write_text('class Second(dict):\n    pass\n')
importlib.invalidate_caches()
sys.modules.pop(name)
t = T.truth(base / 'run_f3c', src, e3)
code, held = through_run(t)
say('3c the class is there', code, held)
sys.path.remove(str(top))


# ---- finding 4
class Full(io.RawIOBase):
    """A file on a disk that is full for the first n writes that hold the word."""

    def __init__(self, word, n):
        self.word, self.n, self.got = word, n, b''

    def writable(self):
        return True

    def write(self, b):
        b = bytes(b)
        if self.word in b and self.n:
            self.n -= 1
            raise OSError(28, 'made-up')
        self.got += b
        return len(b)


def out_full(n):
    raw = Full(b'labels scanned', n)
    return raw, io.TextIOWrapper(io.BufferedWriter(raw), encoding='utf-8')


good = T.truth(base / 'run_control', src, entry)
with quiet(io.StringIO()):
    y = good.take()
control = (good.selected, good.annotated, good.unannotated, good.unresolved)
same = lambda t: all(np.array_equal(a, b) for a, b in zip(t.y, y)) and (t.selected, t.annotated, t.unannotated, t.unresolved) == control

raw, text = out_full(1)
t = T.truth(base / 'run_f4_out', src, entry)
with quiet(text):
    t.take()
say('4a .out cannot take the line labels scanned, once', 'truth as in the control', same(t), 'what stands in .out afterwards', [json.loads(x)['state'] for x in raw.got.splitlines()])


def access(folder, act):
    """The n-th opening of ACCESS for a note goes through act(file)."""
    t, right = T.truth(base / folder, src, entry), open

    def opening(path, *a):
        f = right(path, *a)
        return act(f)
    seed41.open = opening
    try:
        with quiet(io.StringIO()):
            t.take()
    finally:
        del seed41.open
    p = t.r.path('ACCESS', T.SEED)
    lines = p.read_bytes().split(b'\n')
    return t, lines, p


def no_first_byte(f):
    f.close()
    raise OSError(28, 'made-up')


class Half:
    def __init__(self, f):
        self.f = f

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.f.close()

    def __getattr__(self, k):
        return getattr(self.f, k)

    def write(self, b):
        self.f.write(b[:len(b) // 2])
        self.f.flush()
        raise OSError(28, 'made-up')


t, lines, p = access('run_f4_first', no_first_byte)
say('4b the note behind ACCESS cannot be begun', 'truth as in the control', same(t), 'lines', len([x for x in lines if x]), 'first line whole', json.loads(lines[0])['attempt'])
t, lines, p = access('run_f4_half', Half)
say('4c half a note, then the disk is full', 'truth as in the control', same(t), 'first line whole', json.loads(lines[0])['attempt'], 'rest', lines[1][:40], 'rows the watch reads', len(look41.rows(p)))
with quiet(io.StringIO()):
    t.counted()
say('4d the next note after that', 'rows the watch reads', [x.get('state', 'opened') for x in look41.rows(p)], 'first line whole', json.loads(p.read_bytes().split(b'\n')[0])['attempt'])
t = T.truth(base / 'run_f4_sync', src, entry)
sync, n = os.fsync, [0]


def fsync(fd):
    n[0] += 1
    if n[0] > 1:                                          # the first is the one of ACCESS itself
        raise OSError(5, 'made-up')
    return sync(fd)


os.fsync = fsync
try:
    with quiet(io.StringIO()):
        t.take()
finally:
    os.fsync = sync
say('4e the sync of the note fails', 'truth as in the control', same(t), 'fsync calls', n[0])

# ---- finding 5: the annotation file breaks off in its middle, then 'stage'
t = T.truth(base / 'run_f5', src, entry)
framed, get, opened, left = L.framed, src.files.get, [], [1]


def broken_off(data):
    for k, x in enumerate(framed(data)):
        if k == 4 and left[0]:
            left[0] -= 1
            raise MemoryError('made-up')
        yield x


def noted(path, pin):
    opened.append(Path(path).name)
    return get(path, pin)


L.framed, src.files.get = broken_off, noted
try:
    code, held = through_run(t)
finally:
    L.framed = framed
    del src.files.get
pkl = [x for x in opened if x.endswith('.pkl')]
say('5a broken off after four of %d annotation records, then stage' % sum(1 for _ in framed(Path(entry['annotations']['path']).read_bytes())), code, held, 'all counts and ids as in the control', same(t),
    'scene files opened', len(pkl), 'different', len(set(pkl)), 'annotation file opened', len(opened) - len(pkl))
t = T.truth(base / 'run_f5_late', src, entry)
need, left = seed41.need, [1]


def once(ok, word):
    if word == 'annotation_form' and left[0]:
        left[0] -= 1
        raise MemoryError('made-up')
    return need(ok, word)


seed41.need = once
try:
    code, held = through_run(t)
finally:
    seed41.need = need
say('5b no memory in the few lines BEHIND the annotation file (seed41.py:99-104), then stage twice', code, held)

# ---- finding 11
msg = lambda i, labelers: json.dumps(dict(id=ids[i], labelers=labelers)).encode()
names = lambda i: [k for k in scenes[i]['tracks'] if k != scenes[i]['metadata']['sdc_id']]
a0, a1, a2, a4, a5 = (names(i) for i in (0, 1, 2, 4, 5))
said = [msg(1, [['999999', 'x-1'], ['999998', '999999']]),                       # rows, and none is an object of the scene: 3 different
        msg(2, [[a2[0], '999999']]),                                            # one of two
        msg(4, [[a4[0], a4[1]], [a4[0], ' 0%s ' % a4[1]]]), msg(4, [[a4[2], a4[0]]]),        # several rows, two records, repeated names
        msg(5, []),                                                              # a record without a labeler
        json.dumps(dict(id='elsewhere', labelers=[['1']])).encode()]             # windows 0, 3, 6, 7, 8: no rows at all
want = [None, frozenset(), frozenset(a2[:1]), None, frozenset(a4[:3]), frozenset(), None, None, None]
e11 = json.loads(json.dumps(entry))
tf = T.put(base / 'f11' / 'notes.tfrecord', T.framed(said))
d = json.loads(Path(entry['bindings']['path']).read_bytes())
d['annotations'].update(tf)
e11.update(annotations=tf, bindings=T.put(base / 'f11' / 'bound.json', wire(d)))
t = T.truth(base / 'run_f11', src, e11)
with quiet(io.StringIO()):
    t.take()
say('11a no rows / none matches / one of two / several rows and records / a record without a labeler', 'ids as written down before', t.selected == want, 'annotated', t.annotated,
    'unannotated', t.unannotated, 'wanted 5', 'unresolved', t.unresolved, 'wanted 4')
from fit29 import items18_k31, statistics_core as SC
rng = np.random.default_rng(3)
D = rng.normal(size=(31, 3))
fit = SC.additive(D, 0)[1]
w = dict(outside=[dict(track_id=str(k), rank=32 + k, history_valid_frames=21, object_type='VEHICLE') for k in range(3)],
         context=[dict(track_id=str(10 + k), rank=1 + k, history_valid_frames=21, object_type='VEHICLE') for k in range(31)])
none = items18_k31.label_values_formal(SC, w, None, fit, (7., 14.), 0, D, rng.normal(size=31), (0, 0), True)
empty = items18_k31.label_values_formal(SC, w, frozenset(), fit, (7., 14.), 0, D, rng.normal(size=31), (0, 0), True)
say('11b the label rows of a window', 'without rows: %d values' % len(none), 'rows but none matches: %d values, selected_rate %s, main %s' % (len(empty), empty['label_in_selected_rate'], empty['label_in_main']))
