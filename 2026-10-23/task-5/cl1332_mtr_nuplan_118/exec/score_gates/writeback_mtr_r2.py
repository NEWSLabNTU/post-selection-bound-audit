"""Write-back of the registration (B10, CL137 row) for MTR, seed 07: every replacement on the 100 speed-list windows, compacted (the ledger) against in place.  Label-free.
Compacted: slot o is removed, the later slots move up, the inserted object comes last.  In place: the inserted object takes slot o, nothing else moves.
The forwards keep the ledger's own batches (128 consecutive actions of the window); native and deletion rows stay as they are, only the replacement rows change.
Second version: the readings of section 3 of CORRECTION_01_ORDER_READING_20261225.md are kept per action: distance between the two scored first choices, also when they are different candidates, and whether the choice changed.
Compared with the stored formal ledger: 64 trajectories x 30 frames, Top-1, kept six.  Tolerance of the registration: 1 mm and the same Top-1.  Recorded whatever it is.
Own checks: slot 31 in place is the compacted input byte for byte; outside slot o the in-place input equals the native one; the stored digests are checked.
usage: python -B writeback_mtr.py --program P --job J --job-sha S --list T3_LIST.json --formal LEDGER_DIR --formal-sha S --out DIR [--limit N]        python -B writeback_mtr.py selftest"""
import argparse
import io
import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_evidence_mtr as G  # noqa: E402

need = G.need


def in_place(built, s0, cand, table):
    """built: compacted batch; table: (kind, slot, candidate) of its rows.  Returns the batch with the replacements written in place."""
    out = {f: v.copy() for f, v in built.items()}
    for r, (kind, o, i) in enumerate(table):
        if kind == 2:
            for f in G.FIELDS:
                x = s0[f].copy()
                x[o] = cand[f][i]
                out[f][r] = x
                if o == G.SLOTS - 1:
                    need(x.tobytes() == built[f][r].tobytes(), 'slot 31 in place differs from the compacted input')
    return out


def scored(new, new_top, old, old_top):
    """per action: 30 distances in mm between the trajectory scored after and the one scored before; the two may be different candidates"""
    r = np.arange(len(new))
    d = new[r, new_top].astype(np.float64) - old[r, old_top].astype(np.float64)
    return 1000 * np.hypot(d[..., 0], d[..., 1])


def spread(v):
    v = np.asarray(v, float)
    return dict(n=len(v), **({q: float(np.quantile(v, p)) for q, p in (('median', .5), ('p90', .9), ('p99', .99), ('max', 1.0))} if len(v) else {}), over_1mm=int((v > 1).sum()), over_10mm=int((v > 10).sum()), over_100mm=int((v > 100).sum()))


def order_reading(rows, windows):
    """section 3 of the correction: shares, distances by class, per-window maxima with and without the changed choices"""
    r = [x for x in rows if x['kind'] == 2]
    sw, still = [x for x in r if not x['top1_same']], [x for x in r if x['top1_same']]
    per = {w: ([], []) for w in windows}
    for x in r:
        per[x['window']][0].append(x['scored_mean_mm'])
        if x['top1_same']:
            per[x['window']][1].append(x['scored_mean_mm'])
    have = [w for w in windows if per[w][0]]
    return dict(replacements=len(r), switched=len(sw), switched_share=len(sw) / max(len(r), 1), windows=len(windows), windows_with_replacements=len(have), windows_with_switch=len({x['window'] for x in sw}), windows_with_switch_share=len({x['window'] for x in sw}) / max(len(have), 1),
                switched_mm=spread([x['scored_mean_mm'] for x in sw]), not_switched_mm=spread([x['scored_mean_mm'] for x in still]), switched_end_mm=spread([x['scored_end_mm'] for x in sw]), not_switched_end_mm=spread([x['scored_end_mm'] for x in still]),
                window_max_all_mm=spread([max(per[w][0]) for w in have]), window_max_without_switched_mm=spread([max(per[w][1], default=0.0) for w in have]))


