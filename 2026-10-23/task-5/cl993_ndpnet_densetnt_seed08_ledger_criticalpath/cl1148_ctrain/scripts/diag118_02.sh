nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 diagnosis on 118, CPU only. Writes one program and temporary files below the task folder; nothing else.
set -u
H=/home/thsxw/cl1148_ctrain; T=$H/tmp_diag; mkdir -p "$H/diag" "$T"; export CL1148_SET=full_v1 TMPDIR=$T XDG_CACHE_HOME=$T XDG_CONFIG_HOME=$T MPLCONFIGDIR=$T TORCH_HOME=$T PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
test -e "$H/diag/diag_agents_02.py" && { echo "exists"; exit 1; }
cat > "$H/diag/diag_agents_02.py" <<'PYEOF'
"""CL1148 diagnosis 02, CPU, read-only on the stores. For every record of the given roots: validity of each actor and history frame three ways
  size  length > 0 in the NDPNet store (what agents_equal uses now)
  mask  valid_mask in the same store: frames t and t-1 both valid (t = 1..20)
  pack  the state written in the DenseTNT pack's agent rows is not all zero
and whether the rows are the same bits once the pack's own validity is used. Counts and frame patterns of input features only."""
import sys
import numpy as np
sys.path.insert(0, '/home/thsxw/cl1148_ctrain/code')
import ctrain_lib as L, ego_arrays as E, dense_input as D
import utils_cython
from collections import Counter
roots = E.all_roots() if sys.argv[1] == 'all' else sys.argv[1:]; lists = E.member_lists(roots)[0]; tot = Counter(); shown = 0
for root in roots:
    con = E.db(L.PACKS / f'{root}.sqlite'); c0 = Counter()
    for sid, rec in E.scenes(root):
        c = rec['sdc_id']
        if c not in lists[root][sid]: continue
        c0['records'] += 1; item = D.read_item(con, sid, c); a = rec['agent']; ids = a['id'].tolist(); k = [ids.index(i) for i in rec['ranks'][c][:32]]
        length = a['length'][k].numpy(); size = length > 0; mask = a['valid_mask'][k, :21].numpy(); types = a['type'][k].numpy().astype(np.int32)
        st = np.stack([a['position'][k, :21, 0].numpy(), a['position'][k, :21, 1].numpy(), length, a['width'][k].numpy(), a['heading'][k, :21].numpy(), a['velocity'][k, :21, 0].numpy(), a['velocity'][k, :21, 1].numpy()], -1).astype(np.float32)
        st[:, :, :2] = utils_cython.get_normalized(st[:, :, :2], item['normalizer'])
        def rows_of(valid): return utils_cython.get_agents(st, valid, types, False, D.args(L.HOME / 'tmp/model_log'))[0]
        ref = rows_of(size); m = item['matrix'][:len(ref)]
        if m.tobytes() == ref.tobytes(): c0['same_with_size'] += 1
        # frame validity written in the pack: cells 0..6 of a row are the state at its start frame, 20..26 at its end frame
        n = len(k); w = m.reshape(n, -1, m.shape[1]); steps = w.shape[1]; pack = np.zeros((n, 21), bool); pack[:, :steps] |= (w[:, :, 2] != 0); pack[:, 1:steps + 1] |= (w[:, :, 22] != 0)
        implied = np.zeros_like(mask); implied[:, 1:] = pack[:, 1:] & pack[:, :-1]
        bysize = np.zeros_like(mask); bysize[:, 1:] = size[:, 1:] & size[:, :-1]
        c0['actor_frames'] += n * 21; c0['size_not_pack'] += int((size & ~pack).sum()); c0['pack_not_size'] += int((pack & ~size).sum())
        c0['mask_vs_pack_frames'] += int((implied[:, 1:] != mask[:, 1:]).sum()); c0['mask_vs_size_frames'] += int((bysize[:, 1:] != mask[:, 1:]).sum())
        if rows_of(pack).tobytes() == m.tobytes(): c0['same_with_pack_validity'] += 1
        d = size & ~pack
        for i in np.flatnonzero(d.any(1)):
            c0[f'actors_type_{types[i]}'] += 1; c0['ego_affected'] += ids[k[i]] == c
            if shown < 6:
                shown += 1; f = lambda v: ''.join('1' if x else '.' for x in v); print('CASE', root, 'rank', int(i), 'type', int(types[i])); print('   size', f(size[i])); print('   mask', f(mask[i])); print('   pack', f(pack[i])); print('   frames where they differ: length', np.unique(length[i][d[i]])[:4], 'position zero', int((a['position'][k[i], :21, :2].numpy()[d[i]] == 0).all(1).sum()), 'of', int(d[i].sum()))
    con.close(); tot.update(c0)
    if len(roots) > 1: print('ROOT', root, dict(c0), flush=True)
print('TOTAL roots', len(roots), ' '.join(f'{a} {b}' for a, b in sorted(tot.items())), flush=True)
PYEOF
date -Is; nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B "$H/diag/diag_agents_02.py" training-00008; echo "RC $? $(date -Is)"
