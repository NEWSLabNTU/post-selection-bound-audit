nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118: the corrected check over all 100 roots without writing a product. CPU only. Writes below /home/thsxw/cl1148_ctrain/diag and tmp_diag. Deletes nothing.
set -u
H=/home/thsxw/cl1148_ctrain; T=$H/tmp_diag; C=$H/diag/code_06; D=$H/diag/dry_02; test -e "$D" && { echo "exists"; exit 1; }; mkdir -p "$C" "$T" "$D"; cat /proc/loadavg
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


def pack_states(item, n):
    """What the pack's agent rows say about each actor's 21 frames: valid or not, and the signs of length and width. 20 rows per actor: the state at t in columns 0-6, at t+1 in 20-26, all zero when invalid."""
    w = item['matrix'][:n * 20].reshape(n, 20, -1); valid = np.zeros((n, 21), bool); sign = np.ones((n, 21, 2), np.float32)
    valid[:, :20] |= w[:, :, 2] != 0; valid[:, 1:] |= w[:, :, 22] != 0
    sign[:, :20][w[:, :, 2:4] < 0] = -1; sign[:, 1:][w[:, :, 22:24] < 0] = -1
    return valid, sign


def agents_equal(item, record, center):
    """The agent rows of the pack against get_agents(...) run again in inference mode on the store's 21 history frames: same bits."""
    a = record['agent']; ids = a['id'].tolist(); k = [ids.index(i) for i in record['ranks'][center][:32]]
    # The store has no validity per frame: it has valid_mask (frames t and t-1 both valid) and sizes, and an invalid raw state can carry a size. It also keeps the magnitude of a
    # size where the raw one is negative. So validity and the size's sign are read from the pack; the validity must give valid_mask in every frame and have no state without a size.
    length, n = a['length'][k].numpy(), len(k)
    if item['map_start_polyline_idx'] != n or len(item['matrix']) < 20 * n or length.shape != (n, 21):
        return False
    valid, sign = pack_states(item, n); pairs = valid[:, 1:] & valid[:, :-1]
    if (pairs != a['valid_mask'][k, 1:21].numpy()).any() or (valid & ~(length > 0)).any():
        return False
    states = np.stack([a['position'][k, :21, 0].numpy(), a['position'][k, :21, 1].numpy(), length * sign[:, :, 0], a['width'][k].numpy() * sign[:, :, 1], a['heading'][k, :21].numpy(),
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
echo "96b3cd0c250e474e04c26c405763ebdd333c1f0a6a3f02bf809913df484deb11  $C/dense_input.py" | sha256sum -c || exit 1
test -e "$C/ego_arrays.py" || cat > "$C/ego_arrays.py" <<'PYEOF'
"""CL1148: who is in the table, and the arrays that do not depend on a model.
Usage: python -B ego_arrays.py count  <out.json> [root ...]          counts and v0 distribution only, all 100 roots by default; no arrays, no forwards
       python -B ego_arrays.py arrays <root> [limit]                 <OUT>/common/<root>.npz (read-only) and its receipt
       python -B ego_arrays.py arrays-all                            the same for all 100 roots, finished ones skipped
A record is an ego record when its center_objects_id is the scene's sdc_id. It enters the table when raw frames 19 and 20 and the first 30 future frames are valid and v0 >= 0.5 m/s.
The future frames read here are training data. Prints counts, v0 counts per 1 m/s, PASS/FAIL and digests."""
import io, json, math, sqlite3, sys, time, zlib
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import torch

import ctrain_lib as L


def member_lists(roots, name='membership.jsonl'):
    """{root: {scene: set of centers}} from one cohort file whose digest is the registered one; also its row count."""
    p = L.data_path(L.COHORT / name)
    if L.sha(p) != L.COHORT_SHA[name]:
        L.stop(6, f'{name} digest differs')
    out, n, wanted = {r: defaultdict(list) for r in roots}, 0, set(roots)
    with p.open(encoding='utf-8') as f:
        for line in f:
            r = json.loads(line); n += 1
            if r['root_id'] in wanted:
                out[r['root_id']][r['scenario_id']].append(int(r['center_objects_id']))
    return out, n


def db(path):
    return sqlite3.connect(L.data_path(path).as_uri() + '?mode=ro&immutable=1', uri=True)


def scenes(root):
    """(scene id, record) of one root, in id order."""
    con = db(L.STORE / f'{root}.sqlite')
    for sid, payload in con.execute('SELECT id, payload FROM scenes ORDER BY id'):
        yield sid, torch.load(io.BytesIO(zlib.decompress(payload)), weights_only=True, map_location='cpu')
    con.close()


def check_population(pairs, sdc_of):
    """The list in hand must be the ego list: every center is its scene's SDC, at most one per scene, and no SDC that is a member is missing."""
    per_scene = Counter(s for s, _ in pairs)
    return dict(not_sdc=sum(c != sdc_of[s] for s, c in pairs), repeated_scenes=sum(v > 1 for v in per_scene.values()), records=len(pairs))


def ego(record):
    """Model-independent quantities of the SDC row, from the NDPNet store (float32 copies of the Scenario fields)."""
    a = record['agent']; k = a['id'].tolist().index(record['sdc_id'])
    pos, vel, head = a['position'][k, :, :2].numpy(), a['velocity'][k, :, :2].numpy(), a['heading'][k].numpy()
    raw = a['length'][k].numpy() > 0                                            # history validity: an invalid state carries no size
    both = a['valid_mask'][k, :21].numpy()                                      # t and t-1 valid
    if not np.array_equal(both[1:], raw[1:] & raw[:-1]):
        L.stop(8, 'history validity does not agree with the stored mask')
    return dict(pos=pos, vel=vel[:21], head=head[:21], raw=raw, future=a['predict_mask'][k, 21:81].numpy(), v0=math.hypot(float(vel[20, 0]), float(vel[20, 1])))


def selected(e):
    return bool(e['raw'][19] and e['raw'][20] and e['future'][:30].all())


def point_limit(e):
    """Largest difference the two copies of a future point may have: 2 mm, or the rounding of the store's float32 world coordinates where that is larger (half a spacing of x plus half a spacing of y, after a rotation)."""
    s = np.spacing(np.abs(e['pos'][20:51]).max(0).astype(np.float32)); return max(2e-3, 0.5 * float(s[0] + s[1]) + 1e-5)


def count(out, roots):
    t0 = time.time(); lists, rows = member_lists(roots); orders = {s: member_lists(roots, f'order_{s}.jsonl') for s in L.SEEDS}
    doc = dict(member_rows=rows, roots={}, v0_all=np.zeros(31, int), v0_used=np.zeros(31, int), v0_edge=0, v0_max=0.0, coord_max=0.0, coord_log2=[0] * 20)
    if rows != L.MEMBERS or any(n != rows for _, n in orders.values()):
        L.stop(6, 'row count of the cohort files differs')
    for root in roots:
        e_list, n_scene, sel, used, v_all, v_used = [], 0, 0, 0, [], []; sdc_of = {}
        for sid, rec in scenes(root):
            n_scene += 1; sdc_of[sid] = rec['sdc_id']
            if rec['sdc_id'] not in lists[root][sid]:
                continue
            e = ego(rec); e_list.append((sid, rec['sdc_id'])); v_all.append(e['v0']); doc['coord_max'] = max(doc['coord_max'], float(np.abs(e['pos'][20]).max()))
            if selected(e):
                sel += 1
                if e['v0'] >= 0.5:
                    used += 1; v_used.append(e['v0']); doc['coord_log2'][max(0, int(math.floor(math.log2(max(1.0, float(np.abs(e['pos'][20:51]).max()))))))] += 1; doc['v0_edge'] += e['v0'] == 0.5
        p = check_population(e_list, sdc_of)
        same = [sum(sdc_of[s] in c for s, c in o[0][root].items()) for o in orders.values()]
        con = db(L.PACKS / f'{root}.sqlite'); keys = Counter(con.execute('SELECT scene, center FROM members').fetchall()); con.close()
        packs = sum(sdc_of.get(s) == c for s, c in keys)
        centers = sum(map(len, lists[root].values()))
        if p['not_sdc'] or p['repeated_scenes'] or set(same) != {p['records']} or packs != p['records'] or sum(keys.values()) != centers or set(sdc_of) != set(lists[root]):
            L.stop(8, f'{root}: the ego record lists disagree')
        doc['roots'][root] = dict(scenes=n_scene, centers=centers, ego=p['records'], selected=sel, used=used)
        doc['v0_all'] += L.histogram(v_all) if v_all else 0; doc['v0_used'] += L.histogram(v_used) if v_used else 0; doc['v0_max'] = max([doc['v0_max'], *v_all])
    tot = {k: sum(r[k] for r in doc['roots'].values()) for k in ('scenes', 'centers', 'ego', 'selected', 'used')}
    doc.update(total=tot, v0_all=doc['v0_all'].tolist(), v0_used=doc['v0_used'].tolist(), seconds=time.time() - t0)
    L.save_json(out, doc)
    print('COUNT roots', len(roots), ' '.join(f'{k} {v}' for k, v in tot.items())); print('COUNT_LISTS_AGREE membership, three orders, pack keys PASS')
    print('V0_ALL', *doc['v0_all']); print('V0_USED', *doc['v0_used']); print('V0_EQUAL_TO_EDGE', doc['v0_edge']); print('V0_MAX_FLOOR', int(doc['v0_max'])); print('COORD_MAX_FLOOR', int(doc['coord_max'])); print('COORD_LOG2_USED', *doc['coord_log2'])
    print('SECONDS', round(doc['seconds']), flush=True)


def all_roots():
    r = sorted(p.stem for p in L.STORE.glob('training-*.sqlite'))
    if len(r) != 100:
        L.stop(8, f'{len(r)} roots instead of 100')
    return r


def arrays(root, limit=None, out=None, shift=0, swap=False, lists=None):
    """limit: first records only (trial). shift and swap break the truth on purpose, for the failure cases."""
    import dense_input as D
    out = Path(out or L.OUT / 'common'); out.mkdir(parents=True, exist_ok=True); dest = out / f'{root}.npz'
    if L.finished(dest):
        print('ALREADY', root); return dest
    L.free_gate(L.ROOT_FREE)
    lists = lists or member_lists([root])[0]; rows, bad = [], Counter(); sdc_of = {}
    con = db(L.PACKS / f'{root}.sqlite')
    for sid, rec in scenes(root):
        sdc = sdc_of[sid] = rec['sdc_id']
        if sdc not in lists[root][sid] or (limit and len(rows) >= limit):
            continue
        e = ego(rec); item = D.read_item(con, sid, sdc); n = item['normalizer']
        pose = (float(n.x), float(n.y), float(e['head'][20]))
        y = L.to_heading(e['pos'][21 + shift:51 + shift], pose); y = y[:, ::-1] if swap else y
        # the same future points from the DenseTNT pack: normalized frame, forward = +y there, so (forward, left) = (y, -x)
        label = np.asarray(item['labels'][:30], np.float64); other = np.stack([label[:, 1], -label[:, 0]], -1); ok = e['future'][:30]
        bad['pose'] += not (n.yaw == math.pi / 2 - pose[2] and np.array_equal(np.asarray(pose[:2], np.float32), e['pos'][20]))
        bad['speed'] += abs(item['speed'] - e['v0']) > 1e-9
        bad['future_validity'] += not np.array_equal(np.asarray(item['labels_is_valid'], bool), e['future'])
        bad['future_points'] += not (np.abs(y - other)[ok] < point_limit(e)).all()
        bad['actors'] += list(item['actor_ids']) != list(rec['ranks'][sdc][:32])
        bad['agent_input'] += not D.agents_equal(item, rec, sdc)
        rows.append(dict(scene=sid, sdc=sdc, pose=pose, v0=e['v0'], y=np.where(ok[:, None], y, np.nan), future_valid=e['future'], selected=selected(e),
                         hist_xy=e['pos'][:21], hist_velocity=e['vel'], hist_heading=e['head'], hist_valid=e['raw']))
    con.close(); p = check_population([(r['scene'], r['sdc']) for r in rows], sdc_of); expected = sum(sdc_of[s] in c for s, c in lists[root].items())
    bad['population'] += bool(p['not_sdc'] or p['repeated_scenes'] or (limit is None and p['records'] != expected))
    for k in ('population', 'pose', 'speed', 'future_validity', 'future_points', 'actors', 'agent_input'):
        print('CHECK', k, 'PASS' if not bad[k] else f'FAIL {bad[k]}')
    if any(bad.values()):
        L.stop(8, f'{root}: checks failed, nothing written')
    types = dict(scene=None, sdc=np.int64, pose=np.float64, v0=np.float64, y=np.float64, future_valid=bool, selected=bool, hist_xy=np.float32, hist_velocity=np.float32, hist_heading=np.float32, hist_valid=bool)
    d = L.save_npz(dest, **{k: np.asarray([r[k] for r in rows], t) for k, t in types.items()}); L.save_json(L.receipt(dest), dict(root=root, records=len(rows), selected=sum(r['selected'] for r in rows), limit=limit, sha256=d))
    print('COMMON', root, 'records', len(rows), 'selected', sum(r['selected'] for r in rows), 'sha256', d, flush=True)
    return dest


if __name__ == '__main__':
    if sys.argv[1] == 'count':
        count(Path(sys.argv[2]), sys.argv[3:] or all_roots())
    elif sys.argv[1] == 'arrays-all':
        roots = all_roots(); every, _ = member_lists(roots)
        for r in roots:
            L.yield_point(); arrays(r, lists=every)
        print('FORWARD_READY roots', len(roots), flush=True)
    else:
        arrays(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else None)
PYEOF
echo "dc67be365ec27457c6ba0090ad713c76b32c71ee79bb56a4a8a257091ac99b4a  $C/ego_arrays.py" | sha256sum -c || exit 1
cat > "$D/dry.py" <<'PYEOF'
"""CL1148: ego_arrays.arrays(...) as the full run calls it, for the roots i mod n, with the writers replaced by counters. Counts, PASS/FAIL and, for the first root, the digest of the arrays. Part 0 also runs the cases in which the check must fail."""
import contextlib, hashlib, io, os, sys
from collections import Counter
import numpy as np
C = '/home/thsxw/cl1148_ctrain/diag/code_06'; sys.path[:0] = [C, '/home/thsxw/cl1148_ctrain/code']
import ctrain_lib as L, dense_input as D, ego_arrays as E
assert D.__file__.startswith(C) and E.__file__.startswith(C)
i, n = int(sys.argv[1]), int(sys.argv[2]); roots = E.all_roots(); lists, _ = E.member_lists(roots); tot = Counter(); saved = []
digest = lambda a: hashlib.sha256(b''.join(k.encode() + np.ascontiguousarray(a[k]).tobytes() for k in sorted(a))).hexdigest()
L.save_npz = lambda p, **a: (saved.append(len(a['sdc'])), digest(a))[1]; L.save_json = lambda p, d: saved.append(d); L.finished = lambda p: False
keep, lim = D.agents_equal, E.point_limit
def counted(item, rec, c):
    a = rec['agent']; ids = a['id'].tolist(); k = [ids.index(q) for q in rec['ranks'][c][:32]]; size = a['length'][k].numpy() > 0; v, s = D.pack_states(item, len(k)); d = size & ~v; p = size[:, 1:] & size[:, :-1]; seen = (p != a['valid_mask'][k, 1:21].numpy()).any(1)
    tot['records'] += 1; tot['actors'] += len(k); tot['actors_invalid_with_size'] += int(d.any(1).sum()); tot['frames_invalid_with_size'] += int(d.sum()); tot['records_invalid_with_size'] += bool(d.any()); tot['centre_invalid_with_size'] += bool(d[0].any()); tot['records_only_the_pack_shows_it'] += bool((d.any(1) & ~seen).any()); tot['actors_negative_size'] += int((s < 0).any((1, 2)).sum())
    return keep(item, rec, c)
def limit(e): x = lim(e); tot['records_limit_over_2mm'] += x > 2e-3; tot['largest_limit_um'] = max(tot['largest_limit_um'], int(x * 1e6) + 1); return x
D.agents_equal, E.point_limit = counted, limit
for r in roots[i::n]:
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): E.arrays(r, lists=lists, out=L.HOME / 'tmp_diag/dry_out')
        print('ROOT_OK', r, flush=True)
    except SystemExit as e:
        print('BAD', r, 'exit', e.code, [x for x in b.getvalue().splitlines() if 'FAIL' in x or 'STOP' in x], flush=True)
print('PART', i, 'roots', len(roots[i::n]), ' '.join(f'{k} {v}' for k, v in sorted(tot.items())), 'selected', sum(d['selected'] for d in saved if isinstance(d, dict)), flush=True)
if i == 0:
    D.agents_equal = keep; r = 'training-00008'; con = E.db(L.PACKS / f'{r}.sqlite'); odd = plain = None
    old = dict(np.load('/mnt/renegade/thsxw/cl1148_ctrain/trial_03/common/training-00008.npz')); got = []
    L.save_npz = lambda p, **a: (got.append(digest(a)), 'DRY')[1]
    with contextlib.redirect_stdout(io.StringIO()): E.arrays(r, 66, lists=lists, out=L.HOME / 'tmp_diag/dry_out')
    print('CASE trial_arrays_same_bits', 'PASS' if got == [digest(old)] else 'WRONG', flush=True)
    for sid, rec in E.scenes(r):
        c = rec['sdc_id']
        if c not in lists[r][sid]: continue
        a = rec['agent']; ids = a['id'].tolist(); k = [ids.index(q) for q in rec['ranks'][c][:32]]; size = a['length'][k].numpy() > 0; it = D.read_item(con, sid, c); v, _ = D.pack_states(it, len(k)); t = (v != size).any(1)
        if t.any() and odd is None: odd = (it, rec, c, int(np.flatnonzero(t)[0]), v)
        if not t.any() and plain is None and v.all(1).any() and len(k) > 3: plain = (it, rec, c, int(np.flatnonzero(v.all(1))[-1]), v)
        if odd and plain: break
    def case(name, want, pick, change):
        it, rec, c, actor, v = pick; it = dict(it); it['matrix'] = it['matrix'].copy(); change(it['matrix'], actor, v); g = D.agents_equal(it, rec, c); print('CASE', name, 'PASS' if g == want else 'WRONG', 'returned', g, flush=True)
    def drop(m, q, t):                                          # frame t of this actor written as invalid in every row that holds it
        if t < 20: m[q * 20 + t, :7] = 0
        if t > 0: m[q * 20 + t - 1, 20:27] = 0
    last = lambda v, q: int(np.flatnonzero(v[q])[-1])
    def bit(col):
        def f(m, q, v): t = last(v, q) - 1; m[q * 20 + t, col] = np.nextafter(m[q * 20 + t, col], np.float32(99))
        return f
    def fill(m, q, v): t = int(np.flatnonzero(~v[q])[0]); m[q * 20 + t, :7] = m[q * 20 + last(v, q) - 1, :7]
    for name, pick in (('odd_record', odd), ('plain_record', plain)):
        case(name + '_unchanged', True, pick, lambda m, q, v: None); case(name + '_one_bit_position', False, pick, bit(1)); case(name + '_one_bit_length', False, pick, bit(2)); case(name + '_one_bit_heading', False, pick, bit(4))
        case(name + '_valid_frame_dropped', False, pick, lambda m, q, v: drop(m, q, last(v, q)))
    case('odd_record_invalid_frame_written_as_valid', False, odd, fill)
    e = dict(pos=np.zeros((81, 2), np.float32)); near = lim(e); e['pos'][30] = (5724.7, 236523.0); far = lim(e); print('CASE limit_near_and_far', 'PASS' if near == 2e-3 and 0.0078 < far < 0.0082 else 'WRONG', near, round(far, 6))
    D.agents_equal = keep; L.save_npz = lambda p, **a: 'DRY'
    for name, kw in (('future_one_frame_late', dict(shift=1)), ('axes_exchanged', dict(swap=True))):
        try:
            with contextlib.redirect_stdout(io.StringIO()): E.arrays('training-00885', lists=lists, out=L.HOME / 'tmp_diag/dry_out', **kw)
            print('CASE', name, 'WRONG', flush=True)
        except SystemExit as e: print('CASE', name, 'PASS' if e.code == 8 else 'WRONG', 'exit', e.code, flush=True)
PYEOF
date -Is; PY=/home/thsxw/cl820/cl823/venv/bin/python
for i in 0 1 2 3 4 5 6 7 8 9 10 11; do nice -n 19 "$PY" -B "$D/dry.py" $i 12 > "$D/part_$i.log" 2>&1 & done; wait
date -Is; grep -h "^CASE" "$D"/part_0.log; grep -h "^BAD\|^STOP\|Error" "$D"/*.log | head -20; grep -h "^PART" "$D"/*.log; echo "ROOTS_OK $(grep -h '^ROOT_OK' "$D"/*.log | wc -l)"
