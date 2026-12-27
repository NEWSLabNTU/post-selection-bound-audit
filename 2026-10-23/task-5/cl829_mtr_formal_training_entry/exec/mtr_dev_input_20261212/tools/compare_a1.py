"""a1: the new builder's input against raw_run_01's input, field by field, bit by bit.
usage: python -B compare_a1.py REF_DIR(raw_run_01) NEW_NPZ NEW_JSON [--selftest]
NEW_JSON: INPUT.json of the builder, or PACKET.json of the packet control.  Last line: RESULT: PASS | FAIL."""
import json
import sys
from pathlib import Path

import numpy as np

NAMES = {a + b for a in ('s0_', 'cand_') for b in ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')} | {
    'w_' + b for b in ('map_polylines', 'map_polylines_mask', 'map_polylines_center', 'track_index_to_predict', 'center_objects_world', 'map_center')}


def ulp(a, b):
    i = {4: np.int32, 8: np.int64}[a.dtype.itemsize]
    x, y = a.view(i).astype(np.int64), b.view(i).astype(np.int64)
    m = np.iinfo(i).min
    x, y = np.where(x < 0, m - x, x), np.where(y < 0, m - y, y)
    return int(np.abs(x - y).max())


def compare(ref, new, ids_ref, ids_new):
    rows = [('fields', set(ref) == NAMES and set(new) == NAMES, 'ref %d new %d' % (len(ref), len(new)))]
    for k in sorted(NAMES):
        a, b = ref.get(k), new.get(k)
        if a is None or b is None:
            rows.append((k, False, 'absent'))
            continue
        same = a.dtype == b.dtype and a.shape == b.shape and a.tobytes() == b.tobytes()
        note = '%s %s' % (a.dtype, a.shape)
        if not same and a.shape == b.shape and a.dtype == b.dtype and a.dtype.kind == 'f':
            d = a != b
            note += ' differing values %d of %d, max abs %.3g, max ulp %d' % (d.sum(), d.size, float(np.abs(a.astype(np.float64) - b).max()), ulp(np.ascontiguousarray(a), np.ascontiguousarray(b)))
        elif not same:
            note += ' / %s %s' % (b.dtype, b.shape)
        rows.append((k, bool(same), note))
    for k in ('slot_ids', 'cand_ids', 'center_objects_type', 'window_id', 'target_id', 'dataset_name', 'frame'):
        if k in ids_new or k in ('slot_ids', 'cand_ids', 'center_objects_type'):
            rows.append(('meta.' + k, ids_ref[k] == ids_new.get(k), len(ids_ref[k]) if isinstance(ids_ref[k], list) else ids_ref[k]))
    return rows


def load(p):
    with np.load(p, allow_pickle=False) as z:
        return {k: z[k] for k in z.files}


def main():
    refdir = Path(sys.argv[1]) / 'input'
    ref, new = load(refdir / 'history.npz'), load(sys.argv[2])
    ids_ref = json.loads((refdir / 'INPUT.json').read_text(encoding='utf-8'))['windows'][0]['meta']
    j = json.loads(Path(sys.argv[3]).read_text(encoding='utf-8'))
    ids_new = j['windows'][0]['meta'] if 'windows' in j else j
    rows = compare(ref, new, ids_ref, ids_new)
    for n, ok, note in rows:
        print('%s %-28s %s' % ('SAME' if ok else 'DIFF', n, note))
    good = all(ok for _, ok, _ in rows)
    if '--selftest' in sys.argv:
        caught = 0
        for k in sorted(NAMES):
            bad = {n: v.copy() for n, v in ref.items()}
            raw = np.atleast_1d(bad[k]).copy()
            raw.reshape(-1).view(np.uint8)[raw.nbytes // 2] ^= 1
            bad[k] = raw.reshape(bad[k].shape)
            res = {n for n, ok, _ in compare(ref, bad, ids_ref, ids_ref) if not ok}
            caught += res == {k}
        swapped = dict(ids_ref, cand_ids=ids_ref['cand_ids'][1::-1] + ids_ref['cand_ids'][2:])
        caught += {n for n, ok, _ in compare(ref, ref, ids_ref, swapped) if not ok} == {'meta.cand_ids'}
        print('SELFTEST %d/%d single changes caught' % (caught, len(NAMES) + 1))
        good = good and caught == len(NAMES) + 1
    print('RESULT: ' + ('PASS' if good else 'FAIL'))
    return 0 if good else 1


if __name__ == '__main__':
    sys.exit(main())
