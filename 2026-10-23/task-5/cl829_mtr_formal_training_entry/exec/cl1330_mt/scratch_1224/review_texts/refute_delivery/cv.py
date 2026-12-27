import sys
sys.path.insert(0, 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/code')
import numpy as np, ledger41
seen = np.ones(21, bool)
for dt in (.1, .101, .11, .2):
    t = np.concatenate([-.1 * np.arange(19, 0, -1) - dt, [-dt, 0.]])          # the last step lasts dt, the ones before 0.1
    xy = np.stack([10. * t, 0 * t], 1)                                         # true speed 10 m/s
    end = ledger41.latest_pair(xy, seen)[-1]
    print('last step %.3f s, true 10 m/s: end after 3 s at %.3f m instead of 30, off by %.3f m' % (dt, end[0], end[0] - 30))
