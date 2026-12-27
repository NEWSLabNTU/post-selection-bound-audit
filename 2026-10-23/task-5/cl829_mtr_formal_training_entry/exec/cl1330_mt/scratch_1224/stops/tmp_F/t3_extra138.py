"""Area F: is a ratio of item 12a without a value refused by both acceptance programs? Functions of V/code called on made-up numbers; nothing of the program is started, nothing written."""
import sys
from pathlib import Path
import numpy as np
V = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_s_donor/code')
sys.path.insert(0, str(V))
import check_extra42 as X
from fit29 import joint
n = 25
M = np.random.default_rng(1).integers(0, n, (2000, n))
c = joint.placebo(np.linspace(.1, 1, n), np.zeros(n), M)           # every true gain 0: Top-1 is the best of the six in every window
print('placebo with a mean true gain of 0:', c)
bad = X.contents('statistics', dict(beside_the_tables=dict(item_12a={'native|donor': dict(per={'20261007': c})})), set())
print('check_extra42.contents says:', bad)
print('the condition of check_records42.py:441 on the same cell:', set(c) >= {'n', 'used', 'empty'} and c['n'] <= n and (c['used'] <= 4 or c.get('point') is not None))
