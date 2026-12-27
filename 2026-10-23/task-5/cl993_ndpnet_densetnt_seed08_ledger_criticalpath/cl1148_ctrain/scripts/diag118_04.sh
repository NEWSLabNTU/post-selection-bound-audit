nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 diagnosis on 118, CPU only. Writes one program and temporary files below the task folder; nothing else.
set -u
H=/home/thsxw/cl1148_ctrain; T=$H/tmp_diag; mkdir -p "$H/diag" "$T"; export CL1148_SET=full_v1 TMPDIR=$T XDG_CACHE_HOME=$T XDG_CONFIG_HOME=$T MPLCONFIGDIR=$T TORCH_HOME=$T PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
test -e "$H/diag/diag_829_04.py" && { echo "exists"; exit 1; }
cat > "$H/diag/diag_829_04.py" <<'PYEOF'
"""CL1148 diagnosis 04, CPU, read-only: training-00829, the one record whose agent rows differ although the validity agrees. Input features only."""
import sys
import numpy as np
sys.path[:0] = ['/home/thsxw/cl1148_ctrain/diag/code_05', '/home/thsxw/cl1148_ctrain/code']
import ctrain_lib as L, ego_arrays as E, dense_input as D
import utils_cython
from collections import Counter
r = 'training-00829'; lists, _ = E.member_lists([r]); con = E.db(L.PACKS / f'{r}.sqlite'); f = lambda v: ''.join('1' if x else '.' for x in v)
for sid, rec in E.scenes(r):
    c = rec['sdc_id']
    if c not in lists[r][sid]: continue
    it = D.read_item(con, sid, c)
    if D.agents_equal(it, rec, c): continue
    a = rec['agent']; ids = a['id'].tolist(); k = [ids.index(i) for i in rec['ranks'][c][:32]]; n = len(k); length = a['length'][k].numpy(); size = length > 0; mask = a['valid_mask'][k, :21].numpy()
    st = np.stack([a['position'][k, :21, 0].numpy(), a['position'][k, :21, 1].numpy(), length, a['width'][k].numpy(), a['heading'][k, :21].numpy(), a['velocity'][k, :21, 0].numpy(), a['velocity'][k, :21, 1].numpy()], -1).astype(np.float32); world = st[:, :, :2].copy()
    st[:, :, :2] = utils_cython.get_normalized(st[:, :, :2], it['normalizer']); rows, spans, _ = utils_cython.get_agents(st, size, a['type'][k].numpy().astype(np.int32), False, D.args(L.HOME / 'tmp/model_log'))
    m = it['matrix'][:len(rows)]; print('actors', n, 'polylines', it['map_start_polyline_idx'], 'shape', m.shape, rows.shape, 'spans', [(s.start, s.stop) for s in it['polyline_spans'][:n]] == [(int(x), int(y)) for x, y in spans], 'duplicate ids', len(ids) - len(set(ids)))
    d = m.view(np.uint32) != rows.view(np.uint32); q, col = np.nonzero(d); print('cells', len(q), 'columns', dict(Counter(col.tolist())), 'actors', dict(Counter((q // 20).tolist())), 'largest', float(np.abs(m.astype(float) - rows.astype(float)).max()))
    for x, y in list(zip(q, col))[:14]: print('  actor', int(x // 20), 'frame', int(x % 20), 'col', int(y), 'pack', repr(float(m[x, y])), 'store', repr(float(rows[x, y])))
    for i in sorted(set((q // 20).tolist())): print('  actor', i, 'id', rec['ranks'][c][i], 'type', int(a['type'][k[i]]), 'size', f(size[i]), 'mask', f(mask[i]), 'world', world[i, 20].tolist(), 'heading20', float(st[i, 20, 4]))
    print('  centre world', world[0, 20].tolist(), 'yaw', it['normalizer'].yaw)
PYEOF
date -Is; nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B "$H/diag/diag_829_04.py" ; echo "RC $? $(date -Is)"
