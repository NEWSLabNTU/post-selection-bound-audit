"""Validate all twenty landing receipts and publish the physical-path manifest."""

import argparse
import csv
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path, PurePosixPath

from nuplan_status_r2 import latest


HERE = Path(__file__).resolve().parent
ROOT = PurePosixPath('/tmp3/thsxw_cl722_supp06_20261129')
NAMES = ('0.h5', 'file_list.pkl', 'record_digests.jsonl')
SOURCE = HERE.parent / 'supp07_20261201' / '243_r2_stdout.txt'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def select(data, markers):
    return [json.loads(row.partition(' ')[2]) for row in data.decode('utf-8').splitlines()
            if row.startswith(tuple(marker + ' ' for marker in markers))]


def save(name, data):
    with (HERE / name).open('xb') as stream:
        stream.write(data)


def clock(value):
    return datetime.fromtimestamp(value).astimezone().isoformat(timespec='seconds')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('receipt')
    opts = parser.parse_args()
    assert re.fullmatch(r'142_[a-z0-9_]+', opts.receipt)
    source_raw = SOURCE.read_bytes()
    source = {x['label']: x['files'] for x in select(source_raw, ('SUPP07_BATCH_ONE', 'SUPP07_PRODUCT'))}
    destination = (HERE / (opts.receipt + '_stdout.txt')).read_bytes()
    remote = json.loads((HERE / (opts.receipt + '_meta.json')).read_bytes())
    assert remote['rc'] == 0 and sha(destination) == remote['stdout_sha256']
    old_receipts = select(destination, ('SUPP10_NUPLAN_LANDED',))
    labels = [f'train-s02-batch-{i:04d}' for i in range(1,21)]
    assert [row['batch'] for row in old_receipts] == labels and set(source) == set(labels)

    launch, events, current = latest()
    assert events[-1]['event'] == 'all_remaining_batches_verified' and events[-1]['batches'] == labels[8:]
    prefix = [e for e in current if e['event'] == 'old_prefix_matched']
    assert len(prefix) == 22 and sum(p['bytes'] for p in prefix) == 2952790016
    assert [r['offset'] for r in prefix] == list(range(0, 2952790016, 128 * 2**20))
    new = {e['batch']: e for e in events if e['event'] == 'batch_verified'}
    assert list(new) == labels[8:]
    files = []
    for index, entry in enumerate(old_receipts, 1):
        label = entry['batch']
        assert entry['status'] == 'verified' and entry['files'] == source[label]
        assert set(entry['paths']) == set(NAMES)
        if index >= 9:
            observed = new[label]['certificate']
            assert observed['files'] == source[label] and observed['paths'] == entry['paths']
            directory = ROOT / 'relay_supp08_v1' / f"{label}-a{new[label]['attempt']}"
        else:
            directory = ROOT / label
        for name in NAMES:
            p = PurePosixPath(entry['paths'][name])
            assert p.is_absolute() and p.parent == directory
            fact = entry['files'][name]
            files.append({'batch': label, 'file': name, 'path_142': str(p), **fact,
                          'receipt_sha256': entry['receipt_sha256'], 'receipt_time': entry['receipt_time']})
    assert len(files) == 60 and len({row['path_142'] for row in files}) == 60
    table = HERE / 'nuplan_final_142_paths.tsv'
    with table.open('x', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, delimiter='\t', fieldnames=list(files[0]))
        writer.writeheader()
        writer.writerows(files)
    windows = [row['observation'] for row in events if row['event'] == 'guard_window']
    verification_windows = [row for e in new.values() for row in e['certificate']['guard']]
    active = [row for row in windows + verification_windows if row['guard_mode'] == 'active' and row['change'] is not None]
    observed_modes = sorted({row['guard_mode'] for row in windows + verification_windows} |
                            {e['certificate']['after']['mode'] for e in new.values()})
    log = Path(launch['event_log']).read_bytes()
    save('nuplan_continuation_events.jsonl', log)
    summary = {'first_receipt_time': clock(events[0]['time']), 'last_receipt_time': clock(events[-1]['time']),
               'source_receipt_sha256': sha(source_raw), 'destination_receipt_sha256': sha(destination),
               'event_log_sha256': sha(log), 'files': len(files), 'bytes': sum(row['bytes'] for row in files),
               'first_new_batch_receipt_time': clock(new[labels[8]]['time']), 'guard_modes': observed_modes,
               'active_guard_windows': len(active), 'maximum_active_guard_change': max((r['change'] for r in active), default=None),
               'retained_prefix_bytes': 2952790016, 'transport_retries': sum(r['event'] == 'transport_retry' for r in events),
               'whole_file_retries': sum(r['event'] == 'whole_file_retry' for r in events),
               'rate_reductions': [r for r in events if r['event'] == 'cap_lowered'],
               'path_table_sha256': sha(table.read_bytes())}
    save('nuplan_142_landing_summary.json', (json.dumps(summary, indent=2, sort_keys=True) + '\n').encode())
    print(json.dumps(summary, sort_keys=True))


if __name__ == '__main__':
    main()
