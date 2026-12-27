"""K7 cause test: the S0 action alone and first in its natural batch, in single precision (as stored) and in double precision.
usage: python -B diag_float64_originals.py JOB.json JOB_SHA256 OUT.json FIXED_WINDOWS
JOB = the finished originals job (2,915 windows).  Double-precision conversion and selection recorder are those of diag_float64_r3.py /
diag_map_selection_r2.py (same folder).  Output has the fields judge_float64_r2.py reads.  Label-free, one GPU, one JSON."""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
sys.path.insert(0, str(HERE))
import ledger_4090_r2 as L  # noqa: E402
import compare_ledgers as C  # noqa: E402
from diag_float64_r3 import to_double  # noqa: E402
from diag_map_selection_r2 import Selections  # noqa: E402


def main(v):
    job, out_path, fixed = L.load_job(v[0], v[1]), Path(v[2]), int(v[3])
    if job['kind'] != 'originals' or job['selection'] != 'all' or job['strict'] or out_path.exists():
        raise SystemExit('REFUSED: not the finished originals job, or output exists')
    free, note = L.card_free(job)
    if not free:
        print('REFUSED: card busy', note)
        return 4
    stored, over = {}, set()
    _, lrows = C.rows_of(job['out'])
    for r in lrows:
        a = C.shard(job['out'], r)[0]
        stored[r['window_id']] = {k: a[k][:2] for k in C.KEYS}
        if C.xy_gap(a['traj'][0:1], a['traj'][1:2])[0] > C.INVESTIGATE:
            over.add(r['window_id'])
    sys.path.insert(0, job['r4_dir'])
    import entry_tp as E
    import torch
    np = E.np
    torch.set_num_threads(4)
    adapter, flags = L.build_adapter(E, job)
    sel = Selections(adapter.model.motion_decoder, torch)
    listed = L.window_list(job)
    keep = {k * len(listed) // fixed for k in range(fixed)}
    windows = []
    for r in listed:
        if r['index'] in keep or r['window_id'] in over:
            (meta, arrays, _), = E.load_input(Path(job['inputs_root']) / r['window_id'] / 'INPUT.json', r['input_sha256'])[1]
            actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
            windows.append(dict(id=r['window_id'], meta=meta, arrays=arrays, actions=actions, idx={'A': [0], 'B': list(range(min(len(actions), 128)))}))
    if len(over) == 0 or over - {w['id'] for w in windows}:
        raise RuntimeError('listed windows')
    print(json.dumps({'event': 'windows', 'tested': len(windows), 'listed': len(over)}), flush=True)

    def one(w, tag):
        sel.start()
        o, *_ = L.run_rows(E, adapter, w['meta'], w['arrays'], w['actions'], w['idx'][tag], 128)
        return {k: o[k][:1] for k in C.KEYS}, [x[0] for x in sel.layers]

    t0 = time.time()
    for precision in (32, 64):
        if precision == 64:
            to_double(adapter, torch)
        for w in windows:
            w[precision] = {t: one(w, t) for t in 'AB'}
            if w[precision]['A'][0]['traj'].dtype != (np.float32 if precision == 32 else np.float64):
                raise RuntimeError('output precision')
        print(json.dumps({'event': 'pass', 'precision': precision, 'elapsed_s': round(time.time() - t0)}), flush=True)
    mm = lambda a, b: float(C.xy_gap(a['traj'], b['traj'])[0] * 1000)
    same = lambda a, s, j: all(np.array_equal(a[k], s[k][j:j + 1]) for k in C.KEYS)
    flips = lambda p, q: sum(int((x != y).any(dim=-1).sum()) for x, y in zip(p, q))
    rows = []
    for w in windows:
        (a32, sa32), (b32, sb32), (a64, sa64), (b64, sb64) = w[32]['A'], w[32]['B'], w[64]['A'], w[64]['B']
        s = stored[w['id']]
        rows.append({'window': w['id'], 'row': 0, 'listed_over': w['id'] in over, 'A_is_stored': same(a32, s, 0), 'B_is_stored': same(b32, s, 1), 'gap32_mm': mm(a32, b32), 'gap64_mm': mm(a64, b64),
                     'A32_A64_mm': mm(a32, a64), 'B32_B64_mm': mm(b32, b64), 'changed32': flips(sa32, sb32), 'changed64': flips(sa64, sb64),
                     'prob_gap64': float(np.abs(a64['probs'] - b64['probs']).max()), 'same_top1_64': bool(a64['top1'][0] == b64['top1'][0])})
    out_path.write_text(json.dumps({'job_sha256': v[1], 'program_sha256': L.sha_file(__file__), 'flags': flags, 'labels_read': False, 'actions': rows}, sort_keys=True, indent=1) + '\n', encoding='utf-8')
    print('DIAG64_DONE', len(rows), L.sha_file(out_path), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
