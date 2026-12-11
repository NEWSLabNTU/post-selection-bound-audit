"""CL1005 step 0: label-free CPU forward speed and ledger reproduction probe (seed 20261007, a few windows).
Reads only cache_v2 inputs and ledger shards; no truth.  Writes nothing except stdout."""
import json
import sys
import time

import numpy as np
import torch

from cl131 import cache_build as CB
from cl131 import ledger as LG
from cl131 import semantics as S
from cl131.common import load_json, AGENT_FIELDS
from cl131.model_adapter import load_checkpoint_model

C = '/home/thsxw/cl131/formal_s20261007'
UR = '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
CK = C + '/ckpt/epoch=100-b32f9d9371c094e85.ckpt'
CS = 'e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645'

torch.set_num_threads(int(sys.argv[1]))
ad = load_checkpoint_model(UR, load_json(C + '/code/bound_seed2.json'), CK, CS, 'cpu', 'highest')
print('threads', torch.get_num_threads(), 'identity', json.dumps({k: ad.identity[k] for k in ('device', 'torch', 'matmul_precision')}))
_, crows = CB.cache_index(C + '/cache_v2')
lrows = LG._ledger_rows(C + '/ledger')
wids = sorted(crows)
picked = [w for w in wids if len(lrows[w]) and lrows[w]['n_actions'] > 400][:4]
tot_n, tot_t, maxd, maxp, flips = 0, 0.0, 0.0, 0.0, 0
for wid in picked:
    meta, arrays = CB.load_window(C + '/cache_v2', crows[wid])
    larr, side = LG.load_shard(C + '/ledger', lrows[wid])
    s0, cand = LG.window_batches(meta, arrays)
    acts = LG.actions_for(meta)
    mp, mm = arrays['w_map_polylines'], arrays['w_map_polylines_mask']
    for bs in (128, 37):
        chunk = acts[:bs]
        built = S.build_actions(s0, cand, chunk)
        t0 = time.time()
        t, p = ad.forward(built['obj_trajs'], built['obj_trajs_mask'], np.broadcast_to(mp, (bs,) + mp.shape),
                          np.broadcast_to(mm, (bs,) + mm.shape), np.zeros(bs, dtype=np.int64))
        dt = time.time() - t0
        tot_n += bs; tot_t += dt
        ref_t, ref_p = larr['traj'][:bs], larr['probs'][:bs]
        d = float(np.max(np.abs(t[:, :, :30, :2] - ref_t[:, :, :30, :2])))
        dp = float(np.max(np.abs(p - ref_p)))
        fl = int(np.sum(np.argmax(p, 1) != np.argmax(ref_p, 1)))
        maxd, maxp, flips = max(maxd, d), max(maxp, dp), flips + fl
        print('%s bs=%d n_act=%d sec=%.3f rate=%.1f/s max|dxy|=%.3e m max|dp|=%.3e top1_flips=%d'
              % (wid, bs, len(acts), dt, bs / dt, d, dp, fl))
print('TOTAL items=%d sec=%.2f rate=%.1f/s max|dxy|=%.3e max|dp|=%.3e flips=%d' % (tot_n, tot_t, tot_n / tot_t, maxd, maxp, flips))
