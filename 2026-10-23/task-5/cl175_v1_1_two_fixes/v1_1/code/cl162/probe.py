"""CL162 timing probe (synthetic labels): one short fit per learned policy, scoring and candidate evaluation."""
import json
import sys
import time

import numpy as np

from . import core as C
from . import labels as LB


def main(feat, labdir, out, device='cpu', threads=8, steps=200):
    cfg = C.Config(budgets=(steps,), device=device, threads=threads)
    C.setup_torch(cfg)
    t = time.time()
    dev = C.Dev(feat)
    lab = LB.open_label_table(labdir, feat)
    res = {'load_s': time.time() - t, 'device': device, 'threads': threads, 'steps': steps}
    days = set(range(len(dev.day_names))) - dev.fold_days(0) - dev.fold_days(1)
    log = []
    for p in ('G_direct', 'P_del', 'G_rank'):
        t = time.time()
        std, snaps, net = C.train(dev, lab, 0, p, days, 123, cfg, steps, log)
        res[p + '_fit_s'] = time.time() - t
        res[p + '_rows'] = log[-1]['train_rows']
        wins = np.sort(dev.widx[dev.days_mask(dev.fold_days(1)) & dev.repl])
        t = time.time()
        pr = C.predict(dev, cfg, p, std, snaps[steps], net, C.rows_of(dev, p, wins))
        sc, best, pb = C.window_scores(dev, p, wins, pr)
        res[p + '_score_fold1_s'] = time.time() - t
    t = time.time()
    wins = np.sort(dev.widx[dev.days_mask(days) & dev.repl])
    e, sc, best = C.hcv_scored(dev, wins)
    C.candidate_table(dev, lab, 0, 'swap', days, {None: (e, sc, best, None)})
    res['candidate_table_12pts_s'] = time.time() - t
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), int(sys.argv[6]))
