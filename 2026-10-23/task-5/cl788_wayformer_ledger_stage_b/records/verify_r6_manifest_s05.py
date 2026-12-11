"""Verify every file in the exact CL788 Supplement 05 scope-only r6 manifest."""

from hashlib import sha256
from pathlib import Path


TASK = Path(__file__).resolve().parents[1]
MANIFEST = TASK / 'SHA256SUMS_CL788_CODE_r6.txt'
MANIFEST_SHA = '34551f9eec3174c182845e417817951e713e6173e904177e01411bc87ce1af4a'


def main():
    manifest = MANIFEST.read_bytes()
    observed = sha256(manifest).hexdigest()
    print(f'manifest SHA-256 observed={observed} expected={MANIFEST_SHA}')
    if observed != MANIFEST_SHA:
        raise ValueError('r6 manifest bytes differ')

    rows = [tuple(line.split('  ', 1)) for line in manifest.decode('utf-8').splitlines()]
    if len(rows) != 49 or len({name for _, name in rows}) != 49:
        raise ValueError('expected 49 distinct manifest paths')

    for expected, name in rows:
        observed = sha256((TASK.parent / name).read_bytes()).hexdigest()
        print(f'{name} observed={observed} expected={expected}')
        if observed != expected:
            raise ValueError(f'member differs: {name}')
    print('R6_MANIFEST_PASS files=49')


if __name__ == '__main__':
    main()
