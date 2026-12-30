"""Use CL149's identity, reference and scorer interfaces with MTR S0 and the same native history."""
import hashlib
from pathlib import Path

import numpy as np
import cl149_gate as gate
from cl131.common import canonical_json
from wfledger.history import load_cache_index, load_window
from wfledger.storage import file_sha


def require(condition, message):
    if not condition:
        raise ValueError(message)


def six_kept(trajectory, probability, top1, kept):
    """The scorer takes six trajectories: the six kept queries in ascending query order, so its first-maximum rule gives the registered Top-1."""
    order = np.sort(np.asarray(kept))
    require(int(order[int(np.argmax(probability[order]))]) == int(top1), 'registered Top-1 is not among the kept queries at a tie')
    return dict(trajectories=trajectory[order][:, :, :2].copy(), probabilities=probability[order].copy())


def load_sources(bindings):
    for role, (path, expected) in bindings['files'].items():
        require(file_sha(path) == expected, 'F3 source changed: ' + role)
    files = bindings['files']
    scorer, eligibility = gate.load_ego_scorer(str(Path(files['scorer'][0]).parent), files['eligibility'][0])
    windows = gate.read_window_list(*files['windows'])
    matched = gate.read_matched(*files['matched'])
    manifest = gate.CB.read_manifest(files['scene_manifest'][0])
    return scorer, eligibility, windows, matched, manifest


def assemble(ledger, cache, bindings, *, rehearsal_list=False, observe08=None):
    scorer, eligibility, windows, matched, manifest = load_sources(bindings)
    cache_index = load_cache_index(cache, ledger.header['cache_sha256'])
    by_key = {(r['key']['recording_id'], r['key']['anchor_us']): r for r in ledger.windows}
    require(len(by_key) == len(ledger.windows), 'duplicate recording and anchor')
    cached = {r['window_id']: r for r in cache_index['windows']}
    if observe08 is not None:
        require(not rehearsal_list, '08 observer scope')
        observe08.mapping(ledger, cached)
    ev, hist, auth, outputs, wid_map = [], {}, {}, {}, {}
    excluded = []
    for r in windows:
        rec, anchor = r['recording_id'], int(r['actual_anchor_timestamp_us'])
        pair = rec, anchor
        if (pair not in by_key if rehearsal_list else rec not in matched):
            excluded.append(rec)
            continue
        require(pair in by_key, 'matched window missing from formal ledger')
        meta = by_key[pair]
        day = r['vehicle_day'] if rehearsal_list else matched[rec]
        require(day == meta['vehicle_day'] == r['vehicle_day'], 'vehicle-day binding differs')
        vehicle, date = gate.split_vehicle_day(day)
        row = dict(recording_id=rec, actual_anchor_timestamp_us=anchor, model_timestamps_sha256=r['model_timestamps_sha256'],
                   vehicle_day=day, vehicle_id=vehicle, date=date)
        ident = gate.identity(row)
        ev.append(row)
        wid = meta['window_id']
        window = load_window(cache, cached[wid])
        require(window.key == meta['key'] and int(window.maps['track_index_to_predict']) == 0, 'target identity differs')
        hist[ident] = dict(history_xy=window.s0['obj_trajs'][0, :, :2].copy(),
                           history_valid=window.s0['obj_trajs_mask'][0].copy())
        entry = manifest[pair]
        path = Path(bindings['scene_root']) / Path(entry['path']).name
        scene, _ = gate.NR.unpickle_scene(gate.NR.load_scene_bytes(str(path), entry['sha256']))
        require(str(scene['metadata']['sdc_id']) == meta['key']['center_id'], 'scene target differs')
        auth[ident] = gate.authority_from_scene(scene, anchor)
        del scene
        indices = [j for j, a in enumerate(meta['actions']) if a['kind'] == 'S0']
        require(indices == [0], 'original S0 action differs')
        prediction = ledger.read_predictions(meta)
        trajectory, probability, top1 = prediction
        outputs[ident] = six_kept(trajectory[0], probability[0], top1[0], prediction.kept[0])
        wid_map[ident] = wid
    ids = [list(gate.identity(r)) for r in ev]
    require(len(wid_map) == len(ids) and bool(ids), 'empty or duplicate evaluation identities')
    digest = hashlib.sha256(canonical_json(ids).encode()).hexdigest()
    if not rehearsal_list:
        require(digest == bindings['a1'], 'registered matched evaluation identity differs')
    asm = dict(eval_list=ev, hist=hist, authority=auth, model_outputs=outputs, identities_sha256=digest,
               excluded_not_matched=len(excluded), excluded_recordings=sorted(set(excluded)))
    return scorer, eligibility, asm, wid_map


def describe_certificate(scorer, asm, wid_map, raw):
    records = {}
    for ident, wid in wid_map.items():
        gt, mask = raw[wid]
        records[ident] = dict(asm['hist'][ident], center_gt_trajs=gt, center_gt_trajs_mask=mask)
    result = scorer.score(asm['eval_list'], records, asm['authority'], asm['model_outputs'])
    comparisons = result['minimum_usability_gate']['comparisons']
    return dict(identities_sha256=asm['identities_sha256'],
                comparisons={k: {field: v[field] for field in ('computable', 'mean_mm', 'upper_mm')}
                             for k, v in comparisons.items()})
