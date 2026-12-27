nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 diagnosis on 118, CPU only. Writes one program and temporary files below the task folder; nothing else.
set -u
H=/home/thsxw/cl1148_ctrain; T=$H/tmp_diag; mkdir -p "$H/diag" "$T"; export CL1148_SET=full_v1 TMPDIR=$T XDG_CACHE_HOME=$T XDG_CONFIG_HOME=$T MPLCONFIGDIR=$T TORCH_HOME=$T PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
test -e "$H/diag/diag_agents_01.py" && { echo "exists"; exit 1; }
cat > "$H/diag/diag_agents_01.py" <<'PYEOF'
"""CL1148 diagnosis, CPU, read-only on the stores: for the records of one root whose agent rows are not the same bits, what differs. Input features only: no error, no prediction, no table value."""
import sys
import numpy as np
sys.path.insert(0, '/home/thsxw/cl1148_ctrain/code')
import ctrain_lib as L, ego_arrays as E, dense_input as D
import utils_cython
from collections import Counter
root = sys.argv[1]; lists = E.member_lists([root])[0]; con = E.db(L.PACKS / f'{root}.sqlite'); n = bad = 0; kinds = Counter()
for sid, rec in E.scenes(root):
    c = rec['sdc_id']
    if c not in lists[root][sid]: continue
    n += 1; item = D.read_item(con, sid, c)
    if D.agents_equal(item, rec, c): continue
    bad += 1; a = rec['agent']; ids = a['id'].tolist(); k = [ids.index(i) for i in rec['ranks'][c][:32]]; length = a['length'][k].numpy(); valid = length > 0
    st = np.stack([a['position'][k, :21, 0].numpy(), a['position'][k, :21, 1].numpy(), length, a['width'][k].numpy(), a['heading'][k, :21].numpy(), a['velocity'][k, :21, 0].numpy(), a['velocity'][k, :21, 1].numpy()], -1).astype(np.float32)
    st[:, :, :2] = utils_cython.get_normalized(st[:, :, :2], item['normalizer'])
    rows, spans, _ = utils_cython.get_agents(st, valid, a['type'][k].numpy().astype(np.int32), False, D.args(L.HOME / 'tmp/model_log'))
    sp = [(int(x), int(y)) for x, y in spans]; got = [(s.start, s.stop) for s in item['polyline_spans'][:len(sp)]]; m = item['matrix'][:len(rows)]
    same_shape = got == sp and item['map_start_polyline_idx'] == len(k) and m.shape == rows.shape and m.dtype == rows.dtype
    print('BAD', bad, 'record', n, 'actors', len(k), 'polylines in pack', item['map_start_polyline_idx'], 'spans equal', got == sp, 'rows', len(rows), 'dtype', m.dtype, rows.dtype)
    if same_shape:
        diff = m.view(np.uint32) != rows.view(np.uint32); r, col = np.nonzero(diff); who = Counter(next(i for i, (x, y) in enumerate(sp) if x <= q < y) for q in r)
        fin = np.abs(m.astype(np.float64) - rows.astype(np.float64)); print('   cells', len(r), 'of', m.size, 'columns', dict(Counter(col.tolist())), 'actors (rank: cells)', dict(who), 'largest difference', float(np.nanmax(fin)), 'nan pack/store', int(np.isnan(m).sum()), int(np.isnan(rows).sum()))
        for q, w in list(zip(r, col))[:6]: print('   cell row', int(q), 'col', int(w), 'pack', repr(float(m[q, w])), 'store', repr(float(rows[q, w])), 'ulp', int(abs(int(m.view(np.int32)[q, w]) - int(rows.view(np.int32)[q, w]))))
        for i in who: t = np.flatnonzero(valid[i]); print('   actor', i, 'type', int(a['type'][k][i]), 'valid frames', len(t), 'gaps', int(len(t) and t[-1] - t[0] + 1 - len(t)), 'headings min max', float(st[i, t, 4].min()), float(st[i, t, 4].max()))
        kinds[tuple(sorted(set(col.tolist())))] += 1
print('ROOT', root, 'records', n, 'bad', bad, dict(kinds), flush=True)
PYEOF
date -Is; nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B "$H/diag/diag_agents_01.py" training-00008; echo "RC $? $(date -Is)"
