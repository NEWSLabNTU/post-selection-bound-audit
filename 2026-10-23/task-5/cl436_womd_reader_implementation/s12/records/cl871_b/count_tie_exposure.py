"""CL436 item B: count structural tie exposure in one pinned original ledger."""

import argparse
from collections import Counter
from contextlib import ExitStack
import csv
from dataclasses import dataclass
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import stat
import sys

import numpy as np


@dataclass(frozen=True)
class Ledger:
    root: Path
    index_sha: str
    header_sha: str
    identities_sha: str
    windows: int = 5858
    actions: int = 2505514
    batch_size: int = 128


BASE = Path('/mnt/evo/thsxw/womd_eval/formal_v1')
OUTPUT = Path('/home/thsxw/cl436_womd_reader/cl871_b/attempt_01')
IDENTITIES_SHA = '018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5'
LEDGERS = {
    20261006: Ledger(
        BASE / 'phase_b_r3/ledger_20261006',
        'a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9',
        '54f2277a5b8521217dc2f8d066ecbfa7f2c8d6f6ec33746932b5260d4e841fe1', IDENTITIES_SHA),
    20261007: Ledger(
        BASE / 'phase_b_r3/ledger_20261007',
        'e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb',
        'd1a0bd25ac81db95f7bac65dc919f5a87805a1f3e3580cb7baffa8eafca1f307', IDENTITIES_SHA),
    20261008: Ledger(
        BASE / 'phase_b_s3/ledger_20261008',
        '377c0ffb857496769b7cd9d25ab4eb2c0deb10ac4451ff3859ffc6a93bdfa616',
        'f9878fb40e41ceb8e990df0908bfb97f5c5599b08c2340ed969604a24d98165c', IDENTITIES_SHA),
}
KEYS = {'traj', 'probs', 'top1', 'a_type', 'o_slot', 'i_index',
        'order_traj', 'order_probs', 'order_top1', 'full_s0'}
FIELDS = ('byte_identical_pairs', 'numerically_equal_pairs', 'exposed_pairs')


class InvalidLedger(ValueError):
    pass


def require(condition, code):
    if not condition:
        raise InvalidLedger(code)


