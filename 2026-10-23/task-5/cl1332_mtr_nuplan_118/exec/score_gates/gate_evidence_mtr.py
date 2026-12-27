"""Label-free evidence that the MTR development scoring entry asks for before it may open the label file.  Runs on 118.
rank     --windows WINDOWS.jsonl --windows-sha S --inputs DIR --ledger DIR --ledger-sha S --workers W --out OUT.json [--limit N]
         Every action of every window is rebuilt here from the stored history rows by plain row indexing (not by the ledger's editor) and its
         digest is compared with the one stored in the ledger; slot order rule of the Wayformer RANK gate (occupied prefix, valid anchors
         first, ascending distance).  Two built-in controls per process must be refused: a replacement written in place, two slots swapped.
b10      --program LEDGER_PROGRAM.py --job JOB.json --job-sha S --orders B10_ORDERS.json --orders-sha S --cert LEDGER_DIR --cert-sha S
         --workers W --out DIR [--limit N]     (GPU; one action per forward)
         The registered list (100 windows, 32 actions each, four slot orders).  The surrounding slots are permuted together with all their
         fields; MTR has no slot-indexed parameter to synchronise.  Recorded per order: largest xy distance over 64 queries x 30 frames,
         Top-1 equality, kept-six equality, digest of the tensor that reached the encoder.  The unpermuted forward must equal the stored
         certificate ledger bit by bit.  Control: only one field permuted, which must change the output by more than the 1 mm line.
Lines: 0.1 mm investigation, 1 mm coordinate line.  Nothing here reads a label or a future frame."""
import argparse
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import time
import traceback
from collections import Counter
from multiprocessing import get_context
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
KIND = {0: 'S0', 1: 'D', 2: 'R'}
SLOTS = 32


def sha(b):
    return hashlib.sha256(b).hexdigest()


def need(c, m):
    if not c:
        raise ValueError(m)


def shard(wid):
    return 'w/' + sha(wid.encode('utf-8'))[:24] + '.npz'


def new_json(path, obj):
    with open(path, 'x', encoding='utf-8') as f:
        f.write(json.dumps(obj, sort_keys=True, indent=1) + '\n')
        f.flush()
        os.fsync(f.fileno())


def lines(path, want):
    data = Path(path).read_bytes()
    need(sha(data) == want, 'list digest differs: %s' % path)
    return [json.loads(x) for x in data.decode('utf-8').splitlines()]


def load_history(inputs, row):
    d = Path(inputs) / row['window_id']
    raw = (d / 'INPUT.json').read_bytes()
    need(sha(raw) == row['input_sha256'], 'input manifest digest')
    item, = json.loads(raw)['windows']
    data = (d / item['file']).read_bytes()
    need(sha(data) == item['sha256'] == row['history_sha256'], 'history digest')
    import io
    with np.load(io.BytesIO(data), allow_pickle=False) as z:
        s0 = {f: z['s0_' + f] for f in FIELDS}
        cand = {f: z['cand_' + f] for f in FIELDS}
    return item['meta'], s0, cand


def digest_rows(pool, idx):
    h = hashlib.sha256()
    for f in FIELDS:
        a = np.ascontiguousarray(pool[f][idx])
        h.update(f.encode() + str(a.dtype).encode() + str(a.shape).encode())
        h.update(a.tobytes())
    return h.hexdigest()


def rows_for(n_occ, n_cand):
    """(kind, slot, candidate, row indices); rows 0..31 native, 32..32+L-1 candidates, last = empty row."""
    empty = SLOTS + n_cand
    base = list(range(SLOTS))
    yield 0, -1, -1, base
    for o in range(1, n_occ + 1):
        yield 1, o, -1, base[:o] + base[o + 1:] + [empty]
    for o in range(1, n_occ + 1) if n_cand else ():
        for i in range(n_cand):
            yield 2, o, i, base[:o] + base[o + 1:] + [SLOTS + i]


def order_ok(idx, used, valid, dist):
    s = np.asarray(idx[1:])
    u, v = used[s], valid[s]
    n = int(u.sum())
    if not u[:n].all():
        return False
    v = v[:n]
    k = int(v.sum())
    return bool(v[:k].all() and (np.diff(dist[s[:k]]) >= 0).all())


