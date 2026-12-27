"""Write the public diff of the extension isolation (recommendation 9b416fa3 section 3 item 3: "重算时程序改了哪一处
（扩展隔离），差异公开") (research 11, 2026-12-25; new file only).
Left: the package's projected.py (T5 copy ndp_s5_port\\nl04\\code\\tree\\...\\cl1114_h\\projection\\projected.py, digest
5fb6d2b0..., the digest the package inventory FILES.json lists), lines 221-284: pair() and joint().
Right: t1_iso.py r3 (869341b2..., placed on 241 by stage 2 with its digest checked), lines 85-224: pair_iso(),
make_joint() (which returns the replacement joint) and install().
The post-hoc part of t1_iso.py (lines 228-372, not registered) and the unchanged files are not in the diff; t1_iso.py
is delivered whole beside it.
usage: python -I -B make_diff_01.py"""
import difflib
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
K11 = HERE.parents[2]
LEFT = K11 / 'ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1114_h/projection/projected.py'
RIGHT = HERE.parent / 'host241' / 't1_iso.py'
WANT = {LEFT: '5fb6d2b0e44c24f52a04f8379b9ab6295a93704f58df239fdfcebc418a28c3e1',
        RIGHT: '869341b2821291073ab43cd6d89463e134fc87e84ab426af82c7369774396f20'}
sha = lambda b: hashlib.sha256(b).hexdigest()
for p, w in WANT.items():
    assert sha(p.read_bytes()) == w, p.name
lft = LEFT.read_text(encoding='utf-8').splitlines(keepends=True)
rgt = RIGHT.read_text(encoding='utf-8').splitlines(keepends=True)
assert lft[220].startswith('def pair(') and lft[240].startswith('def joint(') and len(lft) == 284
assert rgt[84].startswith('def pair_iso(') and rgt[215].startswith('def install(') and rgt[223].strip() == 'return original'
head = ('# Extension isolation of the NDPNet WOMD T1 rejoin: projected.py pair()+joint() (package, 5fb6d2b0..., lines\n'
        '# 221-284) against t1_iso.py pair_iso()+make_joint()+install() (r3, 869341b2..., lines 85-224).\n'
        '# main.py, projected.py and wrappers.py run unchanged; install() swaps the attribute projected.joint at run time.\n'
        '# Note: t1_iso.py\'s docstring cites projected.joint as "lines 270-306"; in the package file joint() is lines\n'
        '# 241-284 (a citation error in the docstring, no effect on the code).\n')
body = ''.join(difflib.unified_diff(lft[220:284], rgt[84:224], fromfile='projected.py (package) lines 221-284',
                                    tofile='t1_iso.py r3 lines 85-224', n=3))
out = HERE / 'DIFF_EXTENSION_ISOLATION_NDP_T1_20261225.diff'
with open(out, 'xb') as f:
    f.write((head + body).encode('utf-8'))
print('WROTE', out.name, len((head + body).encode('utf-8')), sha(out.read_bytes()), 'lines', (head + body).count('\n'))
