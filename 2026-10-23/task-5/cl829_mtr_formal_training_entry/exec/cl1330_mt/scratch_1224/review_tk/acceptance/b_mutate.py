"""Changed copies of the records of the finished made-up run plain_06, given to verdict() of the new check_records42. Usage: b_mutate.py <new folder>"""
import sys, json, shutil
from pathlib import Path
import numpy as np
W = Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code')
RUN = Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\w\run41\v2\plain_06\root')
sys.path.insert(0, str(W))
import check_records42 as K
import staged_r11 as S
OUT = Path(sys.argv[1]); OUT.mkdir()
count = [0]


def there(seed):
    f = RUN / ('records_%d' % seed) / 'stage_01'
    return {p.name: p for p in f.iterdir()}


def folder(seed, change=(), skip=()):
    x = OUT / ('%02d' % count[0]); count[0] += 1; x.mkdir()
    for k, p in there(seed).items():
        if k not in skip:
            shutil.copy(p, x / k)
    for arm, (h, v) in dict(change).items():
        h = dict(h, arrays=[[k, list(a.shape)] for k, a in v.items()])
        (x / arm).write_bytes(S.wire(h) + b''.join(np.asarray(a).astype('<f8').tobytes() for a in v.values()))
    return x


def show(name, *folders):
    code, f, state, c, held, line = K.verdict(*folders)
    print('%-95s exit %d | refused %s | C %s | about the two: %s' % (name, code, f[:4], state, [x for x in held if 'F_gain' in x or 'F_pick' in x]), '' if line.startswith('seed') else '| ' + line)


for seed in (20261006, 20261007, 20261008):
    print('====', seed)
    rec = lambda a: K.record(there(seed)[a].read_bytes())
    (hg, vg), (hp, vp), (hf, vf), (hs, vs) = map(rec, ('F_gain', 'F_pick', 'F_product', 'F_statistics'))
    size = vg['replacements'].astype(int); first = np.cumsum(size) - size
    j = vs['S_choice'].astype(int)
    print('S acted in', int((j >= 0).sum()), 'of', len(j), 'windows, replaceable', int((size > 0).sum()))
    show('as they are', folder(seed))
    show('both written again without a change', folder(seed, dict(F_gain=(hg, vg), F_pick=(hp, vp))))
    x = folder(seed, dict(F_gain_2=(dict(hg, arm='F_gain_2'), vg)), skip=('F_gain',))
    show('F_gain under its second name', x)
    show('F_product absent', folder(seed, skip=('F_product',)))
    show('F_statistics absent', folder(seed, skip=('F_statistics',)))
    show('F_projection absent', folder(seed, skip=('F_projection',)))
    show('F_product, F_statistics and F_acted absent: gate not known', folder(seed, skip=('F_product', 'F_statistics', 'F_acted')))
    show('... and F_gain and F_pick absent too', folder(seed, skip=('F_product', 'F_statistics', 'F_acted', 'F_gain', 'F_pick')))
    # values where S did not act
    other = np.ones(len(vg['gain']), bool)
    for i in np.flatnonzero(j >= 0):
        other[first[i]:first[i] + size[i]] = False
    g = vg['gain'].copy(); g[other] = 0.
    show('gains put to 0 in every window where S did not act', folder(seed, dict(F_gain=(hg, dict(vg, gain=g)))))
    g = vg['gain'].copy(); g[:] = 0.; at = np.flatnonzero(j >= 0); g[first[at] + j[at]] = vg['gain'][first[at] + j[at]]
    show('gains put to 0 everywhere but at the places S chose', folder(seed, dict(F_gain=(hg, dict(vg, gain=g)))))
    show('the same, and the largest shift told as 1e9 mm', folder(seed, dict(F_gain=(dict(hg, largest_shift_mm=1e9), dict(vg, gain=g)))))
    show('right gains, the largest shift told as 1e9 mm', folder(seed, dict(F_gain=(dict(hg, largest_shift_mm=1e9), vg))))
    show('right gains, the largest shift told in m', folder(seed, dict(F_gain=(dict(hg, largest_shift_mm=hg['largest_shift_mm'] / 1000), vg))))
    # picks
    p = vp['pick'].copy(); p[p >= 0] = 0
    show('every winner put to the first replacement', folder(seed, dict(F_pick=(hp, dict(vp, pick=p)))))
    p = np.full_like(vp['pick'], -1)
    show('no winner anywhere, same_mean told as before', folder(seed, dict(F_pick=(hp, dict(vp, pick=p)))))
    d, p = vp['draws'].copy(), vp['pick'].copy()
    none = int(np.flatnonzero(d == 0)[0]); k = int(np.flatnonzero((d > 0) & (size > 0))[0])
    d[none], d[k] = 20, 0; p[k] = -1
    show('the window without a donor and one with donors told the other way round', folder(seed, dict(F_pick=(hp, dict(draws=d, pick=p)))))
    # faults of the file alone
    a, b = folder(seed), OUT / ('%02d' % count[0]); count[0] += 1; b.mkdir(); shutil.copy(there(seed)['F_gain'], b / 'F_gain')
    show('a second F_gain in the folder of finish()', a, b)
    x = folder(seed)
    right = Path.read_bytes

    def broken(self):
        if self.name == 'F_gain' and str(self).startswith(str(OUT)):
            raise OSError(5, 'Input/output error')
        return right(self)
    Path.read_bytes = broken
    try:
        show('F_gain cannot be read (OSError 5), everything else whole', x)
    finally:
        Path.read_bytes = right
    x = folder(seed); (x / 'F_gain').write_bytes(b'')
    show('F_gain empty', x)
    x = folder(seed); (x / 'F_gain').write_bytes(there(seed)['F_gain'].read_bytes()[:-3])
    show('F_gain three bytes short', x)
