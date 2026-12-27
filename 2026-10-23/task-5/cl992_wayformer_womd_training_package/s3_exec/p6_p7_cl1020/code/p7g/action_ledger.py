"""P7 segment 2: the formal full-action ledger of one seed (S0, deletions, replacements), batch 128 (RELEASE CL1020-30-R1 4.3).
usage: action_ledger.py PARAMS_JSON PARAMS_SHA256        one attempt per output folder

Actions, inputs, packing and storage are those of wfledger (bundle_s07/candidate_01, unchanged): write_ledger over the
P5X action cache.  Added here: the P6 landing and model of segment 1 (ref_xy30.py, imported), a disk check from the exact
action count, a progress line, a reread of every shard, and the comparison of each window's S0 row with segment 1:
the module's R gate (CL1020-31 section 4.3) on xy of all six modes over the first 30 steps, as registered (CL1020-32
section 2), plus Top-1.  Above 1e-4 m a window is investigated and reported; above 1e-3 m, or with any Top-1 change, the
ledger is not sealed (FAILED.json).  The largest difference over all 60 stored steps is reported and decides nothing.
S0_COMPARISON.json holds the result in either case.
"""
import hashlib
import json
import os
import sys
import time
import traceback
from pathlib import Path

import numpy as np

import ref_xy30 as R

HERE = Path(__file__).resolve().parent
NEED = {'segment', 'seed', 'device', 'output', 'action_cache', 'action_cache_index_sha256', 'windows', 'landing',
        'landing_manifest_sha256', 'checkpoint', 'checkpoint_sha256', 'config', 'config_sha256', 'reference',
        'reference_seal_sha256', 'min_free_disk_bytes'}
BYTES_PER_ACTION = 6 * 60 * 5 * 4 + 6 * 4 + 2
R_LIMIT, R_INVESTIGATE, MOST, STEPS = 1e-3, 1e-4, 64, 30


def same(a, b):
    return all(x.tobytes() == y.tobytes() for x, y in zip(a, b))


def investigate(p, index, ledger, model, ref, where, found):
    """Is a difference only the batch?  Both batches a window sat in are formed and run again; each must give its own
    stored bytes.  Then S0 alone, repeated 1 to 128 times, shows how the difference depends on the batch size."""
    from wfledger import history as H
    maps, agents, lines = H.MAP_FIELDS, H.AGENT_FIELDS, []

    def load(i):
        return H.load_window(p['action_cache'], index['windows'][i])

    for i in found:
        window, row = load(i), ledger.windows[i]
        first, last = row['batches'][0]
        group = [H.build_action(window, a)[0] for a in window.actions[first:last]]
        fields = {f: np.stack([g[f] for g in group]) for f in agents}
        fields.update({f: np.stack([window.maps[f]] * len(group)) for f in maps})
        stored = [x[0] for x in ledger.read_predictions(row)]
        ours = same([x[0] for x in model.forward(fields)], stored)
        at = where[row['key']['recording_id']]
        start = at // 128 * 128
        group = [load(j) for j in range(start, min(start + 128, len(index['windows'])))]
        fields = {f: np.stack([w.s0[f] for w in group]) for f in agents}
        fields.update({f: np.stack([w.maps[f] for w in group]) for f in maps})
        theirs = same([x[at - start] for x in model.forward(fields)], [x[at] for x in ref])
        sweep = []
        for size in (1, 2, 4, 8, 16, 32, 64, 128):
            t, _, top = model.forward({f: np.stack([v] * size) for f, v in {**window.s0, **window.maps}.items()})
            gap = np.abs(t[..., :2].astype(np.float64) - stored[0][..., :2])
            sweep.append(dict(size=size, max_abs_xy30_m=float(gap[:, :, :STEPS].max()), max_abs_xy_m=float(gap.max()),
                              top1_changes=int((top != stored[2]).sum())))
        lines.append(dict(ordinal=i, window_id=row['window_id'], ledger_batch_reproduces=ours, segment_1_batch_reproduces=theirs,
                          batch_is_the_cause=bool(ours and theirs), sweep_against_ledger=sweep))
    return lines


