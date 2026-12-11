"""Extract paired Wayformer timing windows from a continuously appended JSONL log."""
import argparse
import json
import os
import statistics
from pathlib import Path


FIELDS = ('before_batch_s', 'batch_s')
BLOCK_SIZE = 64 * 1024


def snapshot(path):
    with path.open('rb') as stream:
        meta = os.fstat(stream.fileno())
        stream.seek(0, 2)
        end = stream.tell()
        while end:
            start = max(0, end - BLOCK_SIZE)
            stream.seek(start)
            newline = stream.read(end - start).rfind(b'\n')
            if newline >= 0:
                return {'device': meta.st_dev, 'inode': meta.st_ino, 'offset': start + newline + 1}
            end = start
        return {'device': meta.st_dev, 'inode': meta.st_ino, 'offset': 0}


def read_previous(stream, offset, count):
    chunks = []
    start = offset
    lines = 0
    while start and lines <= count:
        position = max(0, start - BLOCK_SIZE)
        stream.seek(position)
        chunk = stream.read(start - position)
        chunks.append(chunk)
        lines += chunk.count(b'\n')
        start = position
    result = b''.join(reversed(chunks)).splitlines()[-count:]
    if len(result) != count:
        raise ValueError(f'timing log has {len(result)} preceding steps for {count} during steps')
    return result


def statistics_by_field(records, include_median):
    decoded = [json.loads(line) for line in records]
    out = {'steps': len(decoded)}
    if not decoded:
        return out
    for field in FIELDS:
        values = [row[field] for row in decoded]
        out[field] = {'mean': statistics.mean(values)}
        if include_median:
            out[field]['median'] = statistics.median(values)
    return out


def paired(path, before, after, include_median=True):
    start, end = before['offset'], after['offset']
    with path.open('rb') as stream:
        meta = os.fstat(stream.fileno())
        actual = (meta.st_dev, meta.st_ino)
        if any((state['device'], state['inode']) != actual for state in (before, after)):
            raise ValueError('timing file identity changed between the snapshots')
        if not 0 <= start <= end <= meta.st_size:
            raise ValueError(f'nonmonotonic timing offsets: {start}, {end}, current size {meta.st_size}')
        stream.seek(start)
        during = stream.read(end - start).splitlines()
        previous = read_previous(stream, start, len(during)) if during else []
    return {
        'preceding': statistics_by_field(previous, include_median),
        'during': statistics_by_field(during, include_median),
        'byte_offsets': [start, end],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('path', type=Path)
    parser.add_argument('--before', type=Path)
    parser.add_argument('--after', type=Path)
    parser.add_argument('--means-only', action='store_true')
    args = parser.parse_args()
    if bool(args.before) != bool(args.after):
        parser.error('--before and --after must be supplied together')
    if args.before:
        result = paired(args.path, json.loads(args.before.read_text()),
                        json.loads(args.after.read_text()), not args.means_only)
    else:
        result = snapshot(args.path)
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
