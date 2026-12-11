"""Export all 241 mounts with their rotation flags from the pinned preflight receipt."""

import csv
import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
RECEIPT = HERE.parent / 'cl250_womd_eval_ledger_forward/phase_b/ssh_log/0157_10.4.42.241'


def main():
    raw = (RECEIPT / 'stdout.txt').read_bytes()
    meta = json.loads((RECEIPT / 'meta.json').read_bytes())
    if meta['rc'] or hashlib.sha256(raw).hexdigest() != meta['stdout_sha256']:
        raise ValueError('241 mount inventory receipt failed integrity check')
    text = raw.decode('utf-8')
    fs = json.loads(re.search(r'SUPP04_MOUNT_BEGIN\s+(\{.*?\})\s+SUPP04_BLOCK_BEGIN', text, re.S)[1])
    devices = json.loads(re.search(r'SUPP04_BLOCK_BEGIN\s+(\{.*?\})\s+SUPP04_WOMD_MOUNT', text, re.S)[1])
    block = {item['maj:min']: item for item in devices['blockdevices']}
    columns = ('target', 'source', 'fstype', 'maj:min', 'size_bytes', 'available_bytes', 'block_device',
               'block_device_type', 'rotational_flag', 'contains_womd_converted_training', 'eligible_for_0_5tb_read')
    output = HERE / 'records/supp04_20261129/241_mount_inventory.tsv'
    with output.open('x', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, columns, delimiter='\t')
        writer.writeheader()
        for entry in fs['filesystems']:
            linked = block.get(entry['maj:min'], {})
            row = {key: entry[key] for key in ('target', 'source', 'fstype', 'maj:min')}
            avail = entry['avail']
            row.update(size_bytes=entry['size'], available_bytes=avail, block_device=linked.get('path'),
                       block_device_type=linked.get('type'), rotational_flag=linked.get('rota'),
                       contains_womd_converted_training=entry['target'] == '/mnt/evo',
                       eligible_for_0_5tb_read=linked.get('type') in ('disk', 'part') and avail is not None and avail >= 500_000_000_000)
            writer.writerow(row)
            if row['eligible_for_0_5tb_read'] or row['contains_womd_converted_training']:
                print('SUPP04_241_MOUNT', json.dumps(row, sort_keys=True))
    print('SUPP04_241_MOUNT_COUNT', len(fs['filesystems']))


if __name__ == '__main__':
    main()
