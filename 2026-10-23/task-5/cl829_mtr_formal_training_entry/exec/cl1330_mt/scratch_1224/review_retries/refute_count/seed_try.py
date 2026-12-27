"""One seed process for the refutation: the real Seed.run()/wait(), Truth, Converted and Files; only stage() is cut down to the asking for the truth.
Started through parent41.start(). Usage: seed_try.py <release> <sha> <seed> <case> <folder of the case>
The file system itself makes the faults: a handle without sharing makes every open fail, other bytes make the digest fail. What is asked for is counted by an audit hook."""
import contextlib, ctypes, io, json, os, sys, threading, time
from ctypes import wintypes
from pathlib import Path
from types import SimpleNamespace as NS

M = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
sys.path[:0] = [str(M / 'first_read_final/rehearsal'), str(M / 'first_read_final/code'), str(M / 'first_read_fields')]
import numpy as np
import labels_try42 as T
import labels41 as L
import common41 as c
import seed41

case, here = sys.argv[4], Path(sys.argv[5])
seed = int(sys.argv[3])
ds, route = T.native()
scenes = [T.scene(i, n, i not in (3, 6), d) for i, (n, d) in enumerate([(12, np.float32), (12, np.float32), (5, np.float64), (9, np.float32)])]
with contextlib.redirect_stdout(io.StringIO()):
    inp, counts = T.inputs(here / 'inputs', ds, route, scenes)
src = T.reader(inp, counts)
entry, _ = T.labels(here / 'right', scenes)
notes = entry['annotations']['path']
third = next(str(p) for p in Path(entry['converted_root']).rglob('*.pkl') if scenes[2]['id'] in p.name)      # my own folder

k32 = ctypes.WinDLL('kernel32', use_last_error=True)
k32.CreateFileW.restype = wintypes.HANDLE
k32.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
k32.CloseHandle.argtypes = [wintypes.HANDLE]


def shut(path):
    h = k32.CreateFileW(path, 0x80000000, 0, None, 3, 0, None)
    assert h and h != wintypes.HANDLE(-1).value, ctypes.get_last_error()
    return h


asked, tell = {}, here / 'asked.jsonl'
fd = os.open(tell, os.O_WRONLY | os.O_CREAT | os.O_APPEND)


def ear(event, a):
    if event == 'open' and isinstance(a[0], (str, os.PathLike)):
        p = os.fspath(a[0])
        if p == notes or p.endswith('.pkl'):
            asked[p] = asked.get(p, 0) + 1
            os.write(fd, (json.dumps([Path(p).name, asked[p]]) + '\n').encode())


L.Converted.PAUSE_S = .05
doc = json.loads(Path(sys.argv[1]).read_bytes())
doc.update(labels=entry)
r = c.Run(NS(mode='made-up', free=False, doc=doc, sha=sys.argv[2]))


class Short(seed41.Seed):
    def __init__(self):
        self.r, self.seed, self.t0, self.holds, self.folders, self.notes, self.owed = r, seed, time.time(), 0, [], 0, None
        self.truth = seed41.Truth(r, src, seed)

    def stage(self):
        self.truth.take()
        raise RuntimeError('the truth is there; the rest of the stage is not part of this test')


def when(name, act):
    def wait():
        while not (r.admin / name).exists():
            time.sleep(.02)
        act()
    threading.Thread(target=wait, daemon=True).start()


if case == 'notes_shut':                                 # the disk comes back while the question is open
    h = shut(notes)
    when('HOLD_%d_01.json' % seed, lambda: k32.CloseHandle(h))
elif case == 'notes_other_bytes':
    b = Path(notes).read_bytes()
    Path(notes).write_bytes(b[:-1] + bytes([b[-1] ^ 1]))
    when('HOLD_%d_01.json' % seed, lambda: Path(notes).write_bytes(b))
elif case == 'no_memory_behind_the_notes':
    framed, left = L.framed, [1]

    def once(data):
        if left[0]:
            left[0] = 0
            raise MemoryError('made-up')
        return framed(data)
    L.framed = once
elif case == 'dead':                                     # killed from outside while a scene file is asked for again
    L.Converted.PAUSE_S = 1.
    h = shut(third)
elif case == 'torn':                                     # Python's own buffered file on a raw file whose disk is full after 40 bytes, for the first count line alone
    h = shut(notes)
    when('HOLD_%d_01.json' % seed, lambda: k32.CloseHandle(h))
    n = [0]

    class Full(io.FileIO):
        room = 40

        def write(self, b):
            if not self.room:
                raise OSError(28, 'No space left on device')
            k = super().write(bytes(b)[:self.room])
            self.room -= k
            return k

    def opener(path, mode):
        n[0] += 1
        return io.BufferedWriter(Full(path, mode)) if n[0] == 1 else open(path, mode)
    seed41.open = opener
sys.addaudithook(ear)
rc = Short().run()
print(json.dumps(dict(at=c.clock(), label_files=len(asked), asked=sum(asked.values()), again=sum(asked.values()) - len(asked), notes=asked.get(notes, 0), third=asked.get(third, 0))), flush=True)
sys.exit(rc)
