"""CL1329 supplement to the CL1323 AutoBot WOMD ARM summary. In-memory only, no file access.
Supersedes toff29.py: the existing D_A values are pinned unrounded and compared at 1e-9.
The caller hands over the three original byte buffers after arm20.aggregate has verified
them in the same process (digest, 5,858 scenes, order, folds, replaceability, points).
A = S_F0_action_row >= 0 (-1 is abstention). D = S_F0_total_mm - N6_F0_total_mm.
D_A = mean(A*D), T_off = mean((1-A)*|D|), both over all 5,858 scenes.
Leaves: per-seed and equal-weight T_off, and whether the existing W2 and D_A reproduce.
If either does not reproduce for any seed, T_off is withheld.
"""
import csv, io
from math import fsum, isfinite
from gain20 import SEEDS, require

W2 = (1.9684818468219893, -0.06966713701596358, 1.727037794234794)      # receipt 9679
D_A = (1.9902866072159069, -0.025145031342065336, 1.4570564782405742)   # DA_EXISTING.tsv, column D_A
EPS = 1e-9


def toff(buffers):
    require(tuple(buffers) == SEEDS)
    values, same_w2, same_da = [], [], []
    for seed, w2, da in zip(SEEDS, W2, D_A):
        read = csv.DictReader(io.StringIO(buffers[seed].decode('utf-8-sig')))
        on, off, every = [], [], []
        for i, r in enumerate(read):
            require(int(r['compact_ordinal']) == i)
            repl, j = int(r['replaceable']), int(r['S_F0_action_row'])
            require(repl in (0, 1) and j >= -1 and (repl == 1 or j == -1))
            d = float(r['S_F0_total_mm']) - float(r['N6_F0_total_mm'])
            require(isfinite(d))
            every.append(d)
            on.append(d if j >= 0 else 0.)
            off.append(0. if j >= 0 else abs(d))
        n = len(every)
        require(n == 5858)
        same_w2.append(abs(fsum(every) / n - w2) <= EPS)
        same_da.append(abs(fsum(on) / n - da) <= EPS)
        values.append(fsum(off) / n)
    ok = all(same_w2) and all(same_da)
    return dict(T_off_mm=tuple(values) + (fsum(values) / 3,) if ok else None,
                reproduced=dict(W2=tuple(same_w2), D_A=tuple(same_da)))
