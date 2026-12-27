set -u
W=/home/thsxw/cl131/cl1005_multiobj/womd; D=$W/diag_free_v3_r2
date -Iseconds; test -e $D && { echo "STOP: $D exists"; exit 3; }
mkdir -m 700 $D
cat > $D/diag_layout.py <<'PYEOF'
"""Diagnosis of the label-free stage failure (free_v3: seed 20261008, one scene at 1.17 mm against 1 mm).  Opens no label.
Changes no tolerance and no earlier output: it locates the difference and compares batch layouts.
 pass 1  all scenes, three seeds, the same requests as wmo_free.py (singles + random deletions in one batch): per-scene max |dxy|.
 pass 2  the 12 worst scenes per seed plus every 100th scene: (a) the same request again, (b) each single action alone,
         (c) the ledger's own function L.run_window with batch 128, (d) the same 128 layout through build_combo.
usage: diag_layout.py CONFIG_FREE CHILD_GPU_JSON OUT.json
"""
import json
import os
import sys
import time

import numpy as np

V = '/home/thsxw/cl131/cl1005_multiobj/womd/v3'
sys.path.insert(0, V)
import wmo_common as U  # noqa: E402
import wmo_child as W  # noqa: E402
import cl1005_core as M  # noqa: E402
from wmo_free import singles  # noqa: E402

cfg = U.load_config(sys.argv[1], U.sha_file(sys.argv[1]))
with open(sys.argv[2], encoding='utf-8') as f:
    ccfg = json.load(f)
I = U.Inputs(cfg, print)          # label-free inputs, read exactly as wmo_free.py does
W.install_guard([d for d in ccfg['deny'] if not d.startswith('/home/thsxw/cl436_womd_reader')])   # the reader package itself lives there
m = W.Models(ccfg)
ids = I.cache.ids


def combo(t, o, i):
    return M.combo_key((o,), ()) if t == 1 else (M.combo_key((), ((o, i),)) if t == 2 else M.combo_key())


def fwd(pos, s, keys):
    n, raw = m.forward(pos, {str(s): keys})
    k = n[str(s)]
    a = np.frombuffer(raw, np.float32)
    return a[:k * 360].reshape(k, 6, 30, 2), a[k * 360:].reshape(k, 6)


def request(pos, si):
    meta = I.metas[ids[pos]]
    acts = singles(meta)
    rd = []
    if int(meta['L_w']) >= 1:
        dr = M.random_deletions(si + 1, int(meta['superset_index']), int(meta['n_occ']))
        rd = [M.combo_key([int(o) for o in dr[k]], ()) for k in M.KS]
    return acts, [combo(*a) for a in acts] + rd


def rows_of(arrays, kind, acts):
    o_l, i_l = np.asarray(arrays['o_slot']).astype(int), np.asarray(arrays['i_index']).astype(int)
    return [int(np.flatnonzero((kind == t) & (o_l == o) & (i_l == i))[0]) for t, o, i in acts]


def dif(a, b):
    return np.abs(a.astype(np.float64) - b.astype(np.float64))


