"""Read back only request, two streams and terminal meta for the approved metadata probe."""
import hashlib
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

REQUEST = '5ebea2b86c0786bef03acc0ef6c1534c1301afcba2e7fd49fb598d65a0cc683d'
TAIPEI = timezone(timedelta(hours=8))


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def require(role, observed, expected):
    print(f'{role}: observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise ValueError(role)


def main(root):
    record = root / 'cl131_post_seed2_tools/phase_b/ssh_log/12772_10.4.42.241'
    stdout = (record / 'stdout.txt').read_bytes()
    stderr = (record / 'stderr.txt').read_bytes()
    request = (record / 'request.txt').read_bytes().replace(b'\r\n', b'\n')
    local_request = (Path(__file__).resolve().parent / 'ab_p12_prereq_29i_r2.sh').read_bytes()
    meta = json.loads((record / 'meta.json').read_bytes())
    require('exact_request', sha(request) == sha(local_request) == meta['request_sha256'] == REQUEST, True)
    require('remote_terminal', (meta['n'], meta['host'], meta['rc']) == (12772, '10.4.42.241', 0), True)
    require('stdout_bound', sha(stdout) == meta['stdout_sha256'], True)
    require('stderr_bound', sha(stderr) == meta['stderr_sha256'], True)
    require('stderr_bytes', len(stderr), 0)
    require('stdout_record_count', len(stdout.splitlines()), 1)
    packet = json.loads(stdout)
    require('packet_roles', sorted(packet), sorted((
        'key', 'code', 'time', 'metadata', 'software', 'data_opened', 'input_digests_checked', 'read_authorized')))
    require('packet_authority', tuple(packet[k] for k in
            ('key', 'code', 'data_opened', 'input_digests_checked', 'read_authorized')),
            ('AB_P12_PREREQ_29I', 0, False, False, False))
    meta_roles = ('cache_index', 'original_folds', 'history_features',
                  *(prefix + seed for prefix in ('s0_', 'header_', 'index_') for seed in ('06', '07', '08')))
    require('metadata_positions', packet['metadata'], dict.fromkeys(meta_roles, 'REGULAR'))
    require('frozen_software', packet['software'],
            dict.fromkeys(('reader', 'arms', 'loaders', 'features', 'writer_definition'), 'MATCH'))
    start, end = (datetime.fromisoformat(meta[k]).astimezone(TAIPEI) for k in ('start', 'end'))
    sampled = datetime.fromisoformat(packet['time']).astimezone(TAIPEI)
    require('sample_inside_call_and_slot', datetime(2026, 12, 29, 10, 10, tzinfo=TAIPEI)
            <= start.replace(microsecond=0) <= sampled <= end < datetime(2026, 12, 29, 10, 50, tzinfo=TAIPEI),
            True)
    print('sample_taipei:', sampled.isoformat())


if __name__ == '__main__':
    main(Path(sys.argv[1]))
