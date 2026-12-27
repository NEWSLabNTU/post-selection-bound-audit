nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118: the corrected check over all 100 roots without writing a product. CPU only. Writes below /home/thsxw/cl1148_ctrain/diag and tmp_diag. Deletes nothing.
set -u
H=/home/thsxw/cl1148_ctrain; T=$H/tmp_diag; C=$H/diag/code_05; D=$H/diag/dry_01; test -e "$D" && { echo "exists"; exit 1; }; mkdir -p "$C" "$T" "$D"; cat /proc/loadavg
export CL1148_SET=full_v1 TMPDIR=$T XDG_CACHE_HOME=$T XDG_CONFIG_HOME=$T MPLCONFIGDIR=$T TORCH_HOME=$T PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
test -e "$C/dense_input.py" || cat > "$C/dense_input.py" <<'PYEOF'
"""CL1148: a DenseTNT training-pack item in the form the formal ledgers feed, and the check that its agent part is the inference-mode one."""
import os, pickle, sys, zlib

import numpy as np

import ctrain_lib as L

sys.path[:0] = [str(L.DENSE / 'run03/densetnt/formal')]
from womd_dense import VectorNet, model_args          # noqa: E402  (puts the native folder on the path)
import utils                                           # noqa: E402
import utils_cython                                    # noqa: E402

_args = None


def args(output):
    """As n0_ledger_r4.py, class Dense: the training options with do_train off and do_eval on."""
    global _args
    if _args is None:
        os.makedirs(output, exist_ok=True); _args = model_args(output); _args.do_train = False; _args.do_eval = True
    return _args


def read_item(con, scene, center):
    row = con.execute('SELECT data FROM members WHERE scene=? AND center=?', (scene, int(center))).fetchone()
    if row is None:
        L.stop(8, 'a record is missing from the DenseTNT pack')
    return pickle.loads(zlib.decompress(row[0]))


def frame_validity(item, size, mask):
    """Validity of each actor's 21 history frames, or None when the pack contradicts the store. The store keeps valid_mask (frames t and t-1 both valid) and the sizes, no flag per frame.
    A size means a valid frame except in rare raw states that are invalid and still carry one; there the sizes contradict valid_mask. Only for such an actor the validity written in the
    pack's rows is taken, and it must give valid_mask in every frame and have no state without a size."""
    pairs = lambda v: v[:, 1:] & v[:, :-1]
    valid = size.copy(); odd = (pairs(size) != mask[:, 1:]).any(1)
    if odd.any():
        n = len(size); w = item['matrix'][:n * 20].reshape(n, 20, -1); pack = np.zeros_like(size)         # 20 rows per actor: state at t in columns 0-6, at t+1 in 20-26; 2 and 22 are the length
        pack[:, :20] |= w[:, :, 2] != 0; pack[:, 1:] |= w[:, :, 22] != 0
        if (pairs(pack)[odd] != mask[odd, 1:]).any() or (pack & ~size)[odd].any():
            return None
        valid[odd] = pack[odd]
    return valid


def agents_equal(item, record, center):
    """The agent rows of the pack against get_agents(...) run again in inference mode on the store's 21 history frames: same bits."""
    a = record['agent']; ids = a['id'].tolist(); k = [ids.index(i) for i in record['ranks'][center][:32]]
    length = a['length'][k].numpy()
    if item['map_start_polyline_idx'] != len(k) or len(item['matrix']) < 20 * len(k) or length.shape != (len(k), 21):
        return False
    valid = frame_validity(item, length > 0, a['valid_mask'][k, :21].numpy())
    if valid is None:
        return False
    states = np.stack([a['position'][k, :21, 0].numpy(), a['position'][k, :21, 1].numpy(), length, a['width'][k].numpy(), a['heading'][k, :21].numpy(),
                       a['velocity'][k, :21, 0].numpy(), a['velocity'][k, :21, 1].numpy()], -1).astype(np.float32)
    states[:, :, :2] = utils_cython.get_normalized(states[:, :, :2], item['normalizer'])
    rows, spans, _ = utils_cython.get_agents(states, valid, a['type'][k].numpy().astype(np.int32), False, args(L.HOME / 'tmp/model_log'))
    n = len(rows); got = [(s.start, s.stop) for s in item['polyline_spans'][:len(spans)]]
    return bool(item['map_start_polyline_idx'] == len(k) and got == [(int(x), int(y)) for x, y in spans] and item['matrix'][:n].dtype == rows.dtype and item['matrix'][:n].tobytes() == rows.tobytes())


def inference_item(item, goals):
    """Labels zeroed and the two training-only fields dropped, as vector_input(..., with_train_labels=False) returns it."""
    out = {k: item[k] for k in ('matrix', 'polyline_spans', 'map_start_polyline_idx', 'normalizer', 'speed')}
    out.update(goals_2D=goals, labels=np.zeros((60, 2), np.float32), labels_is_valid=np.zeros(60, bool))
    return out


def assert_no_future(item):
    if set(item) != {'matrix', 'polyline_spans', 'map_start_polyline_idx', 'normalizer', 'speed', 'goals_2D', 'labels', 'labels_is_valid'} or item['labels'].any() or item['labels_is_valid'].any():
        L.stop(8, 'a training label is still in the model input')
    return item
