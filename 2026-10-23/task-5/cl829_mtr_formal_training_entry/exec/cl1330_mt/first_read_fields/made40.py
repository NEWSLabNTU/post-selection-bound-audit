"""made38.py (unchanged) with one more kind of windows. change(modes) as there, and
  still   every deletion of every window leaves the paths, IDs and probabilities of S0: no deletion changes anything, so all values
          behind a pooled correlation are equal and it is not defined, although nothing is held back for size"""
import made38
from made38 import *


def change(modes):
    base = made35.window

    def window(seed, i, large, good, kind='raw'):
        m, raw, y, cv, o = base(seed, i, large, good, kind)
        for k in ('traj', 'kept_ids', 'probs'):
            raw[k][1:32] = raw[k][0]
        raw['top1'] = raw['probs'].argmax(1).astype(np.int16)
        raw['kept_traj'] = raw['traj'][np.arange(len(raw['traj']))[:, None], raw['kept_ids']]
        return m, raw, y, cv, o
    if 'still' in modes:
        made35.window = window
    return made38.change(modes)
