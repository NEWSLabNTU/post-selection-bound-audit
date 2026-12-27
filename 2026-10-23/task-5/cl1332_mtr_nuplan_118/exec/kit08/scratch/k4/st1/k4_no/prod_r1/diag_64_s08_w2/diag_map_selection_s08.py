"""Cause test for the jumps between two batch packings of the same actions (checks K5, K6a, K6b).  Label-free, one GPU, writes one JSON.
General form of diag_map_selection.py (64c52c60): the second packing is read from its job (batch size, natural or permuted order).
Hypothesis: MTR's decoder picks, per layer and query, the map polylines nearest to the trajectory predicted by the previous layer
(MTR.py apply_dynamic_map_collection, top-k).  The micrometre difference between batch sizes sometimes swaps the last chosen polyline.
usage: python -B diag_map_selection_r2.py JOB.json JOB_SHA256 PROFILE.json PROFILE_SHA256 SECOND_JOB.json SECOND_SHA256 OUT.json [FIXED_PER_WINDOW]
JOB = the formal (batch 128) check job; PROFILE = gap_profile.py output of the same two ledgers (its actions above 0.1 mm are all tested).
Actions tested: every action above 0.1 mm plus FIXED_PER_WINDOW (default 40) fixed actions per window (k*n//F).  Passes over the same actions:
  A  natural batches of 128, selections recorded            must reproduce the stored formal ledger bit for bit
  B  the batches of the second job, selections recorded     must reproduce the stored second ledger bit for bit
  C  B's batches with A's selections imposed on the tested rows, every layer     compared with A
  D  A's batches with B's selections imposed on the tested rows                  compared with B
(The output field names A_is_stored_formal / B_is_stored_certificate are kept for judge_selection.py: first / second stored ledger.)
Nothing is judged here; judge_selection.py applies the criteria written in PLAN_DIAG_K6b.md."""
import hashlib
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
sys.path.insert(0, str(HERE))
import ledger_4090_s08_pc as L  # noqa: E402
import compare_ledgers as C  # noqa: E402


class Selections:
    """Wraps the decoder's selection step: records its result per layer, or replaces it by a given one for given rows."""

    def __init__(self, decoder, torch):
        self.original, self.torch = decoder.apply_dynamic_map_collection, torch
        self.layers, self.margins, self.impose, self.replaced, self.k = [], [], None, 0, None
        decoder.apply_dynamic_map_collection = self

    def start(self, impose=None):
        self.layers, self.margins, self.impose, self.replaced = [], [], impose, 0

    def __call__(self, **kw):
        torch = self.torch
        chosen, base = self.original(**kw)
        layer = len(self.layers)
        pos = kw['map_pos'].clone()
        pos[~kw['map_mask']] = 10000000.0
        k = kw['num_waypoint_polylines']
        out = []
        for j in range(len(chosen)):                                                             # distance between the last chosen and the first left out
            d = (kw['pred_waypoints'][j][:, None, :, 0:2] - pos[j][None, :, None, 0:2]).norm(dim=-1).min(dim=-1)[0]
            if d.shape[1] > k:
                v = d.topk(k=k + 1, dim=-1, largest=False)[0]
                out.append((v[:, k] - v[:, k - 1]).cpu())
            else:
                out.append(torch.full((len(d),), float('inf')))
        self.margins.append(torch.stack(out))
        if self.impose is not None:
            rows, want = self.impose
            new = want[layer].to(chosen.device)
            self.replaced += int((new != chosen[rows]).any(dim=-1).sum())
            chosen = chosen.clone()
            chosen[rows] = new
        self.layers.append(chosen.detach().cpu().clone())
        return chosen, base


