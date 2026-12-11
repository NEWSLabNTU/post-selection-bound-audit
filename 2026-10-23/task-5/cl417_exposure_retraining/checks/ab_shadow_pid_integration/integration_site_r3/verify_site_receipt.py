"""Validate the saved #2865 evidence without requesting another connection."""

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
LOG = ROOT / 'cl131_post_seed2_tools/phase_b/ssh_log/2865_10.4.42.241'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def require(item, observed, expected):
    print(json.dumps({'item': item, 'observed': observed, 'expected': expected}), flush=True)
    if observed != expected:
        raise SystemExit(1)


def main():
    meta = json.loads((LOG / 'meta.json').read_bytes())
    stdout = (LOG / 'stdout.txt').read_bytes()
    stderr = (LOG / 'stderr.txt').read_bytes()
    outer = (ROOT / 'CL417_AB_SITE_TRANSPORT_241.sh').read_bytes()
    archived = (LOG / 'request.txt').read_bytes().replace(b'\r\n', b'\n')
    require('single wrapper identity and rc', [meta['n'], meta['host'], meta['rc']], [2865, '10.4.42.241', 0])
    require('sent SHA and text archive with Windows newline normalization',
            [meta['request_sha256'], sha(archived)], [sha(outer), sha(outer)])
    require('raw stdout/stderr SHA', [sha(stdout), sha(stderr)], [meta['stdout_sha256'], meta['stderr_sha256']])
    require('empty stderr', len(stderr), 0)
    lines = stdout.decode().splitlines()
    require('last receipt line is syntax-only PASS', lines[-1], 'start_241 syntax passed')
    for prefixes in ('absent ', 'space_at ', 'uid ', 'self_pidns ', 'self_cgroup ', '/home '):
        print(json.dumps({'direct_observation': next(line for line in lines if line.startswith(prefixes))}))


if __name__ == '__main__':
    main()