def rank_one(a):
    row, led, inputs, ledger = a
    meta, s0, cand = load_history(inputs, row)
    ids, cids = meta['slot_ids'], meta['cand_ids']
    n_occ, L = sum(x is not None for x in ids) - 1, len(cids)
    with np.load(Path(ledger) / led['file'], allow_pickle=False) as z:
        side = json.loads(bytes(z['side_json']).decode('utf-8'))
        keys = list(zip(z['a_type'].tolist(), z['o_slot'].tolist(), z['i_index'].tolist()))
    need(led['file'] == shard(row['window_id']) and side['window_id'] == row['window_id'] == meta['window_id'], 'window identity')
    need(side['slot_ids'] == ids and side['cand_ids'] == cids, 'object identities')
    pool = {f: np.concatenate([s0[f], cand[f], np.zeros((1,) + s0[f].shape[1:], s0[f].dtype)]) for f in FIELDS}
    used = np.array([x is not None for x in ids] + [True] * L + [False])
    valid = pool['obj_trajs_mask'][:, -1]
    dist = np.linalg.norm(pool['obj_trajs'][:, -1, :2], axis=-1).astype(float)
    counts, bad_digest, bad_order, controls = Counter(), 0, 0, []
    stored, k = side['tensor_sha256'], -1
    for k, (kind, o, i, idx) in enumerate(rows_for(n_occ, L)):
        need(keys[k] == (kind, o, i), 'action key %d' % k)
        bad_digest += digest_rows(pool, idx) != stored[k]
        bad_order += not order_ok(idx, used, valid, dist)
        counts[KIND[kind]] += 1
    need(k + 1 == len(keys) == len(stored) == led['n_actions'] == row_actions(row), 'action count')
    if L:                                                            # controls on real rows of this window
        o = 1
        place = list(range(SLOTS))
        place[o] = SLOTS
        controls.append(digest_rows(pool, place) != stored[1 + n_occ])
        two = [s for s in range(1, SLOTS) if valid[s]]
        far = [s for s in two if dist[s] > dist[two[0]]]
        if far:
            swap = list(range(SLOTS))
            swap[two[0]], swap[far[-1]] = swap[far[-1]], swap[two[0]]
            controls.append(not order_ok(swap, used, valid, dist))
    return dict(counts), int(bad_digest), int(bad_order), controls, row['window_id']


def row_actions(r):
    occ = r['n_slots'] - 1
    return 1 + occ + occ * r['n_candidates']


def rank(a):
    t0 = time.time()
    rows = lines(a.windows, a.windows_sha)
    led = lines(Path(a.ledger) / 'LEDGER.jsonl', a.ledger_sha)
    need([r['window_id'] for r in rows] == [r['window_id'] for r in led], 'ledger order differs from the window list')
    head = json.loads((Path(a.ledger) / 'HEADER.json').read_text(encoding='utf-8'))
    work = [(r, l, a.inputs, a.ledger) for r, l in zip(rows, led)][:a.limit or None]
    work.sort(key=lambda w: -row_actions(w[0]))
    total, bad_d, bad_o, controls, refused, over = Counter(), 0, 0, 0, 0, []
    with get_context('fork').Pool(a.workers) as pool:
        for counts, d, o, ctl, wid in pool.imap_unordered(rank_one, work, chunksize=1):
            total.update(counts)
            bad_d, bad_o = bad_d + d, bad_o + o
            controls, refused = controls + len(ctl), refused + sum(ctl)
            if d or o:
                over.append([wid, d, o])
    ok = not bad_d and not bad_o and controls > 0 and refused == controls
    out = dict(gate='RANK', status='pass' if ok else 'fail', windows=len(work), windows_total=len(rows), evidence=dict(total), actions=sum(total.values()),
               digest_differences=bad_d, order_violations=bad_o, windows_with_violations=over[:50], controls=controls, controls_refused=refused,
               ledger_jsonl_sha256=a.ledger_sha, windows_sha256=a.windows_sha, seed=head['model']['seed'], checkpoint_sha256=head['model']['checkpoint_sha256'],
               packing=head['packing'], program_sha256=sha(Path(__file__).read_bytes()), seconds=round(time.time() - t0, 1), labels_read=False)
    new_json(a.out, out)
    print('RANK', json.dumps(out, sort_keys=True), flush=True)
    return 0 if ok else 3


# ------------------------------------------------------------------ B10 -------------------------------------------------------------------

def orders_for(k):
    occupied = list(range(1, k + 1))
    rng = np.random.Generator(np.random.PCG64(20261111))
    return [occupied[::-1], *[list(map(int, rng.permutation(occupied))) for _ in range(3)]]


