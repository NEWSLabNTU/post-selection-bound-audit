"""Join all mounted filesystems to block device rotational flags from receipt 0161."""

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path


T5 = Path(__file__).resolve().parent.parent
LOG = T5 / 'cl447_wayformer_train_h5_build/remote/ssh142_log/0161_10.2.15.142'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    raw = (LOG / 'stdout.txt').read_bytes()
    meta = json.loads((LOG / 'meta.json').read_bytes())
    assert hashlib.sha256(raw).hexdigest() == meta['stdout_sha256']
    text = raw.decode('utf-8')
    fs = json.loads(re.search(r'CL722_MOUNT_TABLE_BEGIN\s+(\{.*?\})\s+CL722_BLOCK_DEVICES_BEGIN', text, re.S)[1])
    devices = json.loads(re.search(r'CL722_BLOCK_DEVICES_BEGIN\s+(\{.*?\})\s+CL722_FORMAL_IO_BEGIN', text, re.S)[1])
    block = {item['maj:min']: item for item in devices['blockdevices']}
    cols = ('target', 'source', 'fstype', 'maj:min', 'size_bytes', 'available_bytes', 'block_device',
            'block_device_type', 'rotational_flag', 'formal_wayformer_io', 'candidate_at_least_1_5_tb')
    n = 0
    with args.output.open('x', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, cols, delimiter='\t')
        writer.writeheader()
        for entry in fs['filesystems']:
            linked = block.get(entry['maj:min'], {})
            marker = ('train-cache reads, timing/output writes' if entry['target'] == '/tmp3' else
                      'working directory, deployed code and environment' if entry['target'] == '/home' else
                      'device descriptors (read/read-write)' if entry['target'] == '/dev' else '')
            avail = entry['avail']
            candidate = isinstance(avail, int) and avail >= 1_500_000_000_000
            data = {key: entry[key] for key in ('target', 'source', 'fstype', 'maj:min')}
            data.update(size_bytes=entry['size'], available_bytes=avail, block_device=linked.get('path'),
                        block_device_type=linked.get('type'), rotational_flag=linked.get('rota'),
                        formal_wayformer_io=marker, candidate_at_least_1_5_tb=candidate)
            writer.writerow(data)
            n += 1
            if candidate:
                print('CL722_DISK_CANDIDATE', json.dumps(data, sort_keys=True))
    print('CL722_MOUNT_ROWS', n)


if __name__ == '__main__':
    main()
