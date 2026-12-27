"""CPU test of the noise rows against the independent reference (cl807_reference.py, numpy only).  Real MTR dev inputs, no labels, no model.
usage: python -B test_noise_rows.py R4_DIR WINDOWS_JSONL WINDOWS_SHA INPUTS_ROOT PROCESSES
For 32 fixed windows, N1 / N1b x 4 amplitudes and N2 x 2: the stand-in predictor writes a digest of the row it received into the prediction; the
window is packed and reopened as npz; row q must carry the digest of the q-th row of the reference.  Also: zero amplitude leaves every row equal to
the native (N1, N1b) or to the unshifted action (N2), map and other fixed fields arrive unchanged, batches are 128 and the real tail.
Wrong programs that must be noticed: window number + 1, N1b with the experiment number of N1, last position not moved, invalid frames moved, rows off by one."""
import hashlib
import io
import json
import multiprocessing
import sys
import time
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, sys.argv[1])
import entry_tp as E
import noise_rows as N
from cl807_reference import IndependentWindow

np = E.np
FIXED = None


def digest(row):
    h = hashlib.sha256()
    for f in E.AGENT_FIELDS:
        h.update(np.ascontiguousarray(row[f]).tobytes())
    return np.frombuffer(h.digest(), dtype=np.uint8).astype(np.float32)


class Echo:
    """Predictor stand-in: query 0, frames 0-15 hold the 32 digest bytes of the row that reached the model boundary."""

    def __init__(self, arrays):
        self.maps = {k: v.tobytes() for k, v in arrays.items() if k.startswith('w_')}
        self.sizes = []

    def forward(self, agents, window, meta):
        b = len(agents['obj_trajs'])
        if any(window[k].tobytes() != v for k, v in self.maps.items()):
            raise ValueError('map or fixed field changed')
        t = np.zeros((b, 64, 30, 2), dtype=np.float32)
        for j in range(b):
            t[j, 0, :16] = digest({f: agents[f][j] for f in E.AGENT_FIELDS}).reshape(16, 2)
        p = np.zeros((b, 64), dtype=np.float32)
        p[:, 0] = 1
        self.sizes.append(b)
        ids = np.tile(np.arange(6), (b, 1))
        return {'traj': t, 'probs': p, 'kept_ids': ids, 'kept_traj': t[:, :6], 'top1': np.zeros(b, dtype=np.int16)}


def produce(meta, arrays, method, a, ordinal, zero=False):
    echo = Echo(arrays)
    out, side = N.noise_window(E, echo, meta, arrays, method, a, ordinal, zero)
    buf = io.BytesIO()
    np.savez(buf, side_json=np.frombuffer(E.canonical_json(side).encode('utf-8'), dtype=np.uint8), **out)
    buf.seek(0)
    with np.load(buf, allow_pickle=False) as z:
        back = {k: z[k] for k in z.files}
    return back, json.loads(bytes(back.pop('side_json'))), echo.sizes


def wanted(meta, arrays, method, a, ordinal, amplitude):
    w = SimpleNamespace(slot_ids=tuple(meta['slot_ids']), candidate_ids=tuple(meta['cand_ids']), s0={f: arrays['s0_' + f] for f in E.AGENT_FIELDS}, candidates={f: arrays['cand_' + f] for f in E.AGENT_FIELDS})
    ref = IndependentWindow(w, method, a, ordinal, amplitude)
    rows = [ref.row(q) for q in range(len(ref.keys))]
    return ref, np.stack([digest(x) for x, _ in rows]), [ids for _, ids in rows]


AMPS = {'N1': (0.1, 0.3, 1.0, 3.0), 'N1b': (0.1, 0.3, 1.0, 3.0), 'N2': (0.01, 0.1)}
TYPE = {'S0': 0, 'D': 1, 'R': 2}


def load(r):
    _, windows = E.load_input(Path(sys.argv[4]) / r['window_id'] / 'INPUT.json', r['input_sha256'])
    (meta, arrays, _), = windows
    return meta, arrays