class Progress:
    """The adapter, with one printed line a minute."""
    def __init__(self, inner, total):
        self.inner, self.identity, self.total, self.done = inner, inner.identity, total, 0
        self.t0 = self.last = time.monotonic()

    def forward(self, fields):
        got = self.inner.forward(fields)
        self.done += len(got[2])
        if time.monotonic() - self.last >= 60 or self.done == self.total:
            self.last = time.monotonic()
            print('%s actions %d of %d, %.1f per second' % (R.now(), self.done, self.total, self.done / (self.last - self.t0)), flush=True)
        return got


def reference(p, identity):
    """Segment 1's sealed set, reread: {scenario_id: row}, and its three arrays."""
    root = Path(p['reference'])
    raw = (root / 'SEAL.json').read_bytes()
    R.need(hashlib.sha256(raw).hexdigest() == p['reference_seal_sha256'], 'segment 1 seal digest differs')
    for name, row in json.loads(raw)['files'].items():
        R.need(R.sha_file(root / name) == row['sha256'], 'segment 1 file differs: ' + name)
    R.need(json.loads((root / 'HEADER.json').read_bytes())['model'] == identity, 'segment 1 was made with another model identity')
    rows = [json.loads(x) for x in (root / 'WINDOWS.jsonl').read_bytes().splitlines()]
    return {r['scenario_id']: r['ordinal'] for r in rows}, [np.load(str(root / n), allow_pickle=False)
                                                           for n in ('trajectory_full.npy', 'probability.npy', 'top1.npy')]


def run(p, out):
    import torch
    from wfledger import adapter as A, history as H, ledger as L
    files, rows = R.landing(p)
    index = H.load_cache_index(p['action_cache'], p['action_cache_index_sha256'])
    ids = [w['key']['recording_id'] for w in index['windows']]
    R.need(len(ids) == p['windows'], 'window count differs: %d' % len(ids))
    R.need(ids == sorted(ids, key=lambda s: s.encode('utf-8')), 'windows are not in ordinal order')
    total = sum(len(H.actions_for(w['slot_ids'], w['candidate_ids'])) for w in index['windows'])
    status = os.statvfs(str(out))
    R.need(status.f_bavail * status.f_frsize >= p['min_free_disk_bytes'] + int(total * BYTES_PER_ACTION * 1.02), 'free disk below ledger size plus floor')
    source = hashlib.sha256(json.dumps({k: v for k, v in rows.items() if k.startswith('source/')}, sort_keys=True).encode()).hexdigest()
    model = A.load_wayformer_checkpoint(R.model_factory(files, rows), files / p['checkpoint'], p['checkpoint_sha256'],
                                        config_sha256=p['config_sha256'], source_sha256=source, device=p['device'])
    where, ref = reference(p, model.identity)
    R.need(set(where) == set(ids), 'segment 1 covers other windows')
    print('%s start: %d windows, %d actions' % (R.now(), len(ids), total), flush=True)
    t0 = time.monotonic()
    ledger_sha = L.write_ledger(p['action_cache'], out / 'ledger', Progress(model, total), 'formal', expected_cache_sha256=p['action_cache_index_sha256'])
    seconds = time.monotonic() - t0
    cuda = p['device'].startswith('cuda')
    peak = (torch.cuda.max_memory_allocated(), torch.cuda.max_memory_reserved()) if cuda else (None, None)
    ledger = L.Ledger(out / 'ledger', ledger_sha)
    s0 = dict(windows=0, identical_trajectory=0, identical_probability=0, top1_changes=0, max_abs_xy_m=0., max_abs_xy30_m=0., max_abs_probability=0.)
    large, late, changed = {}, 0, []
    for i, row in enumerate(ledger.windows):            # every shard reread and checked by the ledger's own reader
        got = ledger.read_predictions(row)
        at = where[row['key']['recording_id']]
        s0['windows'] += 1
        s0['identical_trajectory'] += got[0][0].tobytes() == ref[0][at].tobytes()
        s0['identical_probability'] += got[1][0].tobytes() == ref[1][at].tobytes()
        if got[2][0] != ref[2][at]:
            s0['top1_changes'] += 1
            changed.append(i)
        gap = np.abs(got[0][0][..., :2].astype(np.float64) - ref[0][at][..., :2])
        s0['max_abs_xy30_m'], s0['max_abs_xy_m'] = max(s0['max_abs_xy30_m'], float(gap[:, :STEPS].max())), max(s0['max_abs_xy_m'], float(gap.max()))
        if gap[:, :STEPS].max() > R_INVESTIGATE:
            large[i] = float(gap[:, :STEPS].max())
        late += bool(gap.max() > R_INVESTIGATE)
        s0['max_abs_probability'] = max(s0['max_abs_probability'], float(np.abs(got[1][0].astype(np.float64) - ref[1][at]).max()))
    look = sorted(set(changed) | set(large), key=lambda i: (i not in changed, -large.get(i, 0.)))
    passed = not changed and s0['max_abs_xy30_m'] <= R_LIMIT
    R.dump(out / 'S0_COMPARISON.json', dict(
        gate='R', compared='xy of all six modes, first 30 steps, of every S0 row in the ledger; Top-1; probabilities and all 60 steps reported',
        limit_m=R_LIMIT, investigate_above_m=R_INVESTIGATE, passed=passed, result=s0, windows_above_investigate=len(large), windows_above_investigate_on_60_steps=late,
        windows_with_top1_change=len(changed), investigated=min(len(look), MOST),
        windows={str(i): dict(max_abs_xy30_m=large.get(i), top1_changed=i in changed) for i in look},
        investigation=investigate(p, index, ledger, model, ref, where, look[:MOST])))
    R.need(passed, 'R gate: max xy difference %.3e m over the first 30 steps, Top-1 changes %d; the ledger is not sealed' % (s0['max_abs_xy30_m'], len(changed)))
    kinds = {}
    for row in ledger.windows:
        for a in row['actions']:
            kinds[a['kind']] = kinds.get(a['kind'], 0) + 1
    R.dump(out / 'HEADER.json', dict(
        kind='formal full-action ledger', seed=p['seed'], model=model.identity, windows=len(ids), actions=total, actions_by_kind=kinds,
        ledger_index_sha256=ledger_sha, action_cache_index_sha256=p['action_cache_index_sha256'], reference_seal_sha256=p['reference_seal_sha256'],
        s0_against_segment_1=s0, forward_and_write_seconds=seconds, params_sha256=sys.argv[2],
        code={f.relative_to(HERE).as_posix(): R.sha_file(f) for f in sorted(HERE.rglob('*.py'))},
        device_name=torch.cuda.get_device_name(0) if cuda else 'cpu', peak_allocated_bytes=peak[0], peak_reserved_bytes=peak[1], finished=R.now()))


