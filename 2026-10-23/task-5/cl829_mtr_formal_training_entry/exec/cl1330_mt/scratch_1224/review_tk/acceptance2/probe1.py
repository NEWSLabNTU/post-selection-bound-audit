"""Own probes against the present check_records42.py on the finished made-up run next_runs2/plain_01. Writes only below its own folder."""
import io
import json
import os
import shutil
import sys
import contextlib
from pathlib import Path

import numpy as np

MT = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
sys.path.insert(0, str(MT / 'first_read_two_kept/code'))
import check_records42 as K
import kept43

OUT = Path(sys.argv[1])
OUT.mkdir()
SRC = MT / 'scratch_1224/tk/next_runs2/plain_01/root/records_20261006/stage_01'
canon = lambda x: json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=True).encode() + b'\n'
n = [0]


def folder(skip=()):
    n[0] += 1
    x = OUT / ('f%02d' % n[0])
    x.mkdir()
    for p in SRC.iterdir():
        if p.name not in skip:
            shutil.copy(p, x / p.name)
    return x


def write(x, arm, h, v, name=None):
    h = dict(h, arrays=[[k, list(a.shape)] for k, a in v.items()])
    (x / (name or arm)).write_bytes(canon(h) + b''.join(np.asarray(a, '<f8').tobytes() for a in v.values()))


def load(arm):
    h, v = K.record((SRC / arm).read_bytes())
    return json.loads(json.dumps(h)), {k: np.array(a) for k, a in v.items()}


def show(label, x):
    code, f, state, c, held, line = K.verdict(str(x))
    print('%-75s exit %s | refused %s | C %s %s | held %s | %s' % (label, code, f[:3], state, c[:2], [w for w in held if 'F_gain' in w or 'F_pick' in w or 'F_decision' in w], line))
    return code, f, held


print('meaning as in SHAPES', all('\t'.join((a, 'meaning', 'text ' + kept43.MEANING[a])) in K.SHAPES for a in kept43.MEANING))
show('as it is', SRC)

# 1. a file whose stat fails (python 3.12: is_file raises on EIO)
for arm in ('F_gain', 'F_pick'):
    x = folder()
    right = Path.stat

    def broken(self, *a, **k):
        if self.name == arm:
            raise OSError(5, 'Input/output error')
        return right(self, *a, **k)
    Path.stat = broken
    try:
        show('1 stat of %s fails with EIO, its bytes are readable' % arm, x)
    finally:
        Path.stat = right

# 2. two files of one name in two folders, and F_gain beside F_gain_1
x, y = folder(), OUT / 'second'
y.mkdir()
shutil.copy(SRC / 'F_gain', y / 'F_gain')
code, f, state, c, held, line = K.verdict(str(x), str(y))
print('2 F_gain in two folders:', code, f, state, held)
x = folder()
shutil.copy(SRC / 'F_pick', x / 'F_pick_1')
show('2 F_pick beside F_pick_1', x)

# 3. header without gate; gate said to have failed; gate of the wrong kind; no newline; empty file; a folder of that name
for arm in ('F_gain', 'F_pick'):
    h, v = load(arm)
    x = folder((arm,)); g = dict(h); g.pop('gate'); write(x, arm, g, v); show('3 %s without gate' % arm, x)
    x = folder((arm,)); write(x, arm, dict(h, gate=None), v); show('3 %s gate null' % arm, x)
    x = folder((arm,)); write(x, arm, dict(h, gate=dict(h['gate'], **{'pass': False})), v); show('3 %s gate says failed' % arm, x)
    x = folder((arm,)); (x / arm).write_bytes(b''); show('3 %s empty file' % arm, x)
    x = folder((arm,)); (x / arm).write_bytes(b'\x00' * 5000); show('3 %s zeros' % arm, x)
    x = folder((arm,)); (x / arm).mkdir(); show('3 %s a folder' % arm, x)
    x = folder((arm,)); (x / arm).write_bytes(b'[' * 200000 + b'\n'); show('3 %s nested deep' % arm, x)

