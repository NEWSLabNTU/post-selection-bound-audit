"""Read back saved dev donors and matching identities against frozen rules."""

import csv
import json
import sys
from pathlib import Path

import numpy as np

from handoff import digest, load


def main(root):
    sys.path.insert(0, str(root.parent / 'cl449_v5_frozen/frozen/cl259'))
    from cl259_core import first_donor

    receipts = json.loads((root / 'input/receipts.json').read_bytes())
    first = next(iter(receipts))
    binding = json.loads((root / f'input/binding_{first}.json').read_bytes())['inputs']
    path = Path(binding['features_dir']) / 'eval_windows.csv'
    data = path.read_bytes()
    if digest(data) != binding['features_files']['eval_windows.csv']:
        raise ValueError('saved allocation source digest differs')
    rows = list(csv.DictReader(data.decode('utf-8').splitlines()))
    keys = [row['window_id'] for row in rows]
    labels = [(row['city_stratum'], row['vehicle_day']) for row in rows]
    day_ids = {name: i for i, name in enumerate(dict.fromkeys(labels))}
    days = [day_ids[label] for label in labels]
    speed = np.array([float(row['ego_speed_t0_mps']) for row in rows])
    replaceable = np.array([row['replaceable'] == '1' for row in rows])
    groups = {}
    for i, row in enumerate(rows):
        groups.setdefault(row['recording_id'], []).append(i)
    results = {}
    for system, receipt in receipts.items():
        arrays, _, _ = load((root / f'input/handoff_{system}.bin').read_bytes(), receipt['handoff_sha256'])
        tiers = np.searchsorted(arrays['cmed.p3_cuts'], speed, side='right')
        full = first_donor(tiers, days, speed, keys, replaceable & np.isfinite(speed))
        with np.load(root / f'private/system_{system}.npz', allow_pickle=False) as package:
            actions = json.loads(package['metadata'].tobytes())['actions']
            mapping = package[actions['M2']['mapping']['array']]
            g = np.flatnonzero(mapping >= 0)
            if (not replaceable[g].all() or not replaceable[mapping[g]].all()
                    or not np.array_equal(tiers[g], tiers[mapping[g]]) or any(days[i] == days[mapping[i]] for i in g)):
                raise ValueError('saved donor pair has an ineligible identity')
            observed_equal = int((mapping == full).sum())
            if observed_equal != len(keys):
                raise ValueError('saved donor map differs from frozen full-admissible result')

            scores = package[actions['P_diff']['array']]
            matches = 0
            for name, arm in (('W_N6', 'N6'), ('W_S', 'S')):
                acted = package[actions[arm]['acted']['array']]
                mask = np.isfinite(package[actions[arm]['score']['array']]) & np.isfinite(scores) & replaceable
                expected_pool = np.flatnonzero(mask)
                if not np.array_equal(package[actions[name]['pool']['array']], expected_pool):
                    raise ValueError('saved W candidate pool differs')
                for group, indices in [(None, range(len(rows))), *groups.items()]:
                    ranks = sorted((i for i in indices if mask[i]), key=lambda i: (-scores[i], keys[i].encode('utf-8')))
                    want = int(acted[list(indices)].sum())
                    missed = max(0, want - len(ranks))
                    observed = actions[name]['system'] if group is None else actions[name]['recordings'][group]
                    selected = observed['selected']
                    got = None if selected is None else package[selected['array']].tolist()
                    if (observed['requested'], observed['available'], observed['shortfall'], got) != (
                        want, len(ranks), missed, None if missed else ranks[:want],
                    ):
                        raise ValueError('saved W quota, shortage or selection differs')
                    matches += 1
            results[system] = {'donor_original_indices_matching': observed_equal, 'expected_donor_indices': len(keys),
                               'matching_decisions_checked': matches, 'expected_matching_decisions': 2 * (1 + len(groups))}
    print(json.dumps(results, sort_keys=True))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
