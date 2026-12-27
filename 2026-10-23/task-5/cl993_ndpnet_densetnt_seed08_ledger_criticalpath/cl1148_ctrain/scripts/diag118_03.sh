nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 diagnosis on 118, CPU only. Writes one program and temporary files below the task folder; nothing else.
set -u
H=/home/thsxw/cl1148_ctrain; T=$H/tmp_diag; mkdir -p "$H/diag" "$T"; export CL1148_SET=full_v1 TMPDIR=$T XDG_CACHE_HOME=$T XDG_CONFIG_HOME=$T MPLCONFIGDIR=$T TORCH_HOME=$T PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
test -e "$H/diag/diag_rest_03.py" && { echo "exists"; exit 1; }
cat > "$H/diag/diag_rest_03.py" <<'PYEOF'
"""CL1148 diagnosis 03, CPU, read-only: the records of the 14 roots that the corrected check still refuses. Input features and the difference between two stored copies of the same training points; no prediction, no error, no table value."""
import sys
import numpy as np
sys.path[:0] = ['/home/thsxw/cl1148_ctrain/diag/code_05', '/home/thsxw/cl1148_ctrain/code']
import ctrain_lib as L, ego_arrays as E, dense_input as D
A = ['training-' + x for x in '00558 00239 00789 00900 00904 00168 00829 00300 00849 00604 00219'.split()]; F = ['training-' + x for x in '00885 00348 00351'.split()]
lists, _ = E.member_lists(A + F); f = lambda v: ''.join('1' if x else '.' for x in v)
for r in A + F:
    con = E.db(L.PACKS / f'{r}.sqlite')
    for sid, rec in E.scenes(r):
        c = rec['sdc_id']
        if c not in lists[r][sid]: continue
        it = D.read_item(con, sid, c); a = rec['agent']
        if r in A:
            if D.agents_equal(it, rec, c): continue
            ids = a['id'].tolist(); k = [ids.index(i) for i in rec['ranks'][c][:32]]; n = len(k); size = a['length'][k].numpy() > 0; mask = a['valid_mask'][k, :21].numpy(); w = it['matrix'][:n * 20].reshape(n, 20, -1); pack = np.zeros_like(size)
            pack[:, :20] |= w[:, :, 2] != 0; pack[:, 1:] |= w[:, :, 22] != 0; odd = np.flatnonzero((pack != size).any(1)); pairs = lambda v: v[:, 1:] & v[:, :-1]
            for q in odd: print('AGENT', r, 'rank', int(q), 'type', int(a['type'][k[q]]), 'size', f(size[q]), 'mask', f(mask[q]), 'pack', f(pack[q]), 'mask agrees with pack', bool((pairs(pack)[q] == mask[q, 1:]).all()), 'with size', bool((pairs(size)[q] == mask[q, 1:]).all()), 'pack frame without size', bool((pack & ~size)[q].any()), flush=True)
            keep = D.frame_validity; D.frame_validity = lambda i, s, m: pack; print('      rows equal with the pack validity:', D.agents_equal(it, rec, c)); D.frame_validity = keep
        else:
            e = E.ego(rec); n = it['normalizer']; pose = (float(n.x), float(n.y), float(e['head'][20])); y = L.to_heading(e['pos'][21:51], pose); lab = np.asarray(it['labels'][:30], np.float64); o = np.stack([lab[:, 1], -lab[:, 0]], -1); ok = e['future'][:30]; d = np.abs(y - o)[ok]
            if (d < 2e-3).all(): continue
            t = int(np.argmax(np.where(ok[:, None], np.abs(y - o), 0).max(1))); far = np.abs(e['pos'][20:51]).max(0)
            print('FUTURE', r, 'largest difference', float(d.max()), 'over 2e-3', int((d >= 2e-3).sum()), 'of', d.size, 'frame', t, 'largest world coordinate', far.tolist(), 'spacing of float32 there', [float(np.spacing(np.float32(v))) for v in far], 'labels dtype', np.asarray(it['labels']).dtype, 'selected', E.selected(e), 'v0 over 0.5', e['v0'] >= 0.5, flush=True)
    con.close()
PYEOF
date -Is; nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B "$H/diag/diag_rest_03.py" ; echo "RC $? $(date -Is)"