def seal(out):
    """INDEX.json carries every shard digest (checked on the reread), so the seal lists the five top files."""
    names = ['START.json', 'HEADER.json', 'S0_COMPARISON.json', 'ledger/HEADER.json', 'ledger/INDEX.json']
    shards = {r['window_id'] + '.npz' for r in json.loads((out / 'ledger/INDEX.json').read_bytes())['windows']}
    R.need({f.name for f in out.iterdir()} == {'START.json', 'HEADER.json', 'S0_COMPARISON.json', 'ledger'}
           and {f.name for f in (out / 'ledger').iterdir()} == shards | {'HEADER.json', 'INDEX.json'}, 'missing or unexpected file before the seal')
    rows = {n: dict(bytes=(out / n).stat().st_size, sha256=R.sha_file(out / n)) for n in names}
    for f in [out / n for n in names] + [out / 'ledger' / n for n in shards]:
        os.chmod(str(f), 0o444)
    R.dump(out / 'SEAL.json', dict(status='sealed', files=rows, shards=len(shards), time=R.now()))
    os.chmod(str(out / 'SEAL.json'), 0o444)
    print('SEALED ' + R.sha_file(out / 'SEAL.json'), flush=True)


def main():
    raw = Path(sys.argv[1]).read_bytes()
    R.need(hashlib.sha256(raw).hexdigest() == sys.argv[2], 'parameter file digest differs')
    p = json.loads(raw)
    R.need(set(p) == NEED and p['segment'] == 'actions', 'parameter names differ')
    out = Path(p['output'])
    out.mkdir(parents=True, mode=0o700)
    R.dump(out / 'START.json', dict(pid=os.getpid(), time=R.now(), params=p, params_sha256=sys.argv[2]))
    try:
        run(p, out)
        seal(out)
    except BaseException as error:
        R.dump(out / 'FAILED.json', dict(time=R.now(), type=type(error).__name__, message=str(error)[:2000], trace=traceback.format_exc()[-6000:]))
        raise


if __name__ == '__main__':
    main()