def main(v):
    job = L.load_job(v[0], v[1])
    raw = Path(v[2]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != v[3]:
        raise SystemExit('REFUSED: profile digest')
    second = L.load_job(v[4], v[5])
    if any(second[k] != job[k] for k in ('seed', 'checkpoint_sha256', 'selection', 'strict', 'gpu_uuid', 'windows_jsonl_sha256')) or second['kind'] != 'ledger':
        raise SystemExit('REFUSED: the two jobs differ in more than the packing')
    profile, cert_dir, out_path, fixed = json.loads(raw), Path(second['out']), Path(v[6]), int(v[7]) if len(v) > 7 else 40
    if out_path.exists():
        raise SystemExit('REFUSED: output exists')
    if job['mode'] == 'real':
        free, note = L.card_free(job, 14336)
        if not free:
            print('REFUSED: card busy', note)
            return 4
    sys.path.insert(0, job['r4_dir'])
    import entry_tp as E
    import torch
    np = E.np
    torch.set_num_threads(4)
    adapter, flags = L.build_adapter(E, job)
    decoder = adapter.model.motion_decoder
    sel = Selections(decoder, torch)
    _, frows = C.rows_of(job['out'])
    _, crows = C.rows_of(cert_dir)
    frow, crow = ({r['window_id']: r for r in rows} for rows in (frows, crows))
    over = {}
    for r in profile['over']:
        over.setdefault(r['window'], set()).add(r['row'])
    result, t0 = [], time.time()
    gap = lambda x, y: np.sqrt(((x.astype(np.float64) - y.astype(np.float64)) ** 2).sum(-1)).reshape(len(x), 64, -1).max(axis=2) * 1000
    same = lambda x, y: np.logical_and.reduce([(x[k].reshape(len(x[k]), -1) == y[k].reshape(len(y[k]), -1)).all(axis=1) for k in C.KEYS])
    for r in L.window_list(job):
        _, windows = E.load_input(Path(job['inputs_root']) / r['window_id'] / 'INPUT.json', r['input_sha256'])
        (meta, arrays, _), = windows
        actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
        n = len(actions)
        picked = sorted(over.get(r['window_id'], set()) | {k * n // fixed for k in range(fixed)})
        fa, _ = C.shard(job['out'], frow[r['window_id']])
        ca, _ = C.shard(cert_dir, crow[r['window_id']])
        where = ca['run_position'] if 'run_position' in ca else np.arange(n)
        run_order = np.argsort(where, kind='stable')
        store = {k: {f: [None] * len(picked) for f in C.KEYS} for k in 'ABCD'}

        def run(tag, idx, mine, impose=None):
            """One batch; keeps the outputs, selections and margins of the tested actions mine = [(place in picked, row in batch)]."""
            sel.start(impose)
            out, *_ = L.run_rows(E, adapter, meta, arrays, actions, idx, len(idx))
            for t_, m in mine:
                for f in C.KEYS:
                    store[tag][f][t_] = out[f][m:m + 1]
            return [[x[m] for x in sel.layers] for _, m in mine], [[x[m] for x in sel.margins] for _, m in mine], sel.replaced

        def batches(places, size, of):
            """Batches of a packing that contain tested actions: start -> (actions of the batch in run order, tested members)."""
            got = {}
            for t_, p in enumerate(picked):
                start = int(places[p]) // size * size
                got.setdefault(start, []).append((t_, int(places[p]) - start))
            return [([int(x) for x in of[s:s + size]], m) for s, m in sorted(got.items())]

        first, other = batches(np.arange(n), job['batch'], np.arange(n)), batches(where, second['batch'], run_order)
        chosen, margin, replaced = {'A': [None] * len(picked), 'B': [None] * len(picked)}, [None] * len(picked), 0
        for tag, group in (('A', first), ('B', other)):
            for idx, mine in group:
                lay, mar, _ = run(tag, idx, mine)
                for (t_, _), x, y in zip(mine, lay, mar):
                    chosen[tag][t_] = x
                    if tag == 'A':
                        margin[t_] = torch.stack(y).numpy()
        for tag, group, give in (('C', other, 'A'), ('D', first, 'B')):
            for idx, mine in group:
                want = [torch.stack([chosen[give][t_][layer] for t_, _ in mine]) for layer in range(len(chosen['A'][0]))]
                replaced += run(tag, idx, mine, ([m for _, m in mine], want))[2]
        sa = chosen['A'][0]
        swaps = [torch.stack([(x != y).any(dim=-1) for x, y in zip(chosen['A'][t_], chosen['B'][t_])]).numpy() for t_ in range(len(picked))]
        s = {t: {f: np.concatenate(x) for f, x in store[t].items()} for t in store}
        sw, mg = np.stack(swaps), np.stack(margin)
        ab, ca_, db = gap(s['A']['traj'], s['B']['traj']), gap(s['C']['traj'], s['A']['traj']), gap(s['D']['traj'], s['B']['traj'])
        pf, pc = same(s['A'], {f: fa[f][picked] for f in C.KEYS}), same(s['B'], {f: ca[f][picked] for f in C.KEYS})
        for t, p in enumerate(picked):
            hit = np.argwhere(sw[t])
            result.append({'window': r['window_id'], 'row': int(p), 'listed_over': p in over.get(r['window_id'], set()), 'A_is_stored_formal': bool(pf[t]), 'B_is_stored_certificate': bool(pc[t]),
                           'AB_mm': float(ab[t].max()), 'CA_mm': float(ca_[t].max()), 'DB_mm': float(db[t].max()), 'swapped_layer_query': hit.tolist()[:64], 'n_swapped': int(len(hit)),
                           'first_layer': int(hit[:, 0].min()) if len(hit) else None, 'margin_at_swaps_m': [float(mg[t, i, q]) for i, q in hit[:64]],
                           'AB_worst_query': int(ab[t].argmax())})
        print(json.dumps({'event': 'window', 'index': r['index'], 'tested': len(picked), 'replaced': replaced, 'elapsed_s': round(time.time() - t0)}), flush=True)
    out_path.write_text(json.dumps({'job_sha256': v[1], 'second_job_sha256': v[5], 'profile_sha256': v[3], 'program_sha256': L.sha_file(__file__), 'flags': flags, 'layers': len(sa), 'labels_read': False, 'actions': result},
                                   sort_keys=True, indent=1) + '\n', encoding='utf-8')
    print('DIAG_DONE', len(result), L.sha_file(out_path), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
