"""Own tries of findings 1, 3 and 5 on copies of the records of plain_06. Usage: v1_accept.py <new folder>"""
import ctypes, json, shutil, subprocess, sys, types
from ctypes import wintypes
from pathlib import Path
import numpy as np
BASE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
W = BASE / 'first_read_two_kept/code'
RUN = BASE / 'scratch_1224/w/run41/v2/plain_06/root'
sys.path.insert(0, str(W))
import check_records42 as K
import staged_r11 as S
OUT = Path(sys.argv[1]).resolve(); OUT.mkdir()
SEEDS = (20261006, 20261007, 20261008)
src = lambda s: RUN / ('records_%d' % s) / 'stage_01'
two = lambda held: [x for x in held if 'F_gain' in x or 'F_pick' in x]
n = [0]


def copy(seed, skip=(), change={}):
    n[0] += 1
    x = OUT / ('%03d' % n[0]); x.mkdir()
    for p in src(seed).iterdir():
        if p.name not in skip:
            shutil.copy(p, x / p.name)
    for arm, (h, v) in change.items():
        h = dict(h, arrays=[[k, list(np.shape(a))] for k, a in v.items()])
        (x / arm).write_bytes(S.wire(h) + b''.join(np.asarray(a).astype('<f8').tobytes() for a in v.values()))
    return x


def tell(name, x, M=K):
    code, f, state, c, held, line = M.verdict(x)
    print('%-62s exit %d refused %s C %s two %s%s' % (name, code, f[:3], state, two(held), '' if line.startswith('seed ') else ' FIRST LINE ' + line), flush=True)
    return code, f, held


# 1: a fault while one file is read, at the first and at the second reading of it
print('--- finding 1')
right = Path.read_bytes


def failing(name, at, error):
    seen = [0]

    def f(self):
        if self.name == name and OUT in self.parents:
            seen[0] += 1
            if seen[0] == at:
                raise error
        return right(self)
    return f


text = (W / 'check_records42.py').read_text('utf-8')
old1 = "            own = []\n            if latest(self.folders, arm) is None:\n                held.append(arm + ': absent, it was not kept')\n                continue\n            self.open(arm, self.pin, ARRAYS[arm] if passed else [], PLAIN | MORE[arm][not passed], own)\n"
new1 = "            own = []\n            try:\n                if latest(self.folders, arm) is None:\n                    held.append(arm + ': absent, it was not kept')\n                    continue\n                self.open(arm, self.pin, ARRAYS[arm] if passed else [], PLAIN | MORE[arm][not passed], own)\n            except Exception as e:\n                own.append('%s: not readable, %s' % (arm, type(e).__name__))\n"
assert text.count(old1) == 1
R = types.ModuleType('repaired'); R.__file__ = str(W / 'check_records42.py')
exec(compile(text.replace(old1, new1), 'repaired', 'exec'), R.__dict__)
x = copy(20261006)
tell('as it is', x)
for name in ('F_gain', 'F_pick'):
    for at in (1, 2):
        for label, M in (('program', K), ('repaired', R)):
            Path.read_bytes = failing(name, at, OSError(5, 'Input/output error'))
            try:
                tell('%s: OSError at reading %d of the file, %s' % (name, at, label), x, M)
            finally:
                Path.read_bytes = right
# in its own process, with the file held open without sharing; the verdict line as seed41.acceptance() reads it
k = ctypes.WinDLL('kernel32', use_last_error=True)
k.CreateFileW.restype = wintypes.HANDLE
k.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
k.CloseHandle.argtypes = [wintypes.HANDLE]
for name in ('F_gain', 'F_pick'):
    h = k.CreateFileW(str(x / name), 0x80000000, 0, None, 3, 0, None)
    p = subprocess.run([sys.executable, '-B', '-s', str(W / 'check_records42.py'), str(x)], capture_output=True)
    k.CloseHandle(h)
    said = p.stdout.decode('utf-8', 'replace').split('\n')[-2:-1]
    rc = p.returncode if p.returncode in (0, 1, 3) and said and said[0].startswith(('F ACCEPTED, C ', 'F REFUSED, C ')) else -1
    print('own process, %s held: returncode %d, rc in seed41 %d, last line %r' % (name, p.returncode, rc, said))

for seed in SEEDS:
    print('--- findings 3 and 5, seed', seed)
    rec = lambda a: K.record((src(seed) / a).read_bytes())
    (hg, vg), (hp, vp), (hs, vs) = map(rec, ('F_gain', 'F_pick', 'F_statistics'))
    size = vg['replacements'].astype(int); first = np.cumsum(size) - size; j = vs['S_choice'].astype(int); at = np.flatnonzero(j >= 0)
    # 3: absent, and there but refused for something that has nothing to do with the gain
    tell('F_statistics absent', copy(seed, skip=('F_statistics',)))
    tell('F_product absent', copy(seed, skip=('F_product',)))
    tell('F_statistics there, one unknown entry in its header', copy(seed, change=dict(F_statistics=(dict(hs, unit='mm 1'), vs))))
    tell('F_projection absent', copy(seed, skip=('F_projection',)))
    # 5.1
    g = np.zeros(len(vg['gain'])); g[first[at] + j[at]] = vg['gain'][first[at] + j[at]]
    tell('0 but where S chose', copy(seed, change=dict(F_gain=(hg, dict(vg, gain=g)))))
    tell('0 but where S chose, shift told 1e9', copy(seed, change=dict(F_gain=(dict(hg, largest_shift_mm=1e9), dict(vg, gain=g)))))
    tell('right gains, shift told 1e9', copy(seed, change=dict(F_gain=(dict(hg, largest_shift_mm=1e9), vg))))
    # 5.2
    d, q = vp['draws'].copy(), vp['pick'].copy()
    a, b = int(np.flatnonzero(d == 0)[0]), int(np.flatnonzero((d > 0) & (size > 0))[0])
    d[a], d[b], q[b] = 20, 0, -1
    tell('draws of two windows exchanged', copy(seed, change=dict(F_pick=(hp, dict(draws=d, pick=q)))))
    # 5.3
    tell('no winner anywhere', copy(seed, change=dict(F_pick=(hp, dict(vp, pick=np.full_like(vp['pick'], -1))))))
    # 5.4
    tell('gate not known', copy(seed, skip=('F_product', 'F_statistics', 'F_acted')))
    tell('gate not known, the two absent', copy(seed, skip=('F_product', 'F_statistics', 'F_acted', 'F_gain', 'F_pick')))
    # the note's example, and whether the bound alone sees it
    rolled = np.concatenate([np.roll(vg['gain'][p:p + q], 1) for p, q in zip(first, size)])
    tell('menus moved by one place', copy(seed, change=dict(F_gain=(hg, dict(vg, gain=rolled)))))
print('done')
