date -Iseconds; uptime
nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
N=/home/thsxw/cl131/cl240_placebo
test -e $N && echo "TARGET_EXISTS" || echo "target_absent_ok"
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007; L3=/home/thsxw/cl131/formal_s20261008/ledger; L1=/home/thsxw/cl131/formal_s20261006/ledger
W1=/home/thsxw/cl131/formal_s20261006/cl182; W3=/home/thsxw/cl131/formal_s20261008/cl167; S151=/home/thsxw/cl131/cl151_scoring; S152=/home/thsxw/cl131/cl152_desc
echo "== files"
ls -la $W1/desc/out $W3/desc/out $S152/out 2>&1 | grep -i "window_quant\|BANDS\|out:"
sha256sum $W1/desc/out/window_quantities.csv $W3/desc/out/window_quantities.csv $S152/out/window_quantities.csv $S152/stat_inference.py $S152/inputs/development_v2_full_recordings.csv $W1/unlock_scoring.json $S151/unlock_scoring.json $W3/unlock_scoring.json $L1/HEADER.json $C2/ledger/HEADER.json $L3/HEADER.json
for u in $W1/unlock_scoring.json $S151/unlock_scoring.json $W3/unlock_scoring.json; do cat $u; echo; done
head -c 600 $S152/out/window_quantities.csv; echo
echo "== ledger shard probe"
cd /tmp && nice -n 19 env CUDA_VISIBLE_DEVICES= PYTHONPATH=$C2/code OMP_NUM_THREADS=2 $PY -B - <<'PYX'
import json, numpy as np
from cl131 import ledger as L, cache_build as CB
ld='/home/thsxw/cl131/formal_s20261007/ledger'; cd='/home/thsxw/cl131/formal_s20261007/cache_v2'
rows=L._ledger_rows(ld); wids=sorted(rows); print('n_windows', len(wids), 'n_actions', sum(int(rows[w]['n_actions']) for w in wids))
print('ledger row keys', sorted(rows[wids[0]].keys()))
ch, crows = CB.cache_index(cd)
for wid in wids[:1]+wids[1000:1001]:
    arr, side = L.load_shard(ld, rows[wid])
    print(wid, {k:(v.shape, str(v.dtype)) for k,v in arr.items()})
    print('side keys', sorted(side.keys()))
    k=arr['a_type']; print('a_type first 20', k[:20].tolist(), 'o', arr['o_slot'][:20].tolist(), 'i', arr['i_index'][:40].tolist())
    meta, npz = CB.load_window(cd, crows[wid])
    print('meta keys', sorted(meta.keys()))
    print('npz', {kk:(getattr(v,'shape',None), str(getattr(v,'dtype',''))) for kk,v in (npz.items() if hasattr(npz,'items') else [])})
    s0 = int(np.flatnonzero(k==0)[0]); m0=int(np.argmax(arr['probs'][s0])); t=arr['traj'][s0, m0]
    print('S0 top1 traj first/last', t[0].tolist(), t[29].tolist(), 'v0', meta.get('ego_speed_t0_mps'))
PYX
echo "== unitraj frame code"
grep -rln "center_gt_trajs" /home/thsxw/unitraj_formal/code 2>/dev/null | head -5
echo === end