def authenticated(root, relative, digest, role):
    """Read and hash one named leaf. Parsing uses those same authenticated bytes."""
    rel = PurePosixPath(relative)
    require(not rel.is_absolute() and rel.parts and rel.as_posix() == relative
            and all(p not in ('.', '..') and ':' not in p and '\\' not in p for p in rel.parts),
            'invalid_input_path')
    path = root.joinpath(*rel.parts)
    if os.name == 'posix':
        # Reject link traversal before opening a leaf on the target host.
        directory = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
        with ExitStack() as stack:
            fd = os.open(path.anchor, directory)
            stack.callback(os.close, fd)
            for part in path.parts[1:-1]:
                fd = os.open(part, directory, dir_fd=fd)
                stack.callback(os.close, fd)
            leaf = os.open(path.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
            with os.fdopen(leaf, 'rb') as stream:
                require(stat.S_ISREG(os.fstat(stream.fileno()).st_mode), 'nonregular_input')
                blob = stream.read()
    else:
        # The Windows branch is used by the on-disk synthetic fixtures.
        require(path.resolve(strict=True) == path and path.is_file(), 'noncanonical_input_path')
        blob = path.read_bytes()
    require(hashlib.sha256(blob).hexdigest() == digest, role + '_sha256')
    return blob


def integer(value):
    require(type(value) is int and value >= 0, 'invalid_nonnegative_integer')
    return value


def window_key(row):
    name = row['scenario_id']
    require(isinstance(name, str) and bool(name), 'window_identity')
    return integer(row['superset_index']), name


def action_grid(identity):
    slots, candidates = identity['slot_ids'], identity['candidate_ids']
    live = [slot for slot in slots if slot is not None]
    k = len(live) - 1
    require(len(slots) == 15 and 0 <= k <= 14
            and slots == live + [None] * (15 - len(live))
            and (not candidates or k == 14)
            and None not in candidates
            and len(set(live + candidates)) == len(live) + len(candidates), 'slot_or_candidate_identity')
    order = list(range(1, k + 1))
    actions = [[0, -1, -1]]
    actions.extend([1, slot, -1] for slot in order)
    actions.extend([2, slot, i] for slot in order for i in range(len(candidates)))
    require(identity['action_ids'] == actions and identity['order_slots'] == order, 'indexed_action_identity')
    return actions, k


def winning_trajectories(traj, probs, top1, rows):
    require(traj.shape == (rows, 6, 30, 2) and probs.shape == (rows, 6) and top1.shape == (rows,),
            'prediction_shape')
    require(traj.dtype.kind == probs.dtype.kind == 'f' and top1.dtype.kind == 'i'
            and np.isfinite(traj).all() and np.isfinite(probs).all(), 'prediction_dtype_or_nonfinite')
    require(np.array_equal(top1, np.argmax(probs, axis=1)), 'top1_not_first_argmax')
    return traj[np.arange(rows), top1]


def numerical_key(trajectory):
    """Canonicalize signed zero. For a single finite float dtype this is exact equality."""
    canonical = trajectory.copy(order='C')
    canonical[canonical == 0] = 0
    return canonical.tobytes()


def pairs(k):
    return k * (k - 1) // 2


def count_window(blob, index, identity):
    actions, order_count = action_grid(identity)
    count = len(actions)
    require(integer(index['actions']) == count + order_count, 'indexed_action_count')
    with np.load(io.BytesIO(blob), allow_pickle=False) as archive:
        require(len(archive.files) == len(KEYS) and set(archive.files) == KEYS, 'shard_fields')
        arrays = {key: archive[key] for key in KEYS}
    action_arrays = [arrays[key] for key in ('a_type', 'o_slot', 'i_index')]
    require(all(a.shape == (count,) and a.dtype.kind == 'i' for a in action_arrays)
            and np.stack(action_arrays, axis=1).tolist() == actions, 'shard_action_identity')
    winners = winning_trajectories(arrays['traj'], arrays['probs'], arrays['top1'], count)
    winning_trajectories(arrays['order_traj'], arrays['order_probs'], arrays['order_top1'], order_count)
    full, native = arrays['full_s0'], arrays['traj'][0]
    require(full.shape == (6, 60, 5) and full.dtype == native.dtype and np.isfinite(full).all()
            and full[:, :30, :2].tobytes() == native.tobytes(), 'native_s0_projection')
    swaps = winners[action_arrays[0] == 2]
    byte_groups = Counter(trajectory.tobytes() for trajectory in swaps)
    numeric_groups = Counter(numerical_key(trajectory) for trajectory in swaps)
    baseline = numerical_key(winners[0])
    return (
        sum(pairs(k) for k in byte_groups.values()),
        sum(pairs(k) for k in numeric_groups.values()),
        sum(pairs(k) for key, k in numeric_groups.items() if key != baseline),
    )


def ledger_rows(seed, ledger, coverage):
    root = ledger.root
    index = json.loads(authenticated(root, 'INDEX.json', ledger.index_sha, 'index'))
    header = json.loads(authenticated(root, 'HEADER.json', ledger.header_sha, 'header'))
    identity = [json.loads(line) for line in authenticated(
        root, 'ACTION_IDENTITIES.jsonl', ledger.identities_sha, 'identities').splitlines()]
    coverage['metadata_digest_checks'] = 3
    require(header['seed'] in (seed, str(seed)) and header['store'] == 'xy30'
            and header['batch_size'] == ledger.batch_size, 'header_seed_store_or_batch')
    keys = [window_key(row) for row in index]
    require(len(keys) == len(identity) == ledger.windows
            and len({k[0] for k in keys}) == len({k[1] for k in keys}) == len(keys)
            and [window_key(row) for row in identity] == keys, 'window_coverage_or_identity')
    require(len({row['file'] for row in index}) == len(index)
            and all(PurePosixPath(row['file']).suffix == '.npz' for row in index), 'indexed_shard_paths')
    require(sum(integer(row['actions']) for row in index) == ledger.actions, 'seed_action_coverage')
    rows = []
    for entry, ident, key in zip(index, identity, keys):
        blob = authenticated(root, entry['file'], entry['sha256'], 'shard')
        coverage['shard_digest_checks'] += 1
        rows.append((seed, key[0], *count_window(blob, entry, ident)))
        coverage['windows_validated'] += 1
        coverage['actions_validated'] += entry['actions']
    return sorted(rows)


def run(seed, ledger, attempt_root):
    """Write administrative state and the successful per-window table in a fresh seed directory."""
    require(attempt_root.resolve(strict=True) == attempt_root and attempt_root.is_dir(), 'output_root')
    out = attempt_root / str(seed)
    out.mkdir()
    receipt = dict(seed=seed, completed=False, exit_code=1, metadata_digest_checks=0,
                   shard_digest_checks=0, windows_validated=0, actions_validated=0,
                   windows_bound=ledger.windows, actions_bound=ledger.actions,
                   index_sha256=ledger.index_sha, header_sha256=ledger.header_sha,
                   identities_sha256=ledger.identities_sha)
    try:
        rows = ledger_rows(seed, ledger, receipt)
        with (out / 'per_window.csv').open('x', encoding='utf-8', newline='') as stream:
            writer = csv.writer(stream)
            writer.writerow(('seed', 'superset_index', *FIELDS))
            writer.writerows(rows)
        totals = {key: sum(row[i] for row in rows) for i, key in enumerate(FIELDS, start=2)}
        totals['exposed_windows'] = sum(row[4] > 0 for row in rows)
        receipt.update(completed=True, exit_code=0)
        return dict(seed=seed, **totals)
    except (InvalidLedger, OSError, ValueError, TypeError, KeyError, EOFError) as error:
        receipt['error'] = str(error) if isinstance(error, InvalidLedger) else type(error).__name__
        raise
    finally:
        with (out / 'receipt.json').open('x', encoding='utf-8') as stream:
            json.dump(receipt, stream, sort_keys=True)
            stream.write('\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seed', type=int, required=True, choices=LEDGERS)
    args = parser.parse_args()
    try:
        require(os.name == 'posix', 'production_entry_requires_posix')
        totals = run(args.seed, LEDGERS[args.seed], OUTPUT)
    except (InvalidLedger, OSError, ValueError, TypeError, KeyError, EOFError) as error:
        print(str(error) if isinstance(error, InvalidLedger) else type(error).__name__, file=sys.stderr)
        return 1
    print(json.dumps(totals, sort_keys=True))
    return 0


if __name__ == '__main__':
    sys.exit(main())
