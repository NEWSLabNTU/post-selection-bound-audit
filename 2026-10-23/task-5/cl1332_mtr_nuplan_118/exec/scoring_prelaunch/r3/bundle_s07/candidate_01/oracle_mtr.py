"""Independent recomputation of MTR scores.  Imports numpy and the standard library only; reads the raw ledger shards, the label H5 and the
written score files, never the scoring package.  Distances are enclosed with exact integers (2^-149 grid, integer square roots at 2^-60 m),
so every stored loss is compared with the true value, and every stored radius must cover the difference."""
import hashlib
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path

import numpy as np

BITS = 60


def integer(v):
    n, d = float(v).as_integer_ratio()
    return (n << 149) // d


def true_ade(points, label):
    """Exact-to-2^-60 enclosure of the mean distance in mm."""
    low = high = 0
    for (x, y), (gx, gy) in zip(points, label):
        s = (integer(x) - integer(gx)) ** 2 + (integer(y) - integer(gy)) ** 2
        r = isqrt(s >> (298 - 2 * BITS))
        low, high = low + r, high + r + 1
    f = Fraction(1000, len(label) << BITS)
    return low * f, high * f


def check(raw_dir, jsonl_sha, score_dir, radii_path, label_of, stride):
    """label_of: window_id -> (30, 2) float array.  Checks every stride-th action of every window plus all switched replacements of it."""
    raw_dir, score_dir = Path(raw_dir), Path(score_dir)
    data = (raw_dir / 'LEDGER.jsonl').read_bytes()
    assert hashlib.sha256(data).hexdigest() == jsonl_sha
    shard = {json.loads(x)['window_id']: json.loads(x) for x in data.decode().splitlines()}
    rows, radii, windows = {}, {}, {}
    for line in (score_dir / 'ACTIONS.jsonl').open(encoding='utf-8'):
        r = json.loads(line)
        rows.setdefault(r['window_id'], []).append(r)
    for line in Path(radii_path).open(encoding='utf-8'):
        r = json.loads(line)
        radii.setdefault(r['window_id'], []).append(r)
    for line in (score_dir / 'WINDOWS.jsonl').open(encoding='utf-8'):
        r = json.loads(line)
        windows[r['window_id']] = r
    assert set(rows) == set(radii) == {w for w, r in windows.items() if r['scorable']}
    facts = dict(windows=len(rows), actions=0, checked=0, endpoint_checked=0, max_endpoint_error_mm=0.0, switched=0, deletions_switched=0, max_error_mm=0.0, max_radius_mm=0.0, best_replace=0)
    for wid, got in rows.items():
        raw = (raw_dir / shard[wid]['file']).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == shard[wid]['sha256']
        with np.load(raw_dir / shard[wid]['file'], allow_pickle=False) as z:
            t, p, kept, kind, slot, cand = (z[k] for k in ('traj', 'probs', 'kept_ids', 'a_type', 'o_slot', 'i_index'))
        n = len(p)
        assert len(got) == len(radii[wid]) == n
        label = np.asarray(label_of(wid), dtype=np.float64)
        top = [int(np.flatnonzero(q == q.max())[0]) for q in p]
        facts['actions'] += n
        facts['deletions_switched'] += sum(kind[j] == 1 and top[j] != top[0] for j in range(n))
        for j in range(n):
            g, rad = got[j], radii[wid][j]
            assert (g['action']['kind'], g['action']['slot'], g['action']['candidate']) == ('SDR'[kind[j]].replace('S', 'S0'), int(slot[j]), int(cand[j]))
            assert g['losses']['top1'] == top[j] and g['losses'] == rad['losses']
            assert set(g['descriptive']) == {'top1_endpoint_3s_mm'} and 'descriptive' not in rad and 'top1_endpoint_3s_mm' not in g['gains']
            switched = kind[j] == 2 and top[j] != top[0]
            assert ('native_winner_ade_mm' in g['losses']) == bool(switched)
            assert set(g['losses']) == {'top1', 'top1_ade_mm', 'minade_mm', 'weighted_ade_mm'} | ({'native_winner_ade_mm'} if switched else set())
            for m in ('top1_ade_mm', 'minade_mm', 'weighted_ade_mm'):
                assert g['gains'][m] == got[0]['losses'][m] - g['losses'][m]
            facts['switched'] += bool(switched)
            if j % stride and not (switched and facts['switched'] % 7 == 1):
                continue
            facts['checked'] += 1
            lo, hi = true_ade(t[j][top[j]][29:30], label[29:30])                              # one frame: the 3.0 s endpoint of the scored trajectory
            stored = Fraction.from_float(g['descriptive']['top1_endpoint_3s_mm'])
            off = max(lo - stored, stored - hi, Fraction(0))
            assert off <= hi * Fraction(1, 2 ** 50) + Fraction(1, 2 ** 40), (wid, j, 'endpoint')
            facts['endpoint_checked'] += 1
            facts['max_endpoint_error_mm'] = max(facts['max_endpoint_error_mm'], float(off))
            iv = [true_ade(q, label) for q in t[j]]
            w = [Fraction.from_float(float(x)) for x in p[j]]
            want = {'top1_ade_mm': iv[top[j]], 'minade_mm': tuple(min(iv[int(k)][i] for k in kept[j]) for i in (0, 1)),
                    'weighted_ade_mm': tuple(sum(a * b[i] for a, b in zip(w, iv)) for i in (0, 1))}
            if switched:
                want['native_winner_ade_mm'] = iv[top[0]]
            assert set(rad['radii_mm']) == set(want)
            for m, (lo, hi) in want.items():
                stored = Fraction.from_float(g['losses'][m])
                worst = max(abs(stored - lo), abs(stored - hi))
                r = Fraction.from_float(rad['radii_mm'][m])
                assert max(lo - stored, stored - hi, Fraction(0)) <= r, (wid, j, m)            # the true value is inside the stored radius
                facts['max_error_mm'] = max(facts['max_error_mm'], float(worst))
                facts['max_radius_mm'] = max(facts['max_radius_mm'], float(r))
        gains = [g['gains']['top1_ade_mm'] if kind[j] == 2 else None for j, g in enumerate(got)]
        best = max((x for x in gains if x is not None), default=0.0)
        b = windows[wid]['best']
        if best > 0:
            assert b['choice'] == 'replace' and b['gain_mm'] == best and got[gains.index(best)]['action'] == b['action']
            facts['best_replace'] += 1
        else:
            assert b == {'choice': 'abstain', 'action': None, 'gain_mm': 0.0}
    return {k: float(v) if k.startswith('max_') else int(v) for k, v in facts.items()}