def summary(rows):
    r = [x for x in rows if x['kind'] == 2]
    slots = {}
    for o in range(1, G.SLOTS):
        s = [x for x in r if x['slot'] == o]
        slots[o] = dict(actions=len(s), over_1mm=sum(x['max_xy_m'] > 1e-3 for x in s), top1_changes=sum(not x['top1_same'] for x in s), max_xy_mm=1000 * max([x['max_xy_m'] for x in s], default=0.0))
    same = [x for x in rows if x['kind'] != 2 or x['slot'] == G.SLOTS - 1]
    worst = max(r, key=lambda x: x['max_xy_m']) if r else None
    return dict(replacements=len(r), over_1mm=sum(x['max_xy_m'] > 1e-3 for x in r), over_tolerance=sum(x['max_xy_m'] > 1e-3 or not x['top1_same'] for x in r), top1_changes=sum(not x['top1_same'] for x in r),
                kept_changes=sum(not x['kept_same'] for x in r), max_xy_mm=1000 * worst['max_xy_m'] if worst else 0.0, median_xy_mm=1000 * float(np.median([x['max_xy_m'] for x in r])) if r else 0.0,
                max_probability=max([x['max_probability'] for x in r], default=0.0), worst=worst, slots=slots,
                unchanged_inputs=len(same), unchanged_inputs_over_1mm=sum(x['max_xy_m'] > 1e-3 for x in same), unchanged_inputs_max_mm=1000 * max([x['max_xy_m'] for x in same], default=0.0))


def run(a):
    t0, out = time.time(), Path(a.out)
    out.mkdir()
    P = G.load_program(a.program)
    job = P.load_job(a.job, a.job_sha)
    need(job['kind'] == 'ledger' and job['mode'] == 'real', 'job')
    sys.path.insert(0, job['r4_dir'])
    import entry_tp as E
    import torch
    torch.set_num_threads(1)
    win = {r['window_id']: r for r in G.lines(job['windows_jsonl'], job['windows_jsonl_sha256'])}
    led = {r['window_id']: r for r in G.lines(Path(a.formal) / 'LEDGER.jsonl', a.formal_sha)}
    lst = json.loads(Path(a.list).read_text(encoding='utf-8'))['windows'][:a.limit or None]
    adapter, flags = P.build_adapter(E, job)
    rows = []
    for n, wid in enumerate(lst):
        _, windows = E.load_input(Path(job['inputs_root']) / wid / 'INPUT.json', win[wid]['input_sha256'])
        (meta, arrays, _), = windows
        s0, cand = ({f: arrays[p + f] for f in G.FIELDS} for p in ('s0_', 'cand_'))
        data = (Path(a.formal) / led[wid]['file']).read_bytes()
        need(G.sha(data) == led[wid]['sha256'], 'formal shard digest')
        with np.load(io.BytesIO(data), allow_pickle=False) as z:
            table = list(zip(z['a_type'].tolist(), z['o_slot'].tolist(), z['i_index'].tolist()))
            stored = {k: z[k] for k in ('traj', 'probs', 'top1', 'kept_ids')}
        actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
        need(len(actions) == len(table) == led[wid]['n_actions'], 'actions')
        for at in range(0, len(table), 128):
            part = table[at:at + 128]
            built = in_place(E.editor.build_actions(s0, cand, actions[at:at + 128]), s0, cand, part)
            o = adapter.forward({f: built[f] for f in G.FIELDS}, arrays, meta)
            d = np.hypot(*np.moveaxis(np.asarray(o['traj']).astype(float) - stored['traj'][at:at + 128].astype(float), -1, 0)).reshape(len(part), -1).max(axis=1)
            dp = np.abs(np.asarray(o['probs']).astype(float) - stored['probs'][at:at + 128].astype(float)).reshape(len(part), -1).max(axis=1)
            top_new, top_old = np.asarray(o['top1']).reshape(-1).astype(int), stored['top1'].reshape(-1)[at:at + 128].astype(int)
            sd = scored(np.asarray(o['traj']), top_new, stored['traj'][at:at + 128], top_old)
            for r, (kind, slot, i) in enumerate(part):
                rows.append(dict(scored_mean_mm=float(sd[r].mean()), scored_max_mm=float(sd[r].max()), scored_end_mm=float(sd[r][-1]), first_choice=[int(top_old[r]), int(top_new[r])], window=wid, q=at + r, kind=kind, slot=slot, candidate=i, max_xy_m=float(d[r]), max_probability=float(dp[r]), top1_same=bool(int(o['top1'][r]) == int(stored['top1'].reshape(-1)[at + r])),
                                 kept_same=bool(np.array_equal(o['kept_ids'][r], stored['kept_ids'][at + r]))))
        if n % 10 == 9:
            print(json.dumps(dict(windows=n + 1, seconds=round(time.time() - t0, 1))), flush=True)
    doc = dict(gate='B10_WRITEBACK', windows=len(lst), complete=not a.limit, **summary(rows), order_reading=order_reading(rows, lst), flags=flags, identity={k: v for k, v in adapter.identity.items() if k != 'checkpoint_hash_seconds'}, job_sha256=a.job_sha,
               formal_ledger_jsonl_sha256=a.formal_sha, program_sha256=G.sha(Path(__file__).read_bytes()), seconds=round(time.time() - t0, 1), peak_reserved=int(torch.cuda.max_memory_reserved()), labels_read=False)
    with open(out / 'ROWS.jsonl', 'x', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, sort_keys=True) + '\n')
    G.new_json(out / 'SUMMARY.json', dict(doc, rows_sha256=G.sha((out / 'ROWS.jsonl').read_bytes())))
    print('WRITEBACK', json.dumps({k: v for k, v in doc.items() if k != 'slots'}, sort_keys=True), flush=True)
    return 0


