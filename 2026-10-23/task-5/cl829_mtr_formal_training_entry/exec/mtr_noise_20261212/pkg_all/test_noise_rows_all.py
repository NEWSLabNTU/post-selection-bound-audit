"""The registered input gates P, T, U, K on ALL 2,915 windows, every draw and amplitude: test_noise_rows.one (4e2436c8) window by window.
usage: python -B test_noise_rows_all.py R4_DIR WINDOWS_JSONL WINDOWS_SHA INPUTS_ROOT PROCESSES OUT.jsonl
Same comparison; only the reference rows are digested one at a time instead of being held in memory.  A restart skips windows already listed."""
import hashlib
import json
import multiprocessing
import os
import sys
import time
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'noise_r1'))
import test_noise_rows as T

N, E, np = T.N, T.E, T.np


def wanted(meta, arrays, method, a, ordinal, amplitude):
    w = SimpleNamespace(slot_ids=tuple(meta['slot_ids']), candidate_ids=tuple(meta['cand_ids']), s0={f: arrays['s0_' + f] for f in E.AGENT_FIELDS}, candidates={f: arrays['cand_' + f] for f in E.AGENT_FIELDS})
    ref = T.IndependentWindow(w, method, a, ordinal, amplitude)
    d, ids = np.empty((len(ref.keys), 32), dtype=np.float32), []
    for q in range(len(ref.keys)):
        row, who = ref.row(q)
        d[q] = T.digest(row)
        ids.append(who)
    return ref, d, ids


T.wanted = wanted


def main():
    raw = Path(sys.argv[2]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != sys.argv[3]:
        raise SystemExit('window list digest')
    rows = [json.loads(x) for x in raw.decode('utf-8').splitlines()]
    place = N.ordinals([r['window_id'] for r in rows])
    out = Path(sys.argv[6])
    done = {}
    if out.exists():
        for line in out.read_text(encoding='utf-8').splitlines():
            try:
                x = json.loads(line)
                done[x['window_id']] = x['counts']
            except ValueError:
                pass
    todo = sorted((dict(r, ordinal=place[r['window_id']]) for r in rows if r['window_id'] not in done), key=lambda r: (-r['n_candidates'], r['index']))
    t = last = time.time()
    with open(out, 'a', encoding='utf-8') as f, multiprocessing.get_context('fork').Pool(int(sys.argv[5])) as pool:
        for wid, c in pool.imap_unordered(T.one, todo):
            done[wid] = c
            f.write(json.dumps({'window_id': wid, 'counts': c}, sort_keys=True) + '\n')
            f.flush()
            if time.time() - last > 60:
                last = time.time()
                print(json.dumps({'event': 'progress', 'windows': len(done), 'rows': sum(x.get('rows', 0) for x in done.values()), 'bad': sum(x.get('BAD', 0) for x in done.values()), 'elapsed_s': round(last - t)}), flush=True)
        os.fsync(f.fileno())
    total = Counter()
    for c in done.values():
        total.update(c)
    R = sum((r['n_slots'] - 1) * r['n_candidates'] for r in rows)
    L = sum(1 + (r['n_slots'] - 1) * (1 + r['n_candidates']) for r in rows)
    ok = len(done) == len(rows) and not total['BAD'] and total['moved_rows'] == 8 * R + 2 * L and total['zero_rows'] == 2 * R + L
    print('NOISE_ALL', 'PASS' if ok else 'FAIL', json.dumps(dict(total), sort_keys=True), 'windows', len(done), 'expected moved', 8 * R + 2 * L, 'zero', 2 * R + L, 'seconds', round(time.time() - t), flush=True)


if __name__ == '__main__':
    main()