# 4. gate not known
x = folder(('F_product', 'F_statistics', 'F_acted'))
show('4 gate not known', x)

# 5. values not tied: another replacement in a window where S acted
h, v = load('F_gain')
s = K.record((SRC / 'F_statistics').read_bytes())[1]
size = v['replacements'].astype(int)
first = np.cumsum(size) - size
acted = np.flatnonzero((s['S_choice'] >= 0) & (size > 1))
w = acted[0]
j = int(s['S_choice'][w])
other = 0 if j else 1
for d in (1., .3 * h['largest_shift_mm'], .9 * h['largest_shift_mm']):
    a = v['gain'].copy()
    a[first[w] + other] += d
    x = folder(('F_gain',)); write(x, 'F_gain', h, dict(v, gain=a))
    show('5 S acted in window %d at %d; the gain at place %d moved by %.3f mm (largest shift %.1f)' % (w, j, other, d, h['largest_shift_mm']), x)
a = v['gain'].copy()
swapped = 0
for w in range(len(size)):                               # every window: all places but the one S chose turned round among themselves
    keep = int(s['S_choice'][w])
    at = [first[w] + k for k in range(size[w]) if k != keep]
    if len(at) > 1:
        a[at] = a[at[::-1]]
        swapped += 1
x = folder(('F_gain',)); write(x, 'F_gain', h, dict(v, gain=a)); show('5 in %d windows the gains of the places S did not choose turned round' % swapped, x)
x = folder(('F_gain',)); write(x, 'F_gain', dict(h, largest_shift_mm=1e9), dict(v, gain=a)); show('5 the same with a shift told as 1e9', x)

# 6. the number in the HELD line, and how often S acted
a = v['gain'].copy()
at = np.flatnonzero(s['S_choice'] >= 0)
a[first[at] + s['S_choice'][at].astype(int)] += .01
x = folder(('F_gain',)); write(x, 'F_gain', h, dict(v, gain=a))
show('6 W1 not met', x)
print('6 native27 of F_product: acted', K.record((SRC / 'F_product').read_bytes())[0]['native27']['acted'], '| counts of F_acted S|F0', K.record((SRC / 'F_acted').read_bytes())[0]['counts']['S|F0'])

# 7. F_decision there and wrong
h, v = load('F_decision')
q = v['projection'].copy()
q[np.flatnonzero(q)[0]] *= 1000
x = folder(('F_decision',)); write(x, 'F_decision', h, dict(v, projection=q))
show('7 F_decision there and wrong', x)
show('7 F_decision absent', folder(('F_decision',)))

# 8. F_projection there, but stored as failed
import projection39
p, pv = load('F_projection')
doc = projection39.not_run(20261006, 'unexpected_ValueError', 'call')
x = folder(('F_projection',)); write(x, 'F_projection', dict(p, document=doc), pv)
code, f, held = show('8 F_projection is there, stored as failed', x)
print('   ', f)
# F_product there, but refused for one entry
p, pv = load('F_product')
x = folder(('F_product',)); write(x, 'F_product', dict(p, more=1), pv)
show('8 F_product is there, refused for one name at the top', x)

# 9. a name in the header that cannot be printed
h, v = load('F_gain')
x = folder(('F_gain',))
write(x, 'F_gain', h, {'replacements': v['replacements'], 'gain\ud800': v['gain']})
code, f, state, c, held, line = K.verdict(str(x))
print('9 exit of verdict', code)
import subprocess
r = subprocess.run([sys.executable, '-B', '-s', str(MT / 'first_read_two_kept/code/check_records42.py'), str(x)], capture_output=True)
print('9 as a program: rc', r.returncode, 'out', r.stdout[-200:], 'err', r.stderr[-160:])

# 10. conditions of the two that no case of kept_try50.py asks for
h, v = load('F_pick')
x = folder(('F_pick',)); write(x, 'F_pick', h, dict(v, pick=v['pick'][:, :19])); show('10 nineteen columns of pick', x)
