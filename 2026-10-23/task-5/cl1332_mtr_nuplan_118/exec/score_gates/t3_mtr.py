"""T3 of the registration (amendment stage 2, B10, dated supplement): does the model read the numbers stored in fully invalid object slots?  Label-free.
Arm A: every native S0 with an empty slot (959 windows, window_id ascending, index 0..958), one input per forward.
Arm B: every single deletion on the 100 speed-list windows (3,100 inputs, list order then slot, index 100000+), the 31 deletions of a window in one forward.
Passes R0, R0' (same input again), P1 all 7.0, P2 the values of the first occupied non-target slot, P3 uniform on [-50, 50) from
Generator(PCG64(SeedSequence([20261113, 143, index]))), written in C order into obj_trajs, then obj_trajs_last_pos, then obj_trajs_pos of the empty slots.
Masks and every other input stay.  Compared bit by bit: 64 trajectories, 64 probabilities, Top-1, the six kept ids and trajectories.
usage: python -B t3_mtr.py run --program P --job J --job-sha S --list T3_LIST.json --under UNDER.json --out DIR --workers W [--limit N]        python -B t3_mtr.py selftest"""
import argparse
import json
import subprocess
import sys
import time
import traceback
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_evidence_mtr as G  # noqa: E402

need = G.need
VALUES = ('obj_trajs', 'obj_trajs_last_pos', 'obj_trajs_pos')
PASSES = ('R0', 'R0prime', 'P1', 'P2', 'P3')
OUT = ('traj', 'probs', 'top1', 'kept_ids', 'kept_traj')


def edit(fields, kind, index, slots=None):
    """(changed copy of one input, skipped).  slots None = the fully invalid ones."""
    mask = fields['obj_trajs_mask']
    s = np.flatnonzero(~mask.any(axis=1)).tolist() if slots is None else list(slots)
    need(s and 0 not in s, 'no empty slot, or the target is empty')
    out = {f: v.copy() for f, v in fields.items()}
    if kind == 'P1':
        for f in VALUES:
            out[f][s] = np.float32(7)
    elif kind == 'P2':
        used = [k for k in range(1, G.SLOTS) if mask[k].any()]
        if not used:
            return out, True
        for f in VALUES:
            out[f][s] = fields[f][used[0]]
    else:
        rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261113, 143, index])))
        for f in VALUES:
            v = rng.uniform(-50, 50, size=(len(s),) + fields[f].shape[1:]).astype(np.float32)
            v[v >= np.float32(50)] = np.nextafter(np.float32(50), np.float32(0))
            out[f][s] = v
    keep = [k for k in range(G.SLOTS) if k not in s]
    need(all(np.isfinite(out[f]).all() for f in VALUES), 'nonfinite input')
    need(out['obj_trajs'].tobytes() != fields['obj_trajs'].tobytes(), 'the perturbation changes nothing')
    need(all(out[f][keep].tobytes() == fields[f][keep].tobytes() for f in fields) and out['obj_trajs_mask'].tobytes() == mask.tobytes(), 'something else changed')
    return out, False


def compare(a, b):
    """one input of two passes; both are dicts of arrays without the batch axis"""
    d = np.hypot(*np.moveaxis(a['traj'].astype(float) - b['traj'].astype(float), -1, 0))
    return dict(same=all(a[k].tobytes() == b[k].tobytes() for k in OUT), top1_same=bool(np.array_equal(a['top1'], b['top1'])), max_xy_m=float(d.max()),
                max_probability=float(np.abs(a['probs'].astype(float) - b['probs'].astype(float)).max()), finite=bool(np.isfinite(b['traj']).all() and np.isfinite(b['probs']).all()))


