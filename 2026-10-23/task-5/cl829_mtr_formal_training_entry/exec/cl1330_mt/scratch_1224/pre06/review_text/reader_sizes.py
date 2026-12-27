"""Cold reader: what do the sizes in the table of trials mean? Only truths53.py is used, with window names of my own (w0..w5857); no ledger, no label.
Prints for the noise parameter .45 and .9: median distance at the last frame (3 s), median of the mean over 30 frames; for SHAPE the last value (its mean is one).
Beside it, which of the four plantings (none, A, B, AB) are in TRIALS_CITED.txt for each of the eight groups of the table."""
import re
import sys
from pathlib import Path

import numpy as np

X = Path(__file__).resolve().parents[3] / 'first_read_pre06'
sys.path.insert(0, str(X / 'rehearsal'))
import truths53 as t

print('SHAPE: mean %.3f, last frame %.3f' % (t.SHAPE.mean(), t.SHAPE[-1]))
for m in (.45, .9):
    for axis in ('along', 'across'):
        e = np.stack([t.noise('reader', 'w%d' % i, m, axis) for i in range(5858)])
        d = np.linalg.norm(e, axis=2) * 1000
        print('noise %.2f %s | last frame median %.0f mm | mean over 30 frames median %.0f mm, mean %.0f mm' % (m, axis, np.median(d[:, -1]), np.median(d.mean(1)), d.mean()))
text = (X / 'records/TRIALS_CITED.txt').read_text('utf-8')
have = {}
for line in text.split('\n'):
    k = re.match(r'(cal1),(along|across),([\d.]+),(\d+),([\d.]+),(\w+)\s', line)
    if k:
        have.setdefault(k.groups()[1:5], set()).add(k.group(6))
for k, v in sorted(have.items()):
    print(k, 'there', sorted(v), '| not there', sorted({'none', 'A', 'B', 'AB'} - v))
