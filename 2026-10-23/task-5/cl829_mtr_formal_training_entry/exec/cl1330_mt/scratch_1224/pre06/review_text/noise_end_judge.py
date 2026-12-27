"""How far the made-up noise of truths53.py ends off after three seconds, for made-up window names; and the shape of A at the last frame."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'first_read_pre06/rehearsal'))
import truths53 as t
for name, metres, axis in (('before06', .45, 'across'), ('cal1', .45, 'across'), ('cal1', .9, 'along')):
    e = np.stack([t.noise(name, 'w%05d' % i, metres, axis) for i in range(5858)])
    end = np.linalg.norm(e[:, -1], axis=1)
    mean = np.linalg.norm(e, axis=2).mean(1)
    print(name, metres, axis, '| end after 3 s, median %.3f m' % np.median(end), '| share ending below the nominal size %.2f' % (end < metres).mean(), '| mean over frames, median %.1f mm' % (1000 * np.median(mean)), 'mean %.1f mm' % (1000 * mean.mean()))
print('shape of A and of the push at the last frame, times its mean over the frames: %.2f' % t.SHAPE[-1])
