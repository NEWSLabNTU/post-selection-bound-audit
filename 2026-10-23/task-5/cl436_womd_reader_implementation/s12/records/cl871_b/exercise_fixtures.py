"""Exercise the real item B pipeline against synthetic, on-disk ledger fixtures."""

import csv
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

from count_tie_exposure import FIELDS, InvalidLedger, Ledger, run


HERE = Path(__file__).resolve().parent
CASES = {
    'identical': (1, 1, 1),
    'signed_zero': (0, 1, 1),
    'equal_to_s0': (1, 1, 0),
    'one_bit': (0, 0, 0),
    'concentrated_three': (3, 3, 3),
    'no_swaps': (0, 0, 0),
}
SEED_CASES = {
    20261006: ('identical', 'signed_zero', 'equal_to_s0', 'one_bit', 'concentrated_three'),
    20261007: ('concentrated_three', 'equal_to_s0'),
    20261008: ('one_bit', 'no_swaps'),
}
TOTALS = {20261006: (5, 6, 5, 3), 20261007: (4, 4, 3, 1), 20261008: (0, 0, 0, 0)}
INDICES = (3, 7, 10, 101, 103)


def compare(label, observed, expected):
    print(json.dumps(dict(label=label, observed=observed, expected=expected), sort_keys=True), flush=True)
    if observed != expected:
        raise AssertionError(label)


def checked_write(path, data):
    with path.open('xb') as stream:
        stream.write(data)
    return hashlib.sha256(data).hexdigest()


def write_json(path, value):
    return checked_write(path, json.dumps(value, sort_keys=True).encode())


def make_shard(path, name, mutation):
    k = 0 if name == 'no_swaps' else 14
    candidates = [] if k == 0 else ['candidate']
    slots = [f'slot-{i}' for i in range(k + 1)] + [None] * (14 - k)
    order = list(range(1, k + 1))
    actions = [[0, -1, -1]] + [[1, o, -1] for o in order] + [[2, o, 0] for o in order]
    count = len(actions)
    traj = np.zeros((count, 6, 30, 2), dtype=np.float32)
    for i in range(count):
        traj[i, :, :, :] = 100 + i
    probs = np.tile(np.array([0, .5, .5, 0, 0, 0], dtype=np.float32), (count, 1))
    top1 = np.full(count, 1, dtype=np.int8)
    order_traj = np.full((k, 6, 30, 2), -50, dtype=traj.dtype)
    full = np.zeros((6, 60, 5), dtype=traj.dtype)
    full[:, :30, :2] = traj[0]
    if k:
        a, b, c = k + 1, k + 2, k + 3
        traj[a, 1].fill(1)
        traj[b, 1] = traj[a, 1]
        # Deliberately equal excluded rows. Extra modes cannot contribute either.
        traj[1:k+1, 1] = traj[a, 1]
        traj[1:, 0] = traj[a, 1]
        order_traj[:, 1] = traj[a, 1]
        if name == 'signed_zero':
            traj[a, 1, 0, 0] = 0.0
            traj[b, 1, 0, 0] = -0.0
        elif name == 'equal_to_s0':
            traj[a:b+1, 1] = traj[0, 1]
        elif name == 'one_bit':
            traj[b, 1, -1, -1] = np.nextafter(np.float32(1), np.float32(2))
            compare('finite one-bit coordinate fixture', [
                bool(np.isfinite(traj[b, 1, -1, -1])),
                int(traj[a, 1, -1, -1].view(np.uint32) ^ traj[b, 1, -1, -1].view(np.uint32)),
            ], [True, 1])
        elif name == 'concentrated_three':
            traj[c, 1] = traj[a, 1]
        if mutation == 'top1':
            top1[a] = 2  # Another maximum, but not the first.
        elif mutation == 'duplicate_action':
            actions[b] = actions[a]
    a_type, o_slot, i_index = np.asarray(actions, dtype=np.int16).T
    with path.open('xb') as stream:
        np.savez(stream, traj=traj, probs=probs, top1=top1, a_type=a_type, o_slot=o_slot, i_index=i_index,
                 order_traj=order_traj, order_probs=probs[1:k+1], order_top1=top1[1:k+1], full_s0=full)
    return slots, candidates, actions, order


