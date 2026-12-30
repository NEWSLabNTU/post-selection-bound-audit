"""Verify only the five-record A19 projection from wrapper invocation 12769."""

import hashlib
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

REQUEST_SHA = '26c8b7f397f2bef840173ef78400c6ff59045c3b7032eb759c7a43714305c775'
TAIPEI = timezone(timedelta(hours=8))


def require(label, observed, expected):
    print(f'{label}: observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise ValueError(label)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def main(workspace):
    current = Path(__file__).resolve().parent
    record = workspace / 'cl131_post_seed2_tools/phase_b/ssh_log/12769_10.4.42.241'
    meta = json.loads((record / 'meta.json').read_bytes())
    request = (current.parent / 'a19_241_admin_read_once.sh').read_bytes()
    logged = (record / 'request.txt').read_bytes().replace(b'\r\n', b'\n')
    out = (record / 'stdout.txt').read_bytes()
    err = (record / 'stderr.txt').read_bytes()
    mark = (current / 'records/PC_A19_29I_ATTEMPT.txt').read_text(encoding='ascii').split()
    require('same_request', digest(logged) == digest(request) == meta['request_sha256'] == mark[0] == REQUEST_SHA, True)
    require('ssh_wrapper_exit_record', (meta['n'], meta['host'], meta['rc']) == (12769, '10.4.42.241', 0), True)
    require('stdout_digest_matches_wrapper', meta['stdout_sha256'] == digest(out), True)
    require('stderr_digest_matches_wrapper', meta['stderr_sha256'] == digest(err), True)
    require('stderr_bytes', len(err), 0)
    start, end = (datetime.fromisoformat(meta[field]).astimezone(TAIPEI) for field in ('start', 'end'))
    timestamp = re.sub(r'(\.\d{6})\d(?=[+-]\d{2}:\d{2}$)', r'\1', mark[1])
    marker_time = datetime.fromisoformat(timestamp).astimezone(TAIPEI)
    require('inside_slot', datetime(2026, 12, 29, 9, 59, tzinfo=TAIPEI)
            <= marker_time <= start <= end < datetime(2026, 12, 29, 10, 22, tzinfo=TAIPEI), True)
    require('one_stdout_record', len(out.splitlines()), 1)
    actual = json.loads(out)
    expected = {'result': 'pass', 'run_release': 'matched', 'independent_handoff': 'unverified',
                'seeds': [{'seed': seed, 'state': 'complete', 'manifest_link': 'matched',
                           'member_entries': 'present'} for seed in (20261006, 20261007, 20261008)]}
    require('administrative_projection_exact', actual == expected, True)
    print('A19 #12769 ended; own slot returned. Independent handoff remains unverified.')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
