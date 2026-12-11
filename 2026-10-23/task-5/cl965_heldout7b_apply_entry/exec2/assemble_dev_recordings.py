"""Project the three rehearsal recordings onto their complete Task B DB input inventory."""

import csv
import hashlib
import json
import sys
from pathlib import Path


def main(selected, dev_allowlist, output):
    raw = selected.read_bytes()
    if hashlib.sha256(raw).hexdigest() != 'a9eb7c32f883747e72d742fab5438aeba01b5e7cfd72e0994cd3a05bc699452f':
        raise ValueError('CL968 recording member receipt digest')
    members = {line.split(maxsplit=1)[1] for line in raw.decode('utf-8').splitlines() if line.strip()}
    with dev_allowlist.open(newline='', encoding='utf-8-sig') as handle:
        entries = [row for row in csv.DictReader(handle) if row['split'] == 'development_v2_full']
    by_path = {row['member_path']: row['recording_id'] for row in entries}
    recordings = {by_path[member] for member in members}
    if len(recordings) != 3:
        raise ValueError('expected three rehearsal recordings')
    inventory = {r: [] for r in sorted(recordings, key=str.encode)}
    for entry in entries:
        if entry['recording_id'] in inventory:
            inventory[entry['recording_id']].append(entry['member_path'])
    with output.open('x', encoding='utf-8') as handle:
        json.dump(inventory, handle, sort_keys=True)
    print(json.dumps({'expected_recordings': 3, 'observed_recordings': len(recordings),
                      'db_members_in_approved_recordings': sum(map(len, inventory.values()))}, sort_keys=True))


if __name__ == '__main__':
    main(*(Path(arg) for arg in sys.argv[1:]))
