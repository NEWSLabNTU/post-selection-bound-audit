"""Compare the frozen disk guard and required prediction payload against the 142 probe."""

from hashlib import sha256
import json
from pathlib import Path
import re


TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
RAW = T5 / 'cl471_wayformer_training/remote/ssh142_log/0224_10.2.15.142'
COUNTS = T5 / 'cl788_wayformer_ledger_stage_b/records/s05_full_01/WINDOW_COUNTS.json'
COMPLETE = (T5 / 'cl788_wayformer_ledger_stage_b/records/s20261006_formal_first_readback'
            / 'formal_complete.json')
GUARD = 10**12
SEEDS, SEARCH_SHARES, RETEST_SHARES = 3, 8, 2
SEARCH_BYTES = 6 * 30 * 2 * 4 + 6 * 4 + 2
RETEST_BYTES = 6 * 60 * 5 * 4 + 6 * 4 + 2


def check(what, observed, expected):
    print(f'{what}: observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise ValueError(what)


def verified(path, expected):
    raw = path.read_bytes()
    check(str(path.relative_to(T5)) + ' SHA-256', sha256(raw).hexdigest(), expected)
    return raw


def main():
    meta = json.loads(verified(RAW / 'meta.json',
                              'e7fa7fb12e78ad7a47c6bdf7c135152e7d5e9ab3513a33afbeb7aacb70b8f726'))
    check('wrapper host, status and request', (meta['host'], meta['rc'], meta['request_sha256']),
          ('10.2.15.142', 0, '1b5eb297ba06ad2d868509d7154ea6e71a59fe9d54d273bfeaeb022fac94b3a1'))
    observed = verified(RAW / 'stdout.txt', meta['stdout_sha256']).decode('utf-8').splitlines()
    mounts = {}
    for mount in ('/home', '/tmp3'):
        line, = [line for line in observed if re.search(r'\s' + mount + '$', line)]
        mounts[mount] = int(line.split()[3])
    clock, = [json.loads(line.partition(' ')[2]) for line in observed if line.startswith('CL807_CLOCK ')]
    rows = json.loads(verified(COUNTS, 'e9fc17a52382ae170ced4d4b0923c1ee83a06ba627e130b4ea6fa4f4d14a856f'))
    formal = json.loads(verified(COMPLETE, '8897c29c25f65c56a68738b93ce7ed019e4a31204dc30271bf2cc2613033267a'))
    check('counted and formally recorded windows', (len(rows), len({row['window_id'] for row in rows})),
          (formal['windows'], formal['windows']))
    check('one replacement per occupied slot and outside candidate',
          sum(row['L'] * row['n_occ'] != row['replacements'] for row in rows), 0)
    draws = sum(row['replacements'] for row in rows)
    actions = sum(row['native'] + row['deletions'] + row['replacements'] for row in rows)
    check('actions summed from rows and formal COMPLETE', actions, formal['actions'])
    # Single-format payload if every registered R/S batch were eligible for sharing.
    shared = SEEDS * (SEARCH_SHARES * draws * SEARCH_BYTES + RETEST_SHARES * actions * RETEST_BYTES)
    two_version_rows = 2 * SEEDS * (SEARCH_SHARES * draws + RETEST_SHARES * actions)
    check('current /home meets inherited storage floor', mounts['/home'] >= GUARD, False)
    print('CL807_STORAGE', json.dumps(dict(observed_at=clock, home_available_bytes=mounts['/home'],
          tmp3_available_bytes=mounts['/tmp3'], guard_bytes=GUARD, windows=len(rows),
          draws_per_search_share=draws, actions_per_n2_share=actions, total_logical_rows=two_version_rows,
          prediction_array_bytes_if_all_rs_shared=shared, prediction_array_bytes_without_sharing=2 * shared),
          sort_keys=True), flush=True)
    print('CL807_STORAGE_PRECONDITION_STOP', flush=True)


if __name__ == '__main__':
    main()
