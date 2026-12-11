"""Compare the read-only host results with the exact local input scope."""

import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parent.parent
RECORDS = HERE / 'records'
CL722 = T5 / 'cl722_mtr_trial_dispatch'
RECEIPTS = {'142': ('retry', '10.2.15.142'), '243': ('first', '10.4.42.243')}


def get_record(host, marker):
    attempt, address = RECEIPTS[host]
    stdout = RECORDS / f'step1_{host}_{attempt}' / 'ssh_log' / f'0001_{address}' / 'stdout.txt'
    lines = stdout.read_text(encoding='utf-8').splitlines()
    return json.loads(next(line[len(marker) + 1:] for line in lines if line.startswith(marker + ' ')))


def main():
    remote = get_record('142', 'ENTRY_SHA256')
    for name in ('entry', 'entry_v2'):
        root = T5 / 'cl471_wayformer_training' / name
        local = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in root.glob('*.py')}
        missing = sorted(set(remote) - set(local))
        extra = sorted(set(local) - set(remote))
        different = {key: {'142': remote[key], 'local': local[key]}
                     for key in sorted(local.keys() & remote.keys()) if local[key] != remote[key]}
        print('TEMPLATE_COMPARE', json.dumps({'template': name, 'expected_remote_count': len(remote),
              'observed_local_count': len(local), 'missing_locally': missing, 'extra_locally': extra,
              'expected_identical': True, 'observed_identical': local == remote, 'digest_differences': different},
              sort_keys=True))

    report = CL722 / 'records/supp07_20261201/build_readback_r2.sh'
    batch_one = re.search(r"^    batch1 = Path\('([^']+)'\)$", report.read_text(encoding='utf-8'), re.MULTILINE)
    if not batch_one:
        raise ValueError('Earlier CL722 batch 0001 source line is missing')
    current = get_record('243', 'SOURCE_PRODUCTS')
    expected = {f'train-s02-batch-{index:04d}' for index in range(1, 21)}
    allowed = Path(current['path']).parent.as_posix()
    print('NUPLAN_243_SCOPE', json.dumps({'allowed_root': allowed, 'expected_batches': len(expected),
          'observed_batches': current['certified'], 'missing_batches': sorted(expected.difference(current['labels'])),
          'earlier_batch_0001_root': batch_one[1], 'expected_batch_0001_inside_allowed_root': True,
          'observed_batch_0001_inside_allowed_root': batch_one[1].startswith(allowed + '/')}, sort_keys=True))

    gates = {pattern: sorted(p.name for p in CL722.glob(pattern)) for pattern in
             ('GATE_CL722_SUPP08_09*', 'GATE*SUPP08*', 'GATE*RELAY*')}
    print('LOCAL_CL722_GATE_CANDIDATES', json.dumps(gates, sort_keys=True))


if __name__ == '__main__':
    main()
