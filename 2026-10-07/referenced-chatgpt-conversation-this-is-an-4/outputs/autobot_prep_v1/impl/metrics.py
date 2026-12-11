"""Item 7: evaluation metrics, hierarchical aggregation and checkpoint selection (registration 3.3, 4.1, 4.4). numpy only."""
import json, math, struct, sys
import numpy as np


def window_metrics(traj, prob, gt):
    """traj (6,30,2), prob (6,), gt (30,2) -> (top1_ADE, minADE6). ADE = mean Euclidean distance over the 30 future steps.
    Top-1 = mode with the largest probability, smallest index on ties (np.argmax returns the first maximum)."""
    traj = np.asarray(traj, np.float64); gt = np.asarray(gt, np.float64); prob = np.asarray(prob)
    assert traj.shape == (6, 30, 2) and gt.shape == (30, 2) and prob.shape == (6,)
    ade = np.linalg.norm(traj - gt[None], axis=-1).mean(-1)
    return float(ade[int(np.argmax(prob))]), float(ade.min())


def single_traj_ade(traj, gt):
    traj = np.asarray(traj, np.float64); gt = np.asarray(gt, np.float64); assert traj.shape == gt.shape == (30, 2)
    return float(np.linalg.norm(traj - gt, axis=-1).mean())


def aggregate(rows, key):
    """rows: dicts with recording, vehicle_day, city and the metric `key`.
    window -> recording mean -> vehicle-day (recordings equal) -> city (vehicle-days equal) -> four cities equal."""
    rec = {}
    for r in rows: rec.setdefault((r['city'], r['vehicle_day'], r['recording']), []).append(float(r[key]))
    day = {}
    for (c, d, _), v in rec.items(): day.setdefault((c, d), []).append(float(np.mean(v)))
    city = {}
    for (c, _), v in day.items(): city.setdefault(c, []).append(float(np.mean(v)))
    per_city = {c: float(np.mean(v)) for c, v in sorted(city.items())}
    return float(np.mean(list(per_city.values()))), per_city


def select_checkpoint(history, key='minADE6', first_epoch=15, window=3):
    """history: list of dict(epoch, <key>) from evaluations every 5 epochs. Smoothed value at an evaluation = mean of it and the two
    previous evaluations; compared from epoch >= first_epoch on; choose the lowest, earlier one on ties; the selected checkpoint is the
    LAST of the three evaluations in the chosen group."""
    h = sorted(history, key=lambda r: r['epoch']); cands = []
    for i in range(len(h)):
        if i >= window - 1 and h[i]['epoch'] >= first_epoch:
            cands.append(dict(epoch=h[i]['epoch'], smoothed=float(np.mean([h[j][key] for j in range(i - window + 1, i + 1)])), members=[h[j]['epoch'] for j in range(i - window + 1, i + 1)]))
    if not cands: return None
    best = cands[0]
    for c in cands[1:]:
        if c['smoothed'] < best['smoothed']: best = c           # strict '<': ties keep the earlier evaluation
    return dict(selected_epoch=best['epoch'], smoothed=best['smoothed'], members=best['members'], candidates=cands)


def f64hex(x): return struct.pack('>d', float(x)).hex()


if __name__ == '__main__':      # selection script: python metrics.py <eval_history.jsonl> <out.json>
    hist = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
    res = select_checkpoint(hist)
    out = dict(selected_epoch=None) if res is None else dict(selected_epoch=res['selected_epoch'], members=res['members'], smoothed_hex=f64hex(res['smoothed']),
                                                            candidates=[dict(epoch=c['epoch'], members=c['members'], smoothed_hex=f64hex(c['smoothed'])) for c in res['candidates']])
    json.dump(out, open(sys.argv[2], 'w'), indent=1); print('selected_epoch', out['selected_epoch'])