def load_program(path):
    spec = importlib.util.spec_from_file_location('ledger_program', path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def gap(a, b):
    d = a['traj'][0].astype(np.float64) - b['traj'][0].astype(np.float64)
    return float(np.hypot(d[..., 0], d[..., 1]).max())


def b10_worker(a):
    import io
    P = load_program(a.program)
    job = P.load_job(a.job, a.job_sha)
    need(job['kind'] == 'ledger' and job['packing'] == 'certificate' and job['batch'] == 1 and job['mode'] == 'real', 'not the one-action check job')
    sys.path.insert(0, job['r4_dir'])
    import entry_tp as E
    import torch
    torch.set_num_threads(1)
    rows = {r['window_id']: r for r in lines(job['windows_jsonl'], job['windows_jsonl_sha256'])}
    led = {r['window_id']: r for r in lines(Path(a.cert) / 'LEDGER.jsonl', a.cert_sha)}
    raw = Path(a.orders).read_bytes()
    need(sha(raw) == a.orders_sha, 'order list digest')
    spec = json.loads(raw)['production']
    chosen = sorted(spec['actions'])[:a.limit or None][a.index::a.workers]
    adapter, flags = P.build_adapter(E, job)
    slot_parameters = [n for n, p in adapter.model.named_parameters() if SLOTS in tuple(p.shape) or SLOTS - 1 in tuple(p.shape)]
    seen = []
    adapter.model.context_encoder.register_forward_pre_hook(
        lambda m, args: seen.append({f: args[0]['input_dict'][f].detach().cpu().numpy().tobytes() for f in FIELDS}))
    result, controls = [], []

    def run(fields, arrays, meta):
        seen.clear()
        out = adapter.forward({f: v[None] for f, v in fields.items()}, arrays, meta)
        need(len(seen) == 1 and all(seen[0][f] == np.ascontiguousarray(fields[f]).tobytes() for f in FIELDS), 'the tensor at the encoder is not the one sent')
        return out

    for wid in chosen:
        r = rows[wid]
        _, windows = E.load_input(Path(job['inputs_root']) / wid / 'INPUT.json', r['input_sha256'])
        (meta, arrays, _), = windows
        s0, cand = ({f: arrays[p + f] for f in FIELDS} for p in ('s0_', 'cand_'))
        actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
        data = (Path(a.cert) / led[wid]['file']).read_bytes()
        need(sha(data) == led[wid]['sha256'], 'certificate shard digest')
        with np.load(io.BytesIO(data), allow_pickle=False) as z:
            stored = {k: z[k] for k in ('traj', 'probs', 'kept_ids', 'kept_traj', 'top1')}
        for q in spec['actions'][wid]:
            built = {f: v[0] for f, v in E.editor.build_actions(s0, cand, [actions[q]]).items()}
            k = int(built['obj_trajs_mask'].any(axis=1).sum()) - 1
            need(spec['orders']['%s:%d' % (wid, q)] == orders_for(k), 'the four orders differ from the pinned list')
            base = run(built, arrays, meta)
            same = all(base[f][0].tobytes() == stored[f][q].astype(base[f].dtype).tobytes() for f in stored)
            for n, order in enumerate(orders_for(k)):
                if order == list(range(1, k + 1)):
                    result.append(dict(window=wid, q=q, order=n, informative=False))
                    continue
                slots = [0, *order, *range(k + 1, SLOTS)]
                moved = {f: v[slots] for f, v in built.items()}
                need(any(moved[f].tobytes() != built[f].tobytes() for f in FIELDS), 'the order changes nothing')
                out = run(moved, arrays, meta)
                result.append(dict(window=wid, q=q, order=n, informative=True, max_xy_m=gap(out, base), top1_same=bool(out['top1'][0] == base['top1'][0]),
                                   kept_same=bool(np.array_equal(out['kept_ids'], base['kept_ids'])), max_probability=float(np.abs(out['probs'].astype(float) - base['probs'].astype(float)).max()),
                                   base_equals_certificate=same))
            if q == 0:
                wrong = dict(built, obj_trajs=built['obj_trajs'][[0, *orders_for(k)[0], *range(k + 1, SLOTS)]])
                controls.append(gap(run(wrong, arrays, meta), base))
    new_json(Path(a.out) / ('part_%02d.json' % a.index), dict(rows=result, controls=controls, flags=flags, identity={k: v for k, v in adapter.identity.items() if k != 'checkpoint_hash_seconds'},
             slot_parameters=slot_parameters, peak_reserved=int(torch.cuda.max_memory_reserved())))
    return 0


def b10(a):
    t0, out = time.time(), Path(a.out)
    out.mkdir()
    cmd = [sys.executable, '-B', str(Path(__file__).resolve()), 'b10-worker'] + sum((['--' + k.replace('_', '-'), str(getattr(a, k))] for k in
          ('program', 'job', 'job_sha', 'orders', 'orders_sha', 'cert', 'cert_sha', 'workers', 'out', 'limit')), [])
    ps = [subprocess.Popen(cmd + ['--index', str(i)], stdin=subprocess.DEVNULL, stdout=open(out / ('worker_%02d.out' % i), 'wb'), stderr=open(out / ('worker_%02d.err' % i), 'wb')) for i in range(a.workers)]
    rc = [p.wait() for p in ps]
    parts = [json.loads(p.read_text(encoding='utf-8')) for p in sorted(out.glob('part_*.json'))]
    rows = [r for p in parts for r in p['rows']]
    info = [r for r in rows if r['informative']]
    spec = json.loads(Path(a.orders).read_text(encoding='utf-8'))['production']
    wanted = sum(len(spec['actions'][w]) for w in sorted(spec['actions'])[:a.limit or None]) * 4
    controls = [c for p in parts for c in p['controls']]
    over = [r for r in info if r['max_xy_m'] > 1e-3 or not r['top1_same']]
    facts = dict(orders=len(rows), orders_wanted=wanted, informative=len(info), actions=len({(r['window'], r['q']) for r in rows}), windows=len({r['window'] for r in rows}),
                 max_xy_mm=1000 * max([r['max_xy_m'] for r in info], default=0.0), over_0_1mm=sum(r['max_xy_m'] > 1e-4 for r in info), over_1mm=sum(r['max_xy_m'] > 1e-3 for r in info),
                 top1_changes=sum(not r['top1_same'] for r in info), kept_changes=sum(not r['kept_same'] for r in info), max_probability=max([r['max_probability'] for r in info], default=0.0),
                 base_differs_from_certificate=len({(r['window'], r['q']) for r in info if not r['base_equals_certificate']}), controls=len(controls),
                 control_smallest_mm=1000 * min(controls, default=0.0), controls_over_1mm=sum(c > 1e-3 for c in controls),
                 slot_parameters=sorted({n for p in parts for n in p['slot_parameters']}), worker_rc=rc, peak_reserved=[p['peak_reserved'] for p in parts])
    whole = all(c == 0 for c in rc) and len(parts) == a.workers and len(rows) == wanted and len({json.dumps(p['identity'], sort_keys=True) for p in parts}) == 1
    ok = whole and info and not over and facts['base_differs_from_certificate'] == 0 and controls and max(controls) > 1e-3
    doc = dict(gate='B10', status='pass' if ok else ('over_line' if whole and over else 'fail'), facts=facts, over=over[:200], orders_sha256=a.orders_sha, job_sha256=a.job_sha,
               certificate_ledger_jsonl_sha256=a.cert_sha, seed=parts[0]['identity']['seed'] if parts else None, checkpoint_sha256=parts[0]['identity']['checkpoint_sha256'] if parts else None,
               program_sha256=sha(Path(__file__).read_bytes()), seconds=round(time.time() - t0, 1), labels_read=False)
    new_json(out / 'DETAIL.json', dict(doc, rows=rows))
    new_json(out / 'SUMMARY.json', dict(doc, detail_sha256=sha((out / 'DETAIL.json').read_bytes())))
    print('B10', json.dumps(dict(doc, over=over[:5]), sort_keys=True), flush=True)
    return 0 if ok else 3


def main():
    p = argparse.ArgumentParser()
    p.add_argument('what', choices=('rank', 'b10', 'b10-worker'))
    for k in ('windows', 'windows-sha', 'inputs', 'ledger', 'ledger-sha', 'program', 'job', 'job-sha', 'orders', 'orders-sha', 'cert', 'cert-sha', 'out'):
        p.add_argument('--' + k)
    for k in ('workers', 'limit', 'index'):
        p.add_argument('--' + k, type=int, default=0)
    a = p.parse_args()
    if a.what != 'b10-worker':
        return rank(a) if a.what == 'rank' else b10(a)
    try:
        return b10_worker(a)
    except Exception:
        traceback.print_exc()
        return 3


if __name__ == '__main__':
    sys.exit(main())
