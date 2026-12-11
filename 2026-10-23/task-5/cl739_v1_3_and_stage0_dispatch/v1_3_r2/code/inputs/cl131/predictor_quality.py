"""Tool 7: predictor quality check - S0 ego Top-1 ADE / minADE and the non-ego vehicle baseline ADE in the same
dev scenes (ruling 11-10 13:06).  Two steps like the ledger: a label-free forward of the non-ego H5 records
(whitelisted input fields only), then a truth join that passes the split gate (dev refused by default, purpose
'predictor_quality').  The ego part reuses the ledger's S0 rows.
"""
import argparse
import io
import json
import os
import sys

import numpy as np

from . import cache_build as CB
from . import ledger as L
from .common import (AGENT_FIELDS, A_S0, SCORE_FRAMES, BlindRefused, append_jsonl, atomic_write_bytes, check_split,
                     guard_path, read_jsonl, sha256_file)
from .model_adapter import top1

NONEGO_FIELDS = AGENT_FIELDS + ('map_polylines', 'map_polylines_mask', 'track_index_to_predict', 'center_objects_id',
                                'scenario_id', 'center_objects_type')


def nonego_forward(adapter, source, provenance, scene_ids, sdc_id, out_dir, batch_size=64):
    """Label-free: forward every non-ego record of the given scenes; outputs only, no truth."""
    os.makedirs(guard_path(out_dir), exist_ok=True)
    groups = [p['group_name'] for s in scene_ids for p in provenance.get(str(s), []) if str(p['center_objects_id']) != sdc_id]
    done = {r['group'] for r in read_jsonl(os.path.join(out_dir, 'NONEGO.jsonl'))}
    todo = [g for g in groups if g not in done]
    for start in range(0, len(todo), batch_size):
        chunk = todo[start:start + batch_size]
        recs = [source.read(g, NONEGO_FIELDS) for g in chunk]
        st = lambda f: np.stack([np.asarray(r[f]) for r in recs])
        t, p = adapter.forward(st('obj_trajs'), st('obj_trajs_mask'), st('map_polylines'), st('map_polylines_mask'),
                               np.array([int(r['track_index_to_predict']) for r in recs], dtype=np.int64))
        for j, g in enumerate(chunk):
            buf = io.BytesIO()
            np.savez(buf, traj=t[j], probs=p[j])
            name = 'n_%s.npz' % g.replace('/', '_')
            sha = atomic_write_bytes(os.path.join(out_dir, name), buf.getvalue())
            append_jsonl(os.path.join(out_dir, 'NONEGO.jsonl'), {'group': g, 'file': name, 'sha256': sha,
                                                                 'scenario_id': str(recs[j]['scenario_id'])})
    return len(todo)


def _ade(ES, traj, probs, gt, mask):
    return ES.multimodal_metrics(traj[..., :2], probs, gt, np.asarray(mask)[:SCORE_FRAMES])


def score(split, unlock, ES, ego_truth, nonego_truth, ledger_dir, nonego_dir, cache_dir):
    """ego_truth.get(window_id), nonego_truth.get(group) -> (gt, mask).  Gate first, before any truth is touched."""
    check_split(split, 'predictor_quality', unlock)
    _, crows = CB.cache_index(cache_dir)
    ego = []
    for wid, lrow in sorted(L._ledger_rows(ledger_dir).items()):
        arrays, side = L.load_shard(ledger_dir, lrow)
        s0 = int(np.flatnonzero(arrays['a_type'] == A_S0)[0])
        gt, mask = ego_truth.get(wid)
        if not np.all(np.asarray(mask)[:SCORE_FRAMES]):
            continue
        m = _ade(ES, arrays['traj'][s0], arrays['probs'][s0], gt, mask)
        meta, _ = CB.load_window(cache_dir, dict(crows[wid], npz_file=None))
        ego.append({'window_id': wid, 'scenario_id': meta['scenario_id'], 'vehicle_day': meta['vehicle_day'],
                    'recording_id': meta['recording_id'], 'top1_ade': m['top1_ade'], 'min_ade': m['min_ade']})
    scene_day = {e['scenario_id']: e for e in ego}
    nonego, skipped = [], 0
    for r in read_jsonl(os.path.join(nonego_dir, 'NONEGO.jsonl')):
        p = os.path.join(nonego_dir, r['file'])
        if sha256_file(p) != r['sha256']:
            raise RuntimeError('non-ego output SHA mismatch: %s' % p)
        gt, mask = nonego_truth.get(r['group'])
        if not np.all(np.asarray(mask)[:SCORE_FRAMES]) or r['scenario_id'] not in scene_day:
            skipped += 1
            continue
        with np.load(p) as z:
            m = _ade(ES, z['traj'], z['probs'], gt, mask)
        e = scene_day[r['scenario_id']]
        nonego.append({'group': r['group'], 'window_id': e['window_id'], 'vehicle_day': e['vehicle_day'],
                       'recording_id': e['recording_id'], 'top1_ade': m['top1_ade'], 'min_ade': m['min_ade']})
    per_window = {}
    for r in nonego:
        per_window.setdefault(r['window_id'], []).append(r)
    nonego_w = [{'window_id': w, 'vehicle_day': rs[0]['vehicle_day'], 'recording_id': rs[0]['recording_id'],
                 'top1_ade': float(np.mean([x['top1_ade'] for x in rs])), 'min_ade': float(np.mean([x['min_ade'] for x in rs]))}
                for w, rs in per_window.items()]
    agg = lambda rows, f: ES.aggregate([{**r, 'identity': r['window_id'], 'vehicle_id': r['vehicle_day'], 'date': r['vehicle_day']}
                                        for r in rows], f)['total'] if rows else None
    return {'ego': {'windows': len(ego), 'top1_ade_mm': agg(ego, 'top1_ade'), 'min_ade_mm': agg(ego, 'min_ade')},
            'nonego': {'targets': len(nonego), 'windows': len(nonego_w), 'not_all_30_valid_or_no_ego': skipped,
                       'top1_ade_mm': agg(nonego_w, 'top1_ade'), 'min_ade_mm': agg(nonego_w, 'min_ade')},
            'weights': 'window (non-ego: mean over targets) -> recording -> vehicle-day, equal day weight'}
