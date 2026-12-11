"""Validate Supplement 04 provenance and assemble exact read-only and apply requests."""

import hashlib
import json
import re
from pathlib import Path

from supp05_cleanup_241 import NAME, SIZE, TARGETS


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / 'cl250_womd_eval_ledger_forward/phase_b/ssh_log'
OUT = HERE / 'records/supp05_20261129'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read_output(n, expected):
    folder = RAW / f'{n:04d}_10.4.42.241'
    meta = json.loads((folder / 'meta.json').read_bytes())
    out = (folder / 'stdout.txt').read_bytes()
    if (meta['host'], meta['n'], meta['rc'], meta['stdout_sha256'], sha(out)) != ('10.4.42.241', n, 0, expected, expected):
        raise ValueError(f'Prior 241 receipt {n} integrity differs')
    return out.decode('utf-8')


def main():
    snapshot = read_output(180, '4ef4866ffa717b62aef6725dadfed132e5f8bf98eff72da507a0152b3b3a2276')
    scripts = {169: '590fc28f6d6f5e0a35409a3b21611c6611604fd787a1fc470539cc0e3b930661',
               172: 'cef067970c65f583fdc7158bc5b78592d72e09dd5199bb6aa89e20fdd4dda6b6'}
    for folder, mount, mtime, _remove_dir, receipt in TARGETS:
        path = str(folder / NAME)
        match = re.search(r'^SUPP04_241_RANDOM_WRITE (\{[^\r\n]+\})\r?$', read_output(receipt, scripts[receipt]), re.M)
        write = json.loads(match[1])
        stamp = mtime.replace('T', ' ').replace('+08:00', ' +0800')
        stat_line = f'SUPP04_SYNTHETIC_PROGRESS {path} {SIZE} {stamp}'
        if (write['file'], write['mount'], write['bytes']) != (path, mount, SIZE) or stat_line not in snapshot.splitlines():
            raise ValueError(f'Prior creation or metadata receipt differs for {path}')
        print('SUPP05_CREATION_BOUND', receipt, stat_line)
    source = (HERE / 'supp05_cleanup_241.py').read_bytes()
    if b'\r' in source or not source.endswith(b'\n'):
        raise ValueError('Cleanup source needs single LF lines for exact embedding')
    print('SUPP05_CLEANUP_SOURCE_SHA256', sha(source))
    OUT.mkdir(exist_ok=True)
    for mode in ('audit', 'apply'):
        q = OUT / f'cleanup_{mode}_241.sh'
        start = f"set -euo pipefail\nnvidia-smi -L\ndate -Ins\n/usr/bin/python3 -I -S -B - {mode} <<'CL722_SUPP05_PY'\n"
        request = start.encode('ascii') + source + b'CL722_SUPP05_PY\ndate -Ins\n'
        with q.open('xb') as stream:
            stream.write(request)
        print('SUPP05_MODE_REQUEST_SHA256', mode, q, sha(request))


if __name__ == '__main__':
    main()
