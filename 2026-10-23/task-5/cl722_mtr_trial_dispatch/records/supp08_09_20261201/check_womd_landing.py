"""Verify the PC's landing evidence against the bound training-only input manifest."""

import argparse
import base64
import hashlib
import json
import re
from pathlib import Path, PurePosixPath


HERE = Path(__file__).resolve().parent
NAME = 'MTR_WOMD_LZF_V1_LANDING_CERTIFICATE.json'
MANIFEST = 'da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def item(lines, marker):
    row, = [line.partition(' ')[2] for line in lines if line.startswith(marker + ' ')]
    return row


def save(name, value):
    with (HERE / name).open('xb') as stream:
        stream.write(value)


def trial_metric(lines):
    row = json.loads(item(lines, 'SUPP09_WOMD_TRIAL_COMPLETE'))
    assert row['shard'] == '00008' and row['files'] == 3 and row['bytes'] == 2024028730
    wall = row['write_seconds'] + row['verify_seconds']
    assert wall > 0 and row['write_seconds'] > 0 and row['verify_seconds'] > 0
    return {**row, 'write_MBps': row['bytes'] / row['write_seconds'] / 1e6,
            'readback_MBps': row['bytes'] / row['verify_seconds'] / 1e6,
            'full_projection_hours': 207770522588 * wall / row['bytes'] / 3600,
            'remaining_projection_hours': (207770522588 - row['bytes']) * wall / row['bytes'] / 3600}


def full(lines):
    marker = json.loads(item(lines, 'SUPP09_WOMD_COMPLETE'))
    raw = base64.b64decode(item(lines, 'SUPP09_WOMD_LANDING_CERT_B64'), validate=True)
    journal = base64.b64decode(item(lines, 'SUPP09_WOMD_VERIFIED_JOURNAL_B64'), validate=True)
    doc = json.loads(raw)
    source = (HERE / 'womd_source_manifest.json').read_bytes()
    assert sha(source) == doc['source_manifest_sha256'] == MANIFEST
    assert sha(raw) == marker['sha256']
    expected = {(row['shard'], name): facts for row in json.loads(source)['shards'] for name, facts in row['files'].items()}
    assert len(doc['files']) == len(expected) == doc['file_count'] == marker['files'] == 300
    assert (marker['bytes'], doc['total_bytes'], marker['records'], doc['records'], doc['shards']) == (
        207770522588, 207770522588, 486991, 486991, 100)
    catalog = {}
    for row in doc['files']:
        key = row['shard'], row['file']
        location = PurePosixPath(row['path'])
        assert key not in catalog and location.parts == ('training-' + key[0], location.name)
        assert location.name == key[1] or re.fullmatch(r'retry-[0-9]+-' + re.escape(key[1]), location.name)
        assert {'bytes': row['bytes'], 'sha256': row['sha256']} == expected[key]
        catalog[key] = location.name
    receipts = [json.loads(l) for l in journal.splitlines()]
    assert len(receipts) == 300 and { (r['shard'], r['file']) for r in receipts } == set(expected)
    for row in receipts:
        key = row['shard'], row['file']
        assert row['manifest_sha256'] == MANIFEST and row['physical_file'] == catalog[key]
        assert row['source'] == row['destination'] == expected[key]
    summary = {'trial': trial_metric(lines), 'certificate_sha256': sha(raw), 'journal_sha256': sha(journal),
               'certificate_remote_path': marker['certificate'], 'files': 300, 'bytes': doc['total_bytes'], 'records': doc['records'],
               'matched_source_and_target': len(receipts), 'retry_file_names': sum(name.startswith('retry-') for name in catalog.values())}
    save(NAME, raw)
    save('womd_verified_journal.jsonl', journal)
    save('womd_landing_summary.json', (json.dumps(summary, indent=2, sort_keys=True) + '\n').encode())
    return summary


def main():
    p = argparse.ArgumentParser()
    p.add_argument('mode', choices=('trial', 'full'))
    p.add_argument('receipt_name')
    args = p.parse_args()
    assert re.fullmatch(r'241_[a-z0-9_]+_stdout\.txt', args.receipt_name)
    lines = (HERE / args.receipt_name).read_text(encoding='utf-8').splitlines()
    if args.mode == 'trial':
        assert 'SUPP09_RUN trial exit 0' in lines
        result = trial_metric(lines)
        save('womd_pilot_metrics.json', (json.dumps(result, indent=2, sort_keys=True) + '\n').encode())
    else:
        result = full(lines)
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