PYEOF
echo "132a1bdcc6d7a6bcf87b3718519d4caa05c72fda6bd664490a0f17c2ea360928  $C/dense_input.py" | sha256sum -c || exit 1
cat > "$D/dry.py" <<'PYEOF'
"""CL1148: ego_arrays.arrays(...) as the full run calls it, for the roots i mod n, with the writers replaced by counters. Prints counts and PASS/FAIL only. Part 0 also runs the cases in which the check must fail."""
import contextlib, io, os, sys
from collections import Counter
import numpy as np
sys.path[:0] = ['/home/thsxw/cl1148_ctrain/diag/code_05', '/home/thsxw/cl1148_ctrain/code']
import ctrain_lib as L, dense_input as D, ego_arrays as E
assert D.__file__.startswith('/home/thsxw/cl1148_ctrain/diag/code_05'), D.__file__
i, n = int(sys.argv[1]), int(sys.argv[2]); roots = E.all_roots(); lists, _ = E.member_lists(roots); tot = Counter(); saved = []
L.save_npz = lambda p, **a: (saved.append((str(p), {k: v.shape for k, v in a.items()})), 'DRY')[1]; L.save_json = lambda p, d: saved.append((str(p), d)); L.finished = lambda p: False
keep = D.frame_validity
def counted(item, size, mask):
    v = keep(item, size, mask); tot['actors'] += len(size); tot['records'] += 1
    if v is None: tot['refused'] += 1; return v
    o = (v != size).any(1); tot['actors_with_sized_invalid_frames'] += int(o.sum()); tot['frames'] += int((v != size).sum()); tot['records_touched'] += bool(o.any()); tot['centre_touched'] += bool(o[0])
    p = v[:, 1:] & v[:, :-1]; assert (p == mask[:, 1:]).all(); alone = v.copy(); alone[:, 1:] &= ~v[:, :-1]; alone[:, :-1] &= ~v[:, 1:]; tot['single_frames_not_covered_by_mask'] += int(alone[o].sum())
    return v
D.frame_validity = counted
for r in roots[i::n]:
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): E.arrays(r, lists=lists, out=L.HOME / 'tmp_diag/dry_out')
        print('ROOT_OK', r, flush=True)
    except SystemExit as e:
        print('BAD', r, 'exit', e.code, [x for x in b.getvalue().splitlines() if 'FAIL' in x or 'STOP' in x], flush=True)
print('PART', i, 'roots', len(roots[i::n]), ' '.join(f'{k} {v}' for k, v in sorted(tot.items())), 'selected', sum(d['selected'] for _, d in saved if 'selected' in d and 'root' in d), flush=True)
if i == 0:
    D.frame_validity = keep; r = 'training-00008'; con = E.db(L.PACKS / f'{r}.sqlite'); odd = plain = None
    for sid, rec in E.scenes(r):
        c = rec['sdc_id']
        if c not in lists[r][sid]: continue
        a = rec['agent']; ids = a['id'].tolist(); k = [ids.index(q) for q in rec['ranks'][c][:32]]; size = a['length'][k].numpy() > 0; it = D.read_item(con, sid, c); v = keep(it, size, a['valid_mask'][k, :21].numpy()); t = (v != size).any(1)
        if t.any() and odd is None: odd = (it, rec, c, int(np.flatnonzero(t)[0]), v)
        if not t.any() and plain is None and v.all(1).any() and len(k) > 3: plain = (it, rec, c, int(np.flatnonzero(v.all(1))[-1]), v)
        if odd and plain: break
    def case(name, want, pick, change):
        it, rec, c, actor, v = pick; it = dict(it); it['matrix'] = it['matrix'].copy(); change(it['matrix'], actor, v); got = D.agents_equal(it, rec, c); print('CASE', name, 'PASS' if got == want else 'WRONG', 'returned', got, flush=True)
    def drop(m, actor, v, t):                                  # frame t of this actor written as invalid in every row that holds it
        if t < 20: m[actor * 20 + t, :7] = 0
        if t > 0: m[actor * 20 + t - 1, 20:27] = 0
    last = lambda v, q: int(np.flatnonzero(v[q])[-1])
    case('odd_record_unchanged', True, odd, lambda m, q, v: None); case('plain_record_unchanged', True, plain, lambda m, q, v: None)
    case('odd_actor_valid_frame_dropped', False, odd, lambda m, q, v: drop(m, q, v, last(v, q))); case('plain_actor_valid_frame_dropped', False, plain, lambda m, q, v: drop(m, q, v, 10))
    def bit(m, q, v): t = last(v, q) - 1; m[q * 20 + t, 1] = np.nextafter(m[q * 20 + t, 1], np.float32(99))
    case('odd_actor_one_bit', False, odd, bit); case('plain_actor_one_bit', False, plain, bit)
    def fill(m, q, v): t = int(np.flatnonzero(~v[q])[0]); s = m[q * 20 + last(v, q) - 1, :7].copy(); m[q * 20 + t, :7] = s
    case('odd_actor_invalid_frame_written_as_valid', False, odd, fill)
PYEOF
date -Is; PY=/home/thsxw/cl820/cl823/venv/bin/python
for i in 0 1 2 3 4 5 6 7 8 9 10 11; do nice -n 19 "$PY" -B "$D/dry.py" $i 12 > "$D/part_$i.log" 2>&1 & done; wait
date -Is; grep -h "^CASE" "$D"/part_0.log; grep -h "^BAD\|^STOP\|Error" "$D"/*.log | head -20; grep -h "^PART" "$D"/*.log; echo "ROOTS_OK $(grep -h '^ROOT_OK' "$D"/*.log | wc -l)"