def one(r):
    meta, arrays = load(r)
    before = {k: v.tobytes() for k, v in arrays.items()}
    k, L, c = r['n_slots'] - 1, r['n_candidates'], Counter()
    for method, amps in AMPS.items():
        if method != 'N2' and not L:
            continue
        for a in range(-1, len(amps)):
            zero = a < 0
            got, side, sizes = produce(meta, arrays, method, max(a, 0), r['ordinal'], zero)
            ref, want, ids = wanted(meta, arrays, method, max(a, 0), r['ordinal'], 0.0 if zero else amps[a])
            n = len(ref.keys)
            seen = got['traj'][:, 0, :16].reshape(len(got['traj']), 32)
            good = seen.shape == want.shape and (seen == want).all()
            if method == 'N2':
                good &= got['a_type'].tolist() == [TYPE[x['kind']] for x in ref.keys] and got['o_slot'].tolist() == [x['slot'] for x in ref.keys] and got['i_index'].tolist() == [x['candidate'] for x in ref.keys]
                good &= [list(x) for x in ids] == side['post_ids']
            else:
                good &= got['a_type'].tolist() == [3] * n and (got['i_index'].tolist() == list(range(n)) if method == 'N1b' else
                                                              [(o - 1) * L + i for o, i in zip(got['o_slot'].tolist(), got['i_index'].tolist())] == list(range(n)))
                if zero:
                    native = digest({f: arrays['s0_' + f] for f in E.AGENT_FIELDS})
                    good &= bool((seen == native).all())
            good &= sizes == side['batches'] == [min(128, n - s) for s in range(0, n, 128)]
            c['rows' if good else 'BAD'] += n
            c['zero_rows' if zero else 'moved_rows'] += n
            c['batches'] += len(sizes)
    if any(arrays[k].tobytes() != v for k, v in before.items()):
        c['BAD'] += 1
    return r['window_id'], dict(c)


def wrong_programs(r):
    """Each changed program must differ from the reference; returns the number of differing rows."""
    meta, arrays = load(r)
    real = N.kernels

    def changed(edit):
        def k(fields):
            names = real(fields)
            edit(names)
            return names
        return k

    def skip_last(names):
        f = names['shift_row']

        def shift(fields, j, delta):
            keep = fields['obj_trajs_last_pos'][j].copy()
            f(fields, j, delta)
            fields['obj_trajs_last_pos'][j] = keep
        names['shift_row'] = shift

    def move_invalid(names):
        f = names['shift_row']

        def shift(fields, j, delta):
            view = dict(fields, obj_trajs_mask=np.ones_like(fields['obj_trajs_mask']))
            f(view, j, delta)
        names['shift_row'] = shift

    out = {}
    cases = [('window number + 1', 'N1', 1, None), ('N1b with the number of N1', 'N1b', 0, lambda n: n.__setitem__('EXP', dict(n['EXP'], N1b=1))),
             ('last position not moved', 'N2', 0, skip_last), ('invalid frames moved', 'N2', 0, move_invalid)]
    for name, method, add, edit in cases:
        N.kernels = changed(edit) if edit else real
        got, _, _ = produce(meta, arrays, method, 1, r['ordinal'] + add)
        N.kernels = real
        _, want, _ = wanted(meta, arrays, method, 1, r['ordinal'], AMPS[method][1])
        out[name] = int((got['traj'][:, 0, :16].reshape(len(want), 32) != want).any(axis=1).sum())
    out['rows off by one'] = int((np.roll(want, 1, axis=0) != want).any(axis=1).sum())
    return out


def main():
    raw = Path(sys.argv[2]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != sys.argv[3]:
        raise SystemExit('window list digest')
    rows = [json.loads(x) for x in raw.decode('utf-8').splitlines()]
    place = N.ordinals([r['window_id'] for r in rows])
    fixed = [dict(rows[k * len(rows) // 32]) for k in range(32)]
    for r in fixed:
        r['ordinal'] = place[r['window_id']]
    t, total, bad = time.time(), Counter(), 0
    with multiprocessing.get_context('fork').Pool(int(sys.argv[5])) as pool:
        for wid, c in pool.imap_unordered(one, sorted(fixed, key=lambda r: -r['n_candidates'])):
            total.update(c)
            bad += bool(c.get('BAD'))
            if c.get('BAD'):
                print('BAD', wid, c, flush=True)
    print('PASS' if not bad and total['moved_rows'] else 'FAIL', 'NOISE_ROWS windows 32', json.dumps(dict(total), sort_keys=True), 'seconds', round(time.time() - t, 1), flush=True)
    gaps = [r for r in fixed if r['n_candidates']]
    with_gap = next((r for r in gaps if not load(r)[1]['s0_obj_trajs_mask'][1:].all()), None)
    caught = wrong_programs(with_gap)
    print('PASS' if all(caught.values()) else 'FAIL', 'WRONG_PROGRAMS', with_gap['window_id'][:10], json.dumps(caught, sort_keys=True), flush=True)
    print('NOISE_TEST', 'PASS' if not bad and all(caught.values()) else 'FAIL', flush=True)


if __name__ == '__main__':
    main()
