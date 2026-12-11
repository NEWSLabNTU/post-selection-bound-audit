"""Check exact CL799 sample identities against both frozen A4 manifests."""

import hashlib
import json
from pathlib import Path
import sys


BASE = Path('/home/thsxw/cl417_exposure')
DEST = BASE / 'cl799_train_20261130_01'
ARMS = {
    'X': ('mx_r3', 'cl417-mx-s20261007-v3', 'a93dde243a8a4fddbdc3ff9f5bb9387b',
          '2d2390111e51a1c156f5025b61071c89cef3748d1fa55e7c54b6b66e8adea9cd',
          'db89a81c1150a1dcfba4894dd2e9089b0312ca3a5faeae90fda3b9ad1bc1edb9', 529498),
    'Y': ('my_r3', 'cl417-my-s20261007-v3', '7c6db4d36cb24edea677b09ab14d1b18',
          '13ebe8d65664a25d30fea01a75c70d24b6175bdafa90ab8820d4852e31cfd03b',
          '27d145bb73e1d8cb1f1535c0e0ca630185752654f62a7c0ad1fd71293bb7c4f9', 526206),
}
KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def emit(label, value):
    print(label, json.dumps(value, sort_keys=True, ensure_ascii=False), flush=True)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def sample_key(row):
    key = tuple(row[k] for k in KEYS)
    require(all(isinstance(s, str) and s for s in key), 'incomplete frozen sample identity')
    return key


def classify(windows, memberships):
    counts = {'X': 0, 'Y': 0}
    for row in windows:
        block = row['block']
        require(block in counts, 'unexpected positive-control block')
        key = sample_key(row)
        other = 'Y' if block == 'X' else 'X'
        actual = {'X': key in memberships['X'], 'Y': key in memberships['Y']}
        expected = {block: False, other: True}
        if actual != expected:
            emit('P2_MEMBERSHIP_DIFFERS', {'window': row['window_id'], 'block': block, 'observed': actual, 'expected': expected})
            raise ValueError('frozen sample membership differs')
        counts[block] += 1
    return counts


def mutated_block_control(windows, memberships):
    row = next(w for w in windows if w['block'] == 'Y')
    edited = dict(row, block='X')
    try:
        classify([edited], memberships)
    except ValueError as error:
        require(str(error) == 'frozen sample membership differs', 'P2 refusal reason differs')
        emit('P2_NEGATIVE', {'field': 'block', 'window': row['window_id'], 'observed': str(error),
                             'expected': 'frozen sample membership differs'})
    else:
        raise ValueError('P2 accepted a wrong block')


def read_arm(arm, wanted):
    rel, run, native, record_digest, manifest_digest, expected_count = ARMS[arm]
    path = BASE / rel / 'runtime' / run / 'runs' / native / 'run_record.json'
    require(path.resolve(strict=True) == path, f'{arm} run record path changed')
    raw = path.read_bytes()
    require(sha(raw) == record_digest, f'{arm} A4 run record digest changed')
    record = json.loads(raw)
    require(record['run_identity'] == run, f'{arm} run identity changed')
    descriptor = record['values']['frozen_h_manifest']
    manifest = Path(descriptor['path'])
    require(manifest.is_absolute() and manifest.resolve(strict=True) == manifest and
            descriptor['sha256'] == manifest_digest, f'{arm} A4 manifest binding changed')
    observed = hashlib.sha256()
    accepted = set()
    count = 0
    with manifest.open('rb') as source:
        for line in source:
            observed.update(line)
            require(line.endswith(b'\n'), f'{arm} partial membership row')
            data = json.loads(line)
            key = sample_key(data)
            if key in wanted:
                require(key not in accepted, f'{arm} duplicate selected sample identity')
                accepted.add(key)
            count += 1
    got = observed.hexdigest()
    emit('FROZEN_MEMBERSHIP', {'arm': arm, 'native_run': native, 'path': manifest.as_posix(),
                               'observed_sha256': got, 'expected_sha256': manifest_digest,
                               'observed_count': count, 'expected_count': expected_count, 'selected_hits': len(accepted)})
    require((got, count) == (manifest_digest, expected_count), f'{arm} frozen membership differs')
    return accepted


def main(selection_pin):
    require(DEST.resolve(strict=True) == DEST and all(not (DEST / name).is_symlink()
            for name in ('WINDOWS.jsonl', 'selection.pass.json', 'membership.pass.json')), 'CL799 stage path binding')
    proof = (DEST / 'selection.pass.json').read_bytes()
    require(sha(proof) == selection_pin, 'selection receipt digest differs in transit')
    selection = json.loads(proof)
    raw = (DEST / 'WINDOWS.jsonl').read_bytes()
    require(selection['status'] == 'P1_PASS' and sha(raw) == selection['sha256']['WINDOWS.jsonl'],
            'selection window binding differs')
    windows = [json.loads(line) for line in raw.splitlines()]
    wanted = {sample_key(w) for w in windows}
    ids = [row['window_id'] for row in windows]
    require(len(wanted) == len(windows) == len(set(ids)) and ids == sorted(ids, key=lambda s: s.encode()),
            'duplicate or misordered window/sample keys')
    memberships = {arm: read_arm(arm, wanted) for arm in ARMS}
    counts = classify(windows, memberships)
    expected = {block: summary['eligible_windows'] for block, summary in selection['coverage'].items()}
    emit('P2_COUNTS', {'observed': counts, 'expected': expected})
    require(counts == expected, 'P2 coverage differs from selection')
    mutated_block_control(windows, memberships)
    result = {'status': 'P2_PASS', 'counts': counts, 'selection_sha256': selection_pin, 'windows_sha256': sha(raw),
              'arm_manifest_sha256': {arm: data[4] for arm, data in ARMS.items()}}
    with (DEST / 'membership.pass.json').open('x', encoding='utf-8') as output:
        json.dump(result, output, sort_keys=True)
        output.write('\n')
    emit('P2_PASS', result)


def selftest():
    rows = [dict(root_id='synthetic_train', artifact_sha256='0' * 64, h5_name='0.h5', record_key=f'w_{b}',
                 window_id=f'win_{b}', block=b) for b in ('X', 'Y')]
    members = {'X': {sample_key(rows[1])}, 'Y': {sample_key(rows[0])}}
    counts = classify(rows, members)
    emit('P2_SYNTHETIC_POSITIVE', {'observed': counts, 'expected': {'X': 1, 'Y': 1}})
    require(counts == {'X': 1, 'Y': 1}, 'wrong P2 fixture counts')
    mutated_block_control(rows, members)
    print('P2_SELFTEST_PASS', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == '--selftest':
        selftest()
    else:
        main(sys.argv[1])
