date -Iseconds
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007
echo "== locate unitraj dataset code"
for d in /home/thsxw/unitraj_formal/code /mnt/evo/thsxw/unitraj_av2_v1 /home/thsxw/cl131/formal_s20261007/code; do ls -d $d 2>/dev/null; done
F=$(find /home/thsxw/unitraj_formal/code -maxdepth 6 -name base_dataset.py 2>/dev/null | head -3); echo "$F"
for f in $F; do grep -n "center_gt_trajs\b\|center_gt_trajs =\|def transform_trajs_to_center_coords\|rotate_points_along_z\|center_heading" $f | head -30; done
U=$(find /home/thsxw/unitraj_formal/code -maxdepth 6 -name common_utils.py 2>/dev/null | head -1); echo "$U"
[ -n "$U" ] && grep -n "def rotate_points_along_z" -A22 $U
echo "== label-free frame check, seed 2 ledger + cache (all windows)"
cd /tmp && nice -n 19 env CUDA_VISIBLE_DEVICES= PYTHONPATH=$C2/code OMP_NUM_THREADS=4 $PY -B - <<'PYX'
import numpy as np
from cl131 import ledger as L, cache_build as CB
ld='/home/thsxw/cl131/formal_s20261007/ledger'; cd='/home/thsxw/cl131/formal_s20261007/cache_v2'
rows=L._ledger_rows(ld); wids=sorted(rows); ch, crows = CB.cache_index(cd)
lastpos=[]; hist_ang=[]; pred_ang=[]; v=[]
for wid in wids:
    meta, z = CB.load_window(cd, crows[wid])
    e=int(z['w_track_index_to_predict']); pos=z['s0_obj_trajs_pos'][e]; m=z['s0_obj_trajs_mask'][e]
    lastpos.append(pos[-1,:2]); v.append(meta['ego_speed_t0_mps'])
    if m[-1] and m[-6]:
        d=pos[-1,:2]-pos[-6,:2]; hist_ang.append(np.degrees(np.arctan2(d[1],d[0])) if np.hypot(*d)>2.0 else np.nan)
    else: hist_ang.append(np.nan)
    arr, side = L.load_shard(ld, rows[wid]); s0=int(np.flatnonzero(arr['a_type']==0)[0]); m0=int(np.argmax(arr['probs'][s0]))
    t=arr['traj'][s0,m0,:30,:2].astype(float); d=t[9]-np.zeros(2)
    pred_ang.append(np.degrees(np.arctan2(d[1],d[0])) if np.hypot(*d)>2.0 else np.nan)
lastpos=np.array(lastpos); ha=np.array(hist_ang); pa=np.array(pred_ang); v=np.array(v)
print('ego slot index values used: ok; n', len(wids))
print('ego last hist pos |x|,|y| max', np.abs(lastpos).max(axis=0).tolist())
for name,a in (('history (t0 minus t0-0.5s) heading deg',ha),('S0 top1 pred (+1.0s) direction deg',pa)):
    f=a[np.isfinite(a)]; print(name, 'n', len(f), 'quantiles 1/5/50/95/99 of |angle|', np.quantile(np.abs(f),[0.01,0.05,0.5,0.95,0.99]).round(3).tolist())
PYX
echo === end
