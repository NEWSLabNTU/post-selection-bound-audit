"""Validate the pilot or final certificate and retain every classified job check."""

import argparse
import base64
import gzip
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
ORIGINAL = HERE.parent / 'supp08_09_20261201'
sys.path.insert(0, str(ORIGINAL))
import check_womd_landing as validator


def sha(data):
    return hashlib.sha256(data).hexdigest()


def item(lines, marker):
    return validator.item(lines, marker)


def save(path, raw):
    with path.open('xb') as stream:
        stream.write(raw)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=('trial', 'full'))
    parser.add_argument('receipt')
    opts = parser.parse_args()
    assert re.fullmatch(r'241_[a-z0-9_]+', opts.receipt)
    expected = json.loads((HERE / (opts.receipt + '_meta.json')).read_bytes())
    raw = (HERE / (opts.receipt + '_stdout.txt')).read_bytes()
    assert expected['rc'] == 0 and sha(raw) == expected['stdout_sha256']
    lines = raw.decode('utf-8').splitlines()
    if opts.mode == 'trial':
        assert 'SUPP09_RUN trial exit 0' in lines and 'SUPP09_FILE_RECEIPTS 3' in lines
        assert 'SUPP12_MOUNT_OK true' in lines
        files = json.loads(item(lines, 'SUPP12_PILOT_FILES_MATCH'))
        assert len(files) == 3
        payload = validator.trial_metric(lines)
        save(HERE / 'womd_trial_metrics_r3.json', (json.dumps(payload, indent=2, sort_keys=True) + '\n').encode())
    else:
        assert 'SUPP09_RUN trial exit 0' in lines and 'SUPP09_RUN full exit 0' in lines
        audit = gzip.decompress(base64.b64decode(item(lines, 'SUPP10_WOMD_GUARD_AUDIT_GZ_B64'), validate=True))
        audit_sha = item(lines, 'SUPP10_WOMD_GUARD_AUDIT_SHA')
        assert sha(audit) == audit_sha
        rows = [json.loads(row) for row in audit.splitlines()]
        assert rows and all(r['phase'] in ('trial', 'full') and 0 < r['cap_bytes_per_second'] <= 48 * 2**20 for r in rows)
        seen = Counter(c['category'] for r in rows for c in r['rows'])
        guard = {'rows': len(rows), 'sha256': audit_sha, 'wait_checks': sum(bool(r['blocked_pids']) for r in rows),
                 'slot_checks': sum(not r['blocked_pids'] for r in rows), 'category_observations': seen,
                 'minimum_cap': min(r['cap_bytes_per_second'] for r in rows),
                 'maximum_cap': max(r['cap_bytes_per_second'] for r in rows),
                 'checks_with_reduction': sum(r['cap_lowered'] for r in rows)}
        assert all(not r['floor_exceeded'] for r in rows)
        manifest = (ORIGINAL / 'womd_source_manifest.json').read_bytes()
        assert sha(manifest) == validator.MANIFEST
        save(HERE / 'womd_source_manifest.json', manifest)
        validator.HERE = HERE
        payload = validator.full(lines)
        save(HERE / 'womd_job_classifications_r3.jsonl', audit)
        save(HERE / 'womd_job_classifications_summary.json', (json.dumps(guard, indent=2, sort_keys=True) + '\n').encode())
        payload['classified_job_checks'] = guard
    print(json.dumps(payload, sort_keys=True))


if __name__ == '__main__':
    main()