out = {'started': U.now(), 'tol_m': cfg['tol_m'], 'seeds': {}}
t0 = time.time()
for si, s in enumerate(U.SEEDS):
    worst, top_worst, ade_worst = np.zeros(len(ids)), np.zeros(len(ids)), np.zeros(len(ids))
    for pos, w in enumerate(ids):
        acts, keys = request(pos, si)
        arrays, kind = I.actions(s, w)
        r = rows_of(arrays, kind, acts)
        tr, pr = fwd(pos, s, keys)
        L_tr, L_top = arrays['traj'][r], np.asarray(arrays['top1'])[r].astype(int)
        d = dif(tr[:len(r)], L_tr)
        worst[pos] = d.max()
        dt = d[np.arange(len(r)), L_top]
        top_worst[pos] = dt.max()
        ade_worst[pos] = np.hypot(dt[..., 0], dt[..., 1]).mean(1).max()
    q = [50, 90, 99, 99.9, 100]
    so = {'quantiles_pct': q, 'scene_max_abs_xy_mm': (np.percentile(worst, q) * 1e3).tolist(),
          'scene_max_abs_xy_top1_mode_mm': (np.percentile(top_worst, q) * 1e3).tolist(),
          'scene_max_top1_path_mean_shift_mm': (np.percentile(ade_worst, q) * 1e3).tolist(),
          'scenes_over_1mm': int((worst > 1e-3).sum()), 'scenes_over_0p5mm': int((worst > 5e-4).sum()), 'detail': []}
    pick = sorted(set(np.argsort(-worst)[:12].tolist()) | set(range(0, len(ids), 100)))
    agg = {k: {'max_mm': 0.0, 'scenes_bitwise': 0} for k in ('again', 'alone', 'ledger_fn_128', 'combo_128')}
    for pos in pick:
        w = ids[pos]
        acts, keys = request(pos, si)
        arrays, kind = I.actions(s, w)
        r = rows_of(arrays, kind, acts)
        L_tr, L_pr = arrays['traj'], arrays['probs']
        tr, pr = fwd(pos, s, keys)
        tr2, pr2 = fwd(pos, s, keys)
        al = [fwd(pos, s, [k]) for k in keys[:len(r)]]
        al_t = np.concatenate([x[0] for x in al])
        o_l, i_l = np.asarray(arrays['o_slot']).astype(int), np.asarray(arrays['i_index']).astype(int)
        allk = [combo(int(t), int(o), int(i)) for t, o, i in zip(kind, o_l, i_l)]
        ct, cp = fwd(pos, s, allk)
        meta, arr = m.CB.load_window(m.cache, m.rows[pos])
        res, _ = m.L.run_window(m.ad[str(s)], meta, arr, 128, 'xy30')
        val = {'again': (float(dif(tr2, tr).max()), bool(np.array_equal(tr2, tr) and np.array_equal(pr2, pr))),
               'alone': (float(dif(al_t, L_tr[r]).max()), bool(np.array_equal(al_t, L_tr[r]))),
               'ledger_fn_128': (float(dif(res['traj'], L_tr).max()), bool(np.array_equal(res['traj'], L_tr) and np.array_equal(res['probs'], L_pr))),
               'combo_128': (float(dif(ct, L_tr).max()), bool(np.array_equal(ct, L_tr) and np.array_equal(cp, L_pr)))}
        for k, (x, b) in val.items():
            agg[k]['max_mm'] = max(agg[k]['max_mm'], x * 1e3); agg[k]['scenes_bitwise'] += int(b)
        if worst[pos] >= np.sort(worst)[-3]:
            d = dif(tr[:len(r)], L_tr[r])
            j, mo, fr, ax = np.unravel_index(int(d.argmax()), d.shape)
            so['detail'].append({'pos': pos, 'superset_index': int(I.metas[w]['superset_index']), 'L_w': int(I.metas[w]['L_w']),
                                 'n_actions': len(kind), 'request_batch': len(keys), 'max_mm': float(d.max()) * 1e3, 'action': list(map(int, acts[j])),
                                 'mode': int(mo), 'frame': int(fr), 'axis': int(ax), 'mode_prob': float(L_pr[r[j]][mo]),
                                 'ledger_top1': int(arrays['top1'][r[j]]), 'values_over_1mm': int((d > 1e-3).sum()),
                                 'coordinate_m': float(L_tr[r[j]][mo, fr, ax]), 'per_action_max_mm': (d.reshape(len(r), -1).max(1) * 1e3).tolist(),
                                 'layouts': {k: {'max_mm': v[0] * 1e3, 'bitwise': v[1]} for k, v in val.items()}})
    so['layout_scenes'] = len(pick); so['layout'] = agg
    out['seeds'][str(s)] = so
    print(U.now(), s, json.dumps(so), flush=True)
out['seconds'] = round(time.time() - t0, 1); out['finished'] = U.now(); out['label_access'] = 'none'
U.put_json(sys.argv[3], out)
print('done')
PYEOF
sha256sum $D/diag_layout.py
cat > $D/run.sh <<RUN
. $W/v3/env.sh
cd $D
F=\$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0)
L=\$(for p in \$(nvidia-smi --query-compute-apps=pid --format=csv,noheader -i 0); do ps -o args= -p \$p; done | grep -c -e lat_measure -e latency)
echo "\$(date -Iseconds) card free_mib=\$F latency_jobs=\$L"
[ "\$F" -ge 8192 ] && [ "\$L" = 0 ] || { echo "\$(date -Iseconds) STOP card busy"; exit 5; }
CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=0 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONHASHSEED=0 ionice -c2 -n7 nice -n 19 python -B diag_layout.py $W/cfg_free_v3/config_free.json $W/free_v3/child_gpu.json $D/DIAG.json; rc=\$?
echo "\$(date -Iseconds) diag rc=\$rc"
RUN
nohup setsid bash $D/run.sh > $D/run.log 2>&1 < /dev/null &
echo "pid $!"; sleep 45; cut -c1-600 $D/run.log; cat $W/v3/env.sh; grep -n "export\|setenv\|CUDA\|CUBLAS" $W/v3/wmo_sandbox.sh
echo "=== state end"