def worker(a):
    P = G.load_program(a.program)
    job = P.load_job(a.job, a.job_sha)
    need(job['kind'] == 'ledger' and job['mode'] == 'real', 'job')
    sys.path.insert(0, job['r4_dir'])
    import entry_tp as E
    import torch
    torch.set_num_threads(1)
    rows = {r['window_id']: r for r in G.lines(job['windows_jsonl'], job['windows_jsonl_sha256'])}
    lst = json.loads(Path(a.list).read_text(encoding='utf-8'))['windows']
    under = json.loads(Path(a.under).read_text(encoding='utf-8'))
    need(under == sorted(set(under)) and set(under) <= set(rows), 'arm A list')
    need(len(under) == 959 and len(lst) == 100, 'registered support: %d and %d' % (len(under), len(lst)))
    tasks = [('A', i, w) for i, w in enumerate(under[:a.limit or None])] + [('B', i, w) for i, w in enumerate(lst[:a.limit or None])]
    adapter, flags = P.build_adapter(E, job)
    result, positive = [], None

    def forward(inputs, arrays, meta):
        o = adapter.forward({f: np.stack([x[f] for x in inputs]) for f in G.FIELDS}, arrays, meta)
        return [{k: np.asarray(o[k][i]) for k in OUT} for i in range(len(inputs))]

    for arm, i, wid in tasks[a.index::a.workers]:
        _, windows = E.load_input(Path(job['inputs_root']) / wid / 'INPUT.json', rows[wid]['input_sha256'])
        (meta, arrays, _), = windows
        s0, cand = ({f: arrays[p + f] for f in G.FIELDS} for p in ('s0_', 'cand_'))
        occ = int(s0['obj_trajs_mask'].any(axis=1).sum()) - 1
        if arm == 'A':
            need(np.flatnonzero(~s0['obj_trajs_mask'].any(axis=1)).tolist() == list(range(1 + occ, G.SLOTS)), 'empty slots are not the tail')
            base, idx, slot = [s0], [i], [-1]
        else:
            need(occ == G.SLOTS - 1, 'a speed-list window is not full')
            dels = [x for x in E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])][1:G.SLOTS]
            built = E.editor.build_actions(s0, cand, dels)
            base = [{f: built[f][k] for f in G.FIELDS} for k in range(G.SLOTS - 1)]
            for o, x in enumerate(base, 1):
                want = [k for k in range(G.SLOTS) if k != o]
                need(np.flatnonzero(~x['obj_trajs_mask'].any(axis=1)).tolist() == [G.SLOTS - 1] and all(x[f][:-1].tobytes() == s0[f][want].tobytes() for f in G.FIELDS), 'not the compacted deletion')
            idx, slot = [100000 + i * (G.SLOTS - 1) + k for k in range(G.SLOTS - 1)], list(range(1, G.SLOTS))
        first = forward(base, arrays, meta)
        for p in PASSES[1:]:
            pairs = [(x, False) for x in base] if p == 'R0prime' else [edit(x, p, n) for x, n in zip(base, idx)]
            got = forward([x for x, _ in pairs], arrays, meta)
            for k, (_, skipped) in enumerate(pairs):
                result.append(dict(arm=arm, index=idx[k], window=wid, slot=slot[k], what=p, skipped=skipped, empty=int((~base[k]['obj_trajs_mask'].any(axis=1)).sum()), **compare(first[k], got[k])))
        if arm == 'A' and i == 0:                     # positive control: the same edit in the first occupied slot must change the output
            used = [k for k in range(1, G.SLOTS) if s0['obj_trajs_mask'][k].any()]
            need(used, 'no occupied slot for the positive control')
            positive = compare(first[0], forward([edit(s0, 'P1', 0, [used[0]])[0]], arrays, meta)[0])
    G.new_json(Path(a.out) / ('part_%02d.json' % a.index), dict(rows=result, positive=positive, flags=flags, identity={k: v for k, v in adapter.identity.items() if k != 'checkpoint_hash_seconds'},
               peak_reserved=int(torch.cuda.max_memory_reserved())))
    return 0


def judge(rows, positive, whole):
    table = {}
    for arm in 'AB':
        for p in PASSES[1:]:
            x = [r for r in rows if r['arm'] == arm and r['what'] == p]
            c = [r for r in x if not r['skipped']]
            table[arm + ' ' + p] = dict(inputs=len(x), compared=len(c), skipped=len(x) - len(c), changed=sum(not r['same'] for r in c), top1_changes=sum(not r['top1_same'] for r in c),
                                        max_xy_mm=1000 * max([r['max_xy_m'] for r in c], default=0.0), max_probability=max([r['max_probability'] for r in c], default=0.0), nonfinite=sum(not r['finite'] for r in c))
    repeat = all(table[a + ' R0prime']['changed'] == 0 for a in 'AB')
    support = all(table['A ' + p]['inputs'] == 959 and table['B ' + p]['inputs'] == 3100 for p in PASSES[1:])
    control = positive is not None and not positive['same']
    changed = sum(table[a + ' ' + p]['changed'] for a in 'AB' for p in PASSES[2:])
    status = ('not_attributable' if not repeat else 'fail') if not (whole and support and control and repeat) else ('invariant' if changed == 0 else 'sensitive_to_padding')
    return dict(gate='T3', status=status, table=table, repeat_bitwise=repeat, support_as_registered=support, positive_control_changes=control, positive=positive)


