"""Compare the static formal A0 pins before and after CL799."""

import hashlib
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent
LOG = ROOT.parents[2] / 'cl131_post_seed2_tools/phase_b/ssh_log'
A0_REQUEST = '4bcc4cccdf26d6a36a6aebb04923cfdfad242fd99bb7e71baea6ec3166369c3e'
RECORDS = ROOT / 'records'
STATIC = {'PIN', 'PACKAGE', 'DEV_CONTAINER_METADATA'}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def read(number):
    here = LOG / f'{number:04d}_10.4.42.241'
    meta = json.loads((here / 'meta.json').read_bytes())
    raw = (here / 'stdout.txt').read_bytes()
    require(meta['n'] == number and meta['host'] == '10.4.42.241' and meta['rc'] == 0 and
            meta['request_sha256'] == A0_REQUEST and sha(raw) == meta['stdout_sha256'], 'A0 receipt binding')
    records = {}
    for line in raw.decode().splitlines():
        label, _, payload = line.partition(' ')
        if label in STATIC:
            data = json.loads(payload)
            key = (label, data['path'])
            require(key not in records, 'duplicate A0 input')
            require(label != 'DEV_CONTAINER_METADATA' or data['contents_read'] is False, 'A0 opened the dev container')
            records[key] = data
    require(raw.decode().splitlines()[-1] == 'RESULT {"status": "READBACK_COMPLETE"}' and
            {label for label, _ in records} == STATIC, 'A0 static record coverage')
    return records, meta


def compare(before, after):
    require(before.keys() == after.keys(), 'A0 compared input set differs')
    for key, expected in before.items():
        require(after[key] == expected, 'A0 static record differs')


def negative(before):
    key = next(key for key in before if key[0] == 'PIN')
    changed = dict(before)
    changed[key] = dict(before[key], sha256='0' * 64)
    try:
        compare(before, changed)
    except ValueError as error:
        require(str(error) == 'A0 static record differs', 'A0 negative refused for wrong reason')
        print(f'A0_NEGATIVE observed={str(error)!r} expected="A0 static record differs"')
    else:
        raise ValueError('A0 accepted one altered digest')


if __name__ == '__main__':
    before, left = read(3412)
    if sys.argv[1] == '--selftest':
        compare(before, before)
        negative(before)
        print(f'A0_SELFTEST_PASS records={len(before)}')
    else:
        after, right = read(int(sys.argv[1]))
        compare(before, after)
        negative(before)
        local_before = (RECORDS / 'a0_local_before.json').read_bytes()
        local_after = (RECORDS / 'a0_local_after.json').read_bytes()
        require(local_before == local_after and json.loads(local_after)['status'] == 'CL237 baseline verified',
                'local A0 report differs')
        print('P6_PASS', json.dumps({'records': len(before), 'before_receipt': left['n'], 'after_receipt': right['n'],
                                    'local_report_sha256': sha(local_after)}, sort_keys=True))
