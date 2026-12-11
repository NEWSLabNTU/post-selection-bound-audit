"""Reconcile the controller and seed administrative records from a saved observation."""
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[4]
sys.path.insert(0, str(HERE.parent))
from count_tie_exposure import FIELDS, LEDGERS

PIN = '8b3354a40875589c37403d31f643de54a295f5ad3feb5b53d26cd48ab4d0c936'
OBS_PIN = '95c4a1bbe840781fb2e929aa598f6dc44696fd053058db23003d7b0b3c9782dc'


def compare(label, actual, expected):
    print(json.dumps(dict(check=label, observed=actual, expected=expected), sort_keys=True))
    if actual != expected:
        raise ValueError(label)


def sha(blob):
    return hashlib.sha256(blob).hexdigest()


def main():
    compare('reviewed counter pin', sha((HERE.parent / 'count_tie_exposure.py').read_bytes()), PIN)
    number = int(sys.argv[1])
    log = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log' / f'{number:04d}_10.4.42.241'
    meta = json.loads((log / 'meta.json').read_bytes())
    raw = (log / 'stdout.txt').read_bytes()
    error = (log / 'stderr.txt').read_bytes()
    compare('wrapper number, host, rc', [meta['n'], meta['host'], meta['rc']], [number, '10.4.42.241', 0])
    compare('observation payload pin', meta['request_sha256'], OBS_PIN)
    compare('wrapper stdout sha', sha(raw), meta['stdout_sha256'])
    compare('wrapper empty stderr', [len(error), sha(error)], [0, meta['stderr_sha256']])
    rows = [line.removeprefix('B_OBSERVATION ') for line in raw.decode().splitlines()
            if line.startswith('B_OBSERVATION ')]
    compare('unique observation', len(rows), 1)
    result = json.loads(rows[0])
    compare('launch identity', [result['attempt'], result['pid']], ['attempt_01', 3134864])
    compare('controller exit and silence', [result['controller_exit'], result['controller_stdout'],
                                           result['controller_stderr']], ['0\n', '', ''])
    compare('seed roster', sorted(result['seeds']), [str(seed) for seed in LEDGERS])
    totals = []
    for seed, ledger in LEDGERS.items():
        entry = result['seeds'][str(seed)]
        compare(f'{seed} seed exit and stderr', [entry['started'], entry['exit_text'], entry['stderr']],
                [True, '0\n', ''])
        receipt = json.loads(entry['receipt'])
        expected_receipt = dict(seed=seed, completed=True, exit_code=0, metadata_digest_checks=3,
                                shard_digest_checks=ledger.windows, windows_validated=ledger.windows,
                                actions_validated=ledger.actions, windows_bound=ledger.windows,
                                actions_bound=ledger.actions, index_sha256=ledger.index_sha,
                                header_sha256=ledger.header_sha, identities_sha256=ledger.identities_sha)
        compare(f'{seed} admin receipt', receipt, expected_receipt)
        total = json.loads(entry['stdout'])
        compare(f'{seed} exact totals schema', sorted(total), sorted(('seed', *FIELDS, 'exposed_windows')))
        compare(f'{seed} totals identity', total['seed'], seed)
        compare(f'{seed} nonnegative integer totals',
                all(type(total[field]) is int and total[field] >= 0 for field in (*FIELDS, 'exposed_windows')), True)
        compare(f'{seed} pair ordering and distinct window bound',
                total['byte_identical_pairs'] <= total['numerically_equal_pairs']
                and total['exposed_pairs'] <= total['numerically_equal_pairs']
                and total['exposed_windows'] <= min(total['exposed_pairs'], ledger.windows)
                and (total['exposed_windows'] == 0) == (total['exposed_pairs'] == 0), True)
        totals.append(total)
    print('VERIFIED_AGGREGATES ' + json.dumps(totals, sort_keys=True))


if __name__ == '__main__':
    try:
        main()
    except (KeyError, OSError, TypeError, ValueError) as error:
        print(f'FAIL {error}', file=sys.stderr)
        sys.exit(1)
