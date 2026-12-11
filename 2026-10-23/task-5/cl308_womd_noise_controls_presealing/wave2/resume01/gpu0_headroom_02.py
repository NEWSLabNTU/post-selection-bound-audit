# -*- coding: utf-8 -*-
"""Supersedes gpu0_headroom_n1_2.py, which is kept unchanged.

Why, written before this runs: the first version names pos_20261008_N1_2 and its time window in the code, so it cannot
be run for another partition.  Changes, each applying exactly once: the stage, the window start and end come from the
arguments; the output file is named after the stage.  The calculation, the threshold source and the columns are the same.
usage: gpu0_headroom_02.py METHOD A FROM TO      FROM/TO as YYYYmmdd_HHMMSS, local clock (the stage's start and end)
"""
import pathlib
import re
import sys

if len(sys.argv) != 5 or not all(re.fullmatch(r'\d{8}_\d{6}', x) for x in sys.argv[3:]):
    sys.exit('usage')
m, a, t0, t1 = sys.argv[1:]
name = '%s_%s' % (m, a)
S = pathlib.Path(__file__).resolve().parent
old = (S / 'gpu0_headroom_n1_2.py').read_text(encoding='utf-8')
changes = [
    ("glob('W2B_WATCH_20261123_0[345]*.txt')", "glob('W2B_WATCH_*.txt')"),
    ("'20261123_030041' <= p.stem[-15:] <= '20261123_050447'", "%r <= p.stem[-15:] <= %r" % (t0, t1)),
    ("stage=pos_20261008_N1_2 ", "stage=pos_20261008_%s " % name),
    ("'# CL477 第二波：`pos_20261008_N1_2` 期间 GPU 0 的余量'", "'# CL477 第二波：`pos_20261008_%s` 期间 GPU 0 的余量'" % name),
    ("'- 未核：读数之间的占用；`pos_20261008_N1_3` 准入时的读数（随该分区的核对一并取回）。'",
     "'- 未核：读数之间的占用；下一分区准入时的读数（随该分区的核对一并取回）。'"),
    ("'STATUS_W2_GPU0_HEADROOM_N1_2.md'", "'STATUS_W2_GPU0_HEADROOM_%s.md'" % name),
]
new = old
for x, y in changes:
    if new.count(x) != 1:
        sys.exit('STOP: change does not apply exactly once: %s' % x[:50])
    new = new.replace(x, y)
print('changes applied: %d' % len(changes))
exec(compile(new, 'gpu0_headroom_n1_2.py (as amended by _02)', 'exec'),
     {'__name__': '__main__', '__file__': str(S / 'gpu0_headroom_n1_2.py')})