def selftest():
    rng, ok = np.random.default_rng(2), {}
    mk = lambda n: dict(obj_trajs=rng.normal(size=(n, 21, 39)).astype(np.float32), obj_trajs_mask=np.ones((n, 21), bool), obj_trajs_pos=rng.normal(size=(n, 21, 3)).astype(np.float32), obj_trajs_last_pos=rng.normal(size=(n, 3)).astype(np.float32))
    s0, cand = mk(32), mk(4)
    pool = {f: np.concatenate([s0[f], cand[f], np.zeros_like(cand[f][:1])]) for f in G.FIELDS}
    table = [x[:3] for x in G.rows_for(31, 4)]
    idx = [x[3] for x in G.rows_for(31, 4)]
    built = {f: pool[f][np.array(idx)] for f in G.FIELDS}
    got = in_place(built, s0, cand, table)
    ok['native and deletion rows untouched'] = all(got[f][:32].tobytes() == built[f][:32].tobytes() for f in G.FIELDS)
    k = table.index((2, 5, 2))
    ok['slot 5 holds candidate 2, the rest is native'] = all(np.array_equal(got[f][k][5], cand[f][2]) and np.array_equal(np.delete(got[f][k], 5, 0), np.delete(s0[f], 5, 0)) for f in G.FIELDS)
    ok['slot 5 in place differs from compacted'] = got['obj_trajs'][k].tobytes() != built['obj_trajs'][k].tobytes()
    k = table.index((2, 31, 0))
    ok['slot 31 is the same input'] = got['obj_trajs'][k].tobytes() == built['obj_trajs'][k].tobytes()
    wrong = {f: v.copy() for f, v in built.items()}
    wrong['obj_trajs'][k] += 1
    try:
        in_place(wrong, s0, cand, table); ok['a wrong slot-31 input is refused'] = False
    except ValueError:
        ok['a wrong slot-31 input is refused'] = True
    row = lambda kind, slot, x, top=True: dict(kind=kind, slot=slot, max_xy_m=x, top1_same=top, kept_same=True, max_probability=0.0)
    s = summary([row(0, -1, 0.0), row(1, 3, 0.0), row(2, 3, 0.002), row(2, 4, 0.0, False), row(2, 31, 1e-5)])
    ok['counts'] = (s['replacements'], s['over_1mm'], s['over_tolerance'], s['top1_changes'], s['unchanged_inputs'], s['unchanged_inputs_over_1mm']) == (3, 1, 2, 1, 3, 0)
    a = np.cumsum(rng.normal(size=(2, 64, 30, 2)), axis=2).astype(np.float32)
    d = scored(a, np.array([4, 7]), a, np.array([4, 9]))
    ok['a changed choice is measured between two candidates'] = d[0].max() == 0 and abs(d[1].mean() - 1000 * np.linalg.norm(a[1, 7].astype(float) - a[1, 9].astype(float), axis=-1).mean()) < 1e-9
    x = lambda w, m, top=True, kind=2: dict(window=w, kind=kind, scored_mean_mm=m, scored_end_mm=m, top1_same=top)
    q = order_reading([x('a', 5.0), x('a', 300.0, False), x('b', 0.5), x('b', 9.0, True, 1)], ['a', 'b', 'c'])
    ok['the reading keeps the two classes apart'] = (q['switched'], q['replacements'], q['windows_with_replacements'], q['windows_with_switch'], q['window_max_all_mm']['max'], q['window_max_without_switched_mm']['max'], q['not_switched_mm']['n'], q['switched_mm']['over_100mm']) == (1, 3, 2, 1, 300.0, 5.0, 2, 1)
    for k, v in ok.items():
        print('PASS' if v else 'FAIL', k)
    print('WRITEBACK_SELFTEST', 'PASS' if all(ok.values()) else 'FAIL', sum(map(bool, ok.values())), 'of', len(ok))
    return 0 if all(ok.values()) else 3


def main():
    if sys.argv[1:] == ['selftest']:
        return selftest()
    p = argparse.ArgumentParser()
    for k in ('program', 'job', 'job-sha', 'list', 'formal', 'formal-sha', 'out'):
        p.add_argument('--' + k, required=True)
    p.add_argument('--limit', type=int, default=0)
    try:
        return run(p.parse_args())
    except Exception:
        traceback.print_exc()
        return 3


if __name__ == '__main__':
    sys.exit(main())