def make_ledger(root, seed, cases, mutation=None):
    root.mkdir()
    index, identities = [], []
    for n, name in enumerate(cases):
        key = dict(superset_index=INDICES[n], scenario_id=f'synthetic-{n}')
        path = root / f'fixture_{n}.npz'
        slots, candidates, actions, order = make_shard(path, name, mutation)
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if mutation == 'shard_digest':
            digest = ('0' if digest[0] != '0' else '1') + digest[1:]
        index.append(dict(key, file=path.name, sha256=digest, actions=len(actions) + len(order)))
        identities.append(dict(key, slot_ids=slots, candidate_ids=candidates, action_ids=actions, order_slots=order))
    index_sha = write_json(root / 'INDEX.json', index)
    header_sha = write_json(root / 'HEADER.json', dict(seed=seed, store='xy30', batch_size=128))
    identities_sha = checked_write(root / 'ACTION_IDENTITIES.jsonl', b''.join(
        json.dumps(row, sort_keys=True).encode() + b'\n' for row in identities))
    if mutation == 'index_digest':
        index_sha = ('0' if index_sha[0] != '0' else '1') + index_sha[1:]
    return Ledger(root, index_sha, header_sha, identities_sha, len(index), sum(row['actions'] for row in index))


def main():
    fixture = HERE / 'synthetic_fixture_evidence'
    fixture.mkdir()
    output = fixture / 'valid_results'
    output.mkdir()
    for seed, cases in SEED_CASES.items():
        ledger = make_ledger(fixture / f'ledger_{seed}', seed, cases)
        got = run(seed, ledger, output)
        compare(f'seed {seed} totals', [got[key] for key in (*FIELDS, 'exposed_windows')], list(TOTALS[seed]))
        out = output / str(seed)
        with (out / 'per_window.csv').open(encoding='utf-8', newline='') as stream:
            reader = csv.DictReader(stream)
            compare(f'{seed} row schema', reader.fieldnames, ['seed', 'superset_index', *FIELDS])
            rows = list(reader)
        compare(f'{seed} per-window results', [[int(row[key]) for key in ('seed', 'superset_index', *FIELDS)] for row in rows],
                [[seed, INDICES[i], *CASES[name]] for i, name in enumerate(cases)])
        compare(f'{seed} indicator roll-up', sum(int(row['exposed_pairs']) > 0 for row in rows), got['exposed_windows'])
        receipt = json.loads((out / 'receipt.json').read_bytes())
        compare(f'{seed} completion coverage', [receipt[k] for k in ('completed', 'exit_code', 'windows_validated',
                                                                      'shard_digest_checks', 'actions_validated')],
                [True, 0, ledger.windows, ledger.windows, ledger.actions])
    for mutation, reason in [('top1', 'top1_not_first_argmax'), ('shard_digest', 'shard_sha256'),
                             ('index_digest', 'index_sha256'), ('duplicate_action', 'indexed_action_identity')]:
        out = fixture / (mutation + '_result')
        out.mkdir()
        seed = 20261006
        ledger = make_ledger(fixture / (mutation + '_ledger'), seed, ('identical',), mutation)
        result = None
        try:
            run(seed, ledger, out)
        except InvalidLedger as exc:
            result = str(exc)
        compare(f'{mutation} refuses', result, reason)
        receipt = json.loads((out / str(seed) / 'receipt.json').read_bytes())
        compare(f'{mutation} failure state',
                [receipt['completed'], receipt['exit_code'], receipt['windows_validated'],
                 (out / str(seed) / 'per_window.csv').exists()], [False, 1, 0, False])
    print('FIXTURE PASS', flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
