"""B4 extra (ruling D2): S0 outputs of the same checkpoint under matmul precision 'highest' vs 'medium', per window.
Label-free: forwards the cached S0 inputs only.  usage: python -B s0_precision_diff.py CACHE BOUND_JSON UR CKPT SHA WINDOWS OUT"""
import json
import sys

import numpy as np

sys.path.insert(0, '.')
from cl131 import cache_build as CB
from cl131.model_adapter import load_checkpoint_model, top1


def main(cache, bound, ur, ckpt, sha, windows, out):
    import torch
    wins = [l.strip() for l in open(windows, encoding='utf-8') if l.strip()]
    _, rows = CB.cache_index(cache)
    data = []
    for w in wins:
        meta, arr = CB.load_window(cache, rows[w])
        if meta['status'] == 'cached':
            data.append((w, arr))
    ad = load_checkpoint_model(ur, json.load(open(bound, encoding='utf-8')), ckpt, sha, 'cuda:0', 'highest')
    res = {}
    for prec in ('highest', 'medium', 'highest'):
        torch.set_float32_matmul_precision(prec)
        outs = []
        for w, a in data:
            t, p = ad.forward(a['s0_obj_trajs'][None], a['s0_obj_trajs_mask'][None], a['w_map_polylines'][None],
                              a['w_map_polylines_mask'][None], np.zeros(1, np.int64))
            outs.append((t[0], p[0]))
        res.setdefault(prec, []).append(outs)
    hi, hi2, med = res['highest'][0], res['highest'][1], res['medium'][0]
    per = []
    for k, (w, _) in enumerate(data):
        dxy = float(np.max(np.hypot(*(hi[k][0][..., :2] - med[k][0][..., :2]).transpose(2, 0, 1))))
        per.append({'window_id': w, 'max_xy_m': dxy, 'max_abs_all_params': float(np.max(np.abs(hi[k][0] - med[k][0]))),
                    'max_prob': float(np.max(np.abs(hi[k][1] - med[k][1]))),
                    'top1_same': int(top1(hi[k][1])) == int(top1(med[k][1])),
                    'highest_repeat_bitwise': hi[k][0].tobytes() == hi2[k][0].tobytes() and hi[k][1].tobytes() == hi2[k][1].tobytes()})
    rep = {'windows': len(per), 'per_window': per, 'max_xy_m': max(r['max_xy_m'] for r in per),
           'max_prob': max(r['max_prob'] for r in per), 'top1_changes': sum(not r['top1_same'] for r in per),
           'highest_repeat_all_bitwise': all(r['highest_repeat_bitwise'] for r in per), 'model': ad.identity,
           'note': 'intermediate checkpoint; not a result'}
    json.dump(rep, open(out, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print(json.dumps({k: v for k, v in rep.items() if k not in ('per_window', 'model')}))


if __name__ == '__main__':
    main(*sys.argv[1:8])
