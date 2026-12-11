"""On-host administrative readback for Amendment 02 in a released stand-in A."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path

from womdr.arms import ARMS
from womdr.common import SEEDS, SUPPRESS_AT, Stop, ids_digest
from womdr.endpoints import PAIRS, check_cell, check_seed
from womdr.joint_main import Products

FIXED_PREFIX = ('scenario_id', 'compact_ordinal', 'fold', 'replaceable', 'S0_ADE_mm',
                'C_train_minus_S0_mm', 'C_eval_minus_S0_mm')


def require(value, category):
    if not value:
        raise ValueError(category)


def end_observation(path, seed, passed):
    result = []
    for line in path.read_text(encoding='utf-8').splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if isinstance(row, dict) and 'arm_core_end_rss_gib' in row:
            result.append(row)
    require(len(result) == 1, 'end_observation_count')
    row = result[0]
    require(set(row) == {'seed', 'arm_core_end_rss_gib', 'endpoint_observer'} and
            row['seed'] == seed and row['endpoint_observer'] is passed, 'end_observation_identity')
    value = row['arm_core_end_rss_gib']
    require(type(value) in (float, int) and math.isfinite(value) and 0 < value <= 12.0,
            'end_observation_unavailable_or_outside_limit')
    return row


def check(root, capture):
    require((root / 'joint/DONE').is_file() and not (root / 'run/STOP.json').exists(), 'run_completion')
    products = Products(str(root))
    rosters = {s: products.json(s, 'FINAL_IDS.json') for s in SEEDS}
    final = rosters[SEEDS[0]]['ids']
    ordered = ids_digest(final)
    n = len(final)
    require(n > 0 and len(set(final)) == n and all(
        rosters[s]['ids'] == final and rosters[s]['ordered_ids_sha256'] == ordered
        and rosters[s]['fold_sha256'] == rosters[SEEDS[0]]['fold_sha256'] for s in SEEDS), 'roster_identity')
    docs, passing, rss = {}, [], []
    header = [*FIXED_PREFIX, *(f"{arm.replace('|', '_')}_{end}_mm" for arm in ARMS for end in ('total', 'increment')),
              'S_F0_action_row']
    for s in SEEDS:
        inp = products.json(s, 'INPUT_STATUS.json')
        passed = inp['gate_pass']
        require(inp['state'] == 'complete' and inp['n'] == n and type(passed) is bool, 'seed_state')
        if passed:
            passing.append(s)
        docs[s] = products.json(s, 'ENDPOINT_AGGREGATES.json')
        check_seed(docs[s], n, passed)
        arm = products.raw(s, products.rel(s, 'ARM_GAINS.csv')).decode('utf-8')
        rows = csv.DictReader(io.StringIO(arm, newline=''))
        require(rows.fieldnames == header, 'arm_header')
        require([row['scenario_id'] for row in rows] == final, 'arm_roster')
        rss.append(end_observation(capture / f'{s}.out', s, passed))
    path = 'joint/ENDPOINT_AGGREGATES.json'
    pins = [line.split() for line in (root / 'joint/SHA256SUMS.txt').read_text(encoding='utf-8').splitlines()]
    raw = (root / path).read_bytes()
    require([h for h, name in pins if name == path] == [hashlib.sha256(raw).hexdigest()], 'joint_manifest')
    joint = json.loads(raw)
    require(isinstance(joint, dict) and joint.keys() == (set(PAIRS) if len(passing) >= 2 else set()), 'joint_scope')
    for name, cell in joint.items():
        check_cell(cell, se=False, support=n)
        if n > SUPPRESS_AT:
            require(cell['point'] == math.fsum(docs[s][name]['point'] for s in passing) / len(passing),
                    'joint_paired_mean')
    require(bool(passing), 'passing_seed_observer_coverage_missing')
    return {'status': 'pass', 'final_scenes': n, 'passing_seeds': len(passing),
            'pooled_rows': len(joint), 'arm_core_end': rss}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('run', type=Path)
    p.add_argument('captures', type=Path)
    args = p.parse_args()
    try:
        print(json.dumps(check(args.run, args.captures), sort_keys=True, allow_nan=False))
    except (OSError, KeyError, Stop, TypeError, ValueError) as e:
        label = e.args[0] if isinstance(e, ValueError) and e.args and str(e.args[0]).isidentifier() else type(e).__name__
        print(json.dumps({'status': 'refused', 'category': label}, sort_keys=True))
        raise SystemExit(1)
