"""Join the complete 142 receipt set and the original 243 source certificates."""

import csv
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
NAMES = ('0.h5', 'file_list.pkl', 'record_digests.jsonl')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def rows(raw, prefixes):
    return [json.loads(line.partition(' ')[2]) for line in raw.decode().splitlines() if line.startswith(prefixes)]


def main():
    raw = (HERE / '142_final_r4_stdout.txt').read_bytes()
    meta = json.loads((HERE / '142_final_r4_meta.json').read_bytes())
    assert meta['rc'] == 0 and digest(raw) == meta['stdout_sha256']
    source = HERE.parent / 'supp07_20261201'
    original = (source / '243_r2_stdout.txt').read_bytes()
    src_meta = json.loads((source / '243_r2_meta.json').read_bytes())
    assert src_meta['rc'] == 0 and digest(original) == src_meta['stdout_sha256']
    reference = {r['label']: r['files'] for r in rows(original, ('SUPP07_BATCH_ONE ', 'SUPP07_PRODUCT '))}
    batches = [f'train-s02-batch-{i:04}' for i in range(1, 21)]
    events = [json.loads(line) for line in (HERE / 'relay_resume_r5_events.jsonl').read_bytes().splitlines()]
    already = [r['batch'] for r in events if r['event'] == 'existing_batch_verified']
    assert already == batches[:len(already)] and len(already) == 16
    assert events[-1]['event'] == 'all_remaining_batches_verified' and events[-1]['batches'] == batches[len(already):]
    known = {r['batch']: r['certificate'] for r in events if r['event'] in ('existing_batch_verified', 'batch_verified')}
    assert set(known) == set(reference) == set(batches)
    landed = rows(raw, ('SUPP10_NUPLAN_LANDED ',))
    assert [r['batch'] for r in landed] == batches
    files = []
    for r in landed:
        batch = r['batch']
        assert r['status'] == 'verified' and r['files'] == known[batch]['files'] == reference[batch]
        assert r['paths'] == known[batch]['paths'] and set(r['paths']) == set(NAMES)
        for name in NAMES:
            files.append({'batch': batch, 'file': name, 'path_142': r['paths'][name], **r['files'][name],
                          'receipt_sha256': r['receipt_sha256'], 'receipt_time': r['receipt_time']})
    assert len(files) == len({r['path_142'] for r in files}) == 60
    with (HERE / 'nuplan_final_142_paths.tsv').open('x', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, delimiter='\t', fieldnames=list(files[0]))
        writer.writeheader()
        writer.writerows(files)
    pre_reconnect = HERE.parent / 'supp12_fast_20261202/relay_resume_r4_events.jsonl'
    closed = [json.loads(line) for line in pre_reconnect.read_bytes().splitlines()]
    before_retry = HERE.parent / 'supp12_fast_reconnect_20261202/relay_resume_r4_events.jsonl'
    r4_retry = HERE.parent / 'supp12_fast_batch17_retry_20261202/relay_resume_r4_events.jsonl'
    r5_first = HERE.parent / 'supp12_spooled_r5_20261202/relay_resume_r5_events.jsonl'
    measured = closed + [json.loads(line) for line in before_retry.read_bytes().splitlines()]
    measured += [json.loads(line) for line in r4_retry.read_bytes().splitlines()]
    measured += [json.loads(line) for line in r5_first.read_bytes().splitlines()] + events
    chunks = [e for e in measured if e['event'] == 'range_received']
    windows = [r for x in measured if x['event'] == 'batch_verified' for r in x['certificate']['guard']]
    report = {'verified_batches': 20, 'verified_files': len(files), 'bytes': sum(x['bytes'] for x in files),
              'terminal_readback': meta['end'], 'range_receipts_combined': len(chunks), 'verification_windows_combined': len(windows),
              'max_transfer_limit_mib_s': max(e['aggregate_cap'] for e in chunks)/2**20,
              'average_transfer_mib_s': sum(e['chunk']['bytes'] for e in chunks)/sum(e['seconds'] for e in chunks)/2**20,
              'transport_retries_combined': sum(e['event'] == 'transport_retry' for e in measured),
              'guard_modes': sorted({r['observation']['guard_mode'] for r in windows})}
    with (HERE / 'nuplan_final_summary.json').open('x', encoding='utf-8') as stream:
        json.dump(report, stream, indent=2)
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
