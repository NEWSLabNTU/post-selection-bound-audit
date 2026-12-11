"""Compare the original install response to the already verified local bundle."""

from hashlib import sha256
import json
from pathlib import Path
import tarfile


TASK = Path(__file__).resolve().parents[1]
PACK = TASK / 'records/package_r4_a01'
LOG = TASK.parent / 'cl471_wayformer_training/remote/ssh142_log/0226_10.2.15.142'
ARCHIVE_SHA = 'f964659bc4cb2ce91fcec16e1060edd7de181557df0255a484b7aa5dde02d7a9'
REQUEST_SHA = '5a1f72d2ce7fd5d80a3827b883c3898b8976d167452bb41d4b8288f5b405727f'


def sha(raw):
    return sha256(raw).hexdigest()


def compare(what, observed, expected):
    print(f'{what}: observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise ValueError(what)


def main():
    meta = json.loads((LOG/'meta.json').read_bytes())
    compare('request, host, and exit', (meta['request_sha256'], meta['host'], meta['rc']),
            (REQUEST_SHA, '10.2.15.142', 0))
    raw = (LOG/'stdout.txt').read_bytes()
    compare('remote original stdout SHA', sha(raw), meta['stdout_sha256'])
    observed = {}
    for row in raw.decode('utf-8').splitlines():
        if row.startswith('CL807_MEMBER '):
            m = json.loads(row.split(' ', 1)[1])
            if m['path'] in observed:
                raise ValueError('repeated member')
            observed[m['path']] = (m['sha256'], m['bytes'])
    compare('original SFTP archive', sha((PACK/'cl807.tar.gz').read_bytes()), ARCHIVE_SHA)
    with tarfile.open(PACK/'cl807.tar.gz','r:gz') as bundle:
        members = bundle.getmembers()
        compare('exact 32 paths', sorted(observed), sorted(m.name for m in members))
        for m in members:
            local = bundle.extractfile(m).read()
            compare(m.name, observed[m.name], (sha(local), len(local)))
    print('CL807_SFTP_INSTALL_VERIFIED members=32 archive_bytes=781262', flush=True)


if __name__ == '__main__':
    main()
