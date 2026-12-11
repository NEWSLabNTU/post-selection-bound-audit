"""I3: test original, candidate and derived history slot order."""
from collections import Counter
from pathlib import Path
import argparse
import json

import numpy as np

from wfledger.history import K, action_key, build_action, load_cache_index, load_window
from wfledger.storage import file_sha, json_new, json_rows_new


def anchor_order(fields):
    coords = fields['obj_trajs_pos'][:, -1, :2]
    valid = fields['obj_trajs_mask'][:, -1].astype(bool)
    distance = np.linalg.norm(coords, axis=-1)
    if not np.isfinite(distance[valid]).all():
        raise ValueError('a valid anchor has nonfinite XY')
    distance[~valid] = 1e10
    return distance, valid


def violations(fields, ids):
    distance, valid = anchor_order(fields)
    active = np.flatnonzero([slot > 0 and ident is not None for slot, ident in enumerate(ids)])
    left, right = np.triu_indices(len(active), 1)
    left, right = active[left], active[right]
    inversions = (distance[left] > distance[right]) | (~valid[left] & valid[right])
    return [(int(a), int(b), float(distance[a]), float(distance[b]), bool(valid[a]), bool(valid[b]))
            for a, b in zip(left[inversions], right[inversions])]


def main():
    cli = argparse.ArgumentParser()
    for arg in ('cache', 'cache-sha', 'out'):
        cli.add_argument('--' + arg, required=True)
    args = cli.parse_args()
    files = load_cache_index(args.cache, args.cache_sha)['windows']
    if len(files) != 4:
        raise ValueError('I3 expects the four existing rehearsal windows')
    destination = Path(args.out)
    destination.mkdir()
    raw = destination / 'I3_VIOLATIONS.jsonl'
    result = []
    with json_rows_new(raw) as emit:
        for row in files:
            window = load_window(args.cache, row)
            if window.occupancy != K:
                raise ValueError('the four bound caches should have a filled 31st slot')
            anchor = dict(wid=window.identity, anchor_us=window.key['anchor_us'])
            before, before_valid = anchor_order(window.s0)
            cand, cand_valid = anchor_order(window.candidates)
            counts = Counter()
            checked = Counter()
            bad_actions = Counter()
            for candidate, dist in enumerate(cand):
                checked['candidate'] += 1
                if dist < before[K] or (bool(cand_valid[candidate]) and not bool(before_valid[K])):
                    counts['candidate'] += 1
                    emit(dict(**anchor, kind='candidate', candidate=int(candidate),
                              candidate_id=window.candidate_ids[candidate],
                              candidate_distance_m=float(dist), candidate_anchor_valid=bool(cand_valid[candidate]),
                              reference_slot=K, reference_distance_m=float(before[K]),
                              reference_anchor_valid=bool(before_valid[K])))
            for action in window.actions:
                data, ids = build_action(window, action)
                kind = action.kind
                checked[kind] += 1
                found = violations(data, ids)
                bad_actions[kind] += bool(found)
                counts[kind] += len(found)
                for left, right, left_d, right_d, left_v, right_v in found:
                    emit(dict(**anchor, kind=kind, action=action_key(window, action),
                              left_slot=left, right_slot=right, left_id=ids[left], right_id=ids[right],
                              left_m=left_d, right_m=right_d, left_valid=left_v, right_valid=right_v))
            result.append(dict(**anchor, checked={k: checked[k] for k in ('S0','candidate','D','R')},
                               slot_pair_or_candidate_violations={k: counts[k] for k in ('S0','candidate','D','R')},
                               violating_actions={k: bad_actions[k] for k in ('S0','D','R')},
                               slot31_m=float(before[K]), slot31_valid=bool(before_valid[K])))
    receipt = dict(cache_sha256=args.cache_sha, rows=result, violations_sha256=file_sha(raw))
    json_new(destination/'I3_SUMMARY.json', receipt)
    print('CL788_I3', json.dumps(receipt, sort_keys=True), flush=True)

if __name__ == '__main__':
    main()