def run(a):
    t0, out = time.time(), Path(a.out)
    out.mkdir()
    cmd = [sys.executable, '-B', str(Path(__file__).resolve()), 'worker'] + sum((['--' + k.replace('_', '-'), str(getattr(a, k))] for k in ('program', 'job', 'job_sha', 'list', 'under', 'out', 'workers', 'limit') if getattr(a, k) is not None), [])
    ps = [subprocess.Popen(cmd + ['--index', str(i)], stdin=subprocess.DEVNULL, stdout=open(out / ('worker_%02d.out' % i), 'wb'), stderr=open(out / ('worker_%02d.err' % i), 'wb')) for i in range(a.workers)]
    rc = [p.wait() for p in ps]
    parts = [json.loads(p.read_text(encoding='utf-8')) for p in sorted(out.glob('part_*.json'))]
    whole = all(c == 0 for c in rc) and len(parts) == a.workers and len({json.dumps(p['identity'], sort_keys=True) for p in parts}) == 1
    rows = sorted((r for p in parts for r in p['rows']), key=lambda r: (r['arm'], r['index'], r['what']))
    doc = judge(rows, next((p['positive'] for p in parts if p['positive']), None), whole)
    doc.update(worker_rc=rc, job_sha256=a.job_sha, list_sha256=G.sha(Path(a.list).read_bytes()), under_sha256=G.sha(Path(a.under).read_bytes()), program_sha256=G.sha(Path(__file__).read_bytes()), seconds=round(time.time() - t0, 1), labels_read=False,
               seed=parts[0]['identity']['seed'] if parts else None, checkpoint_sha256=parts[0]['identity']['checkpoint_sha256'] if parts else None, peak_reserved=[p['peak_reserved'] for p in parts])
    G.new_json(out / 'ROWS.json', rows)
    G.new_json(out / 'SUMMARY.json', dict(doc, rows_sha256=G.sha((out / 'ROWS.json').read_bytes())))
    print('T3', json.dumps(doc, sort_keys=True), flush=True)
    return 0 if doc['status'] in ('invariant', 'sensitive_to_padding') else 3


def selftest():
    rng = np.random.default_rng(1)
    m = np.zeros((32, 21), bool); m[:5] = True
    x = dict(obj_trajs=rng.normal(size=(32, 21, 39)).astype(np.float32), obj_trajs_mask=m, obj_trajs_pos=rng.normal(size=(32, 21, 3)).astype(np.float32), obj_trajs_last_pos=rng.normal(size=(32, 3)).astype(np.float32))
    ok = {}
    for k in ('P1', 'P2', 'P3'):
        y, s = edit(x, k, 3)
        ok[k] = not s and all(y[f][:5].tobytes() == x[f][:5].tobytes() for f in x) and all(y[f][5:].tobytes() != x[f][5:].tobytes() for f in VALUES)
    ok['P2 copies slot 1'] = bool((edit(x, 'P2', 0)[0]['obj_trajs'][7] == x['obj_trajs'][1]).all())
    n = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261113, 143, 3]))).uniform(-50, 50, size=(27, 21, 39)).astype(np.float32)
    ok['P3 is the registered draw'] = edit(x, 'P3', 3)[0]['obj_trajs'][5:].tobytes() == n.tobytes()
    lone = dict(x, obj_trajs_mask=np.vstack([np.ones((1, 21), bool), np.zeros((31, 21), bool)]))
    ok['P2 skipped without an occupied slot'] = edit(lone, 'P2', 0)[1]
    try:
        edit(dict(x, obj_trajs_mask=np.ones((32, 21), bool)), 'P1', 0); ok['full input refused'] = False
    except ValueError:
        ok['full input refused'] = True
    row = lambda arm, i, p, same=True: dict(arm=arm, index=i, what=p, skipped=False, same=same, top1_same=True, max_xy_m=0.0 if same else 0.1, max_probability=0.0, finite=True)
    rows = [row('A', i, p) for i in range(959) for p in PASSES[1:]] + [row('B', i, p) for i in range(3100) for p in PASSES[1:]]
    good, pos = judge(rows, dict(same=False), True), dict(same=False)
    ok['judge invariant'] = good['status'] == 'invariant'
    ok['judge sees one changed input'] = judge(rows[:2] + [row('A', 0, 'P2', False)] + rows[3:], pos, True)['status'] == 'sensitive_to_padding' if rows[2]['what'] == 'P2' else judge([row('A', 0, 'P2', False) if (r['arm'], r['index'], r['what']) == ('A', 0, 'P2') else r for r in rows], pos, True)['status'] == 'sensitive_to_padding'
    ok['judge stops on a changed repeat'] = judge([row('A', 0, 'R0prime', False) if (r['arm'], r['index'], r['what']) == ('A', 0, 'R0prime') else r for r in rows], pos, True)['status'] == 'not_attributable'
    ok['judge fails on a missing input'] = judge(rows[4:], pos, True)['status'] == 'fail'
    ok['judge fails when the positive control does nothing'] = judge(rows, dict(same=True), True)['status'] == 'fail'
    for k, v in ok.items():
        print('PASS' if v else 'FAIL', k)
    print('T3_SELFTEST', 'PASS' if all(ok.values()) else 'FAIL', sum(map(bool, ok.values())), 'of', len(ok))
    return 0 if all(ok.values()) else 3


def main():
    p = argparse.ArgumentParser()
    p.add_argument('what', choices=('run', 'worker', 'selftest'))
    for k in ('program', 'job', 'job-sha', 'list', 'under', 'out'):
        p.add_argument('--' + k)
    for k in ('workers', 'limit', 'index'):
        p.add_argument('--' + k, type=int, default=0)
    a = p.parse_args()
    if a.what == 'worker':
        try:
            return worker(a)
        except Exception:
            traceback.print_exc()
            return 3
    return selftest() if a.what == 'selftest' else run(a)


if __name__ == '__main__':
    sys.exit(main())
