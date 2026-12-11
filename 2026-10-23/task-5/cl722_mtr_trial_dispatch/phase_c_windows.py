"""Pair a Phase C timing interval with its clean, adjacent baseline."""

import os

from timing_windows import BLOCK_SIZE, paired, snapshot, statistics_by_field


def identity(mark):
    return mark['device'], mark['inode']


def phase_b_boundary(path, report):
    current = snapshot(path)
    start, end = report['byte_offsets']
    before = {**current, 'offset': start}
    after = {**current, 'offset': end}
    if paired(path, before, after, include_median=False) != report:
        raise ValueError('Phase B closing snapshot does not match the current timing file')
    return after


def bounded_previous(stream, floor, start, count):
    if not count:
        return [], None
    cursor = start
    chunks = []
    newlines = 0
    while cursor > floor and newlines <= count:
        begin = max(floor, cursor - BLOCK_SIZE)
        stream.seek(begin)
        raw = stream.read(cursor - begin)
        chunks.append(raw)
        newlines += raw.count(b'\n')
        cursor = begin
    data = b''.join(reversed(chunks))
    if cursor != floor:
        data = data.partition(b'\n')[2]
    lines = data.splitlines(keepends=True)[-count:]
    if any(not line.endswith(b'\n') for line in lines):
        raise ValueError('Incomplete baseline row at a timing boundary')
    offset = start - sum(map(len, lines)) if lines else None
    if offset is not None and offset < floor:
        raise ValueError('Baseline extends into the previous segment')
    return lines, offset


def clean_pair(path, previous, before, after, *, include_median):
    floor, start, end = (mark['offset'] for mark in (previous, before, after))
    with path.open('rb') as stream:
        stat = os.fstat(stream.fileno())
        if any(identity(mark) != (stat.st_dev, stat.st_ino) for mark in (previous, before, after)):
            raise ValueError('Timing file identity changed across segment boundaries')
        if not 0 <= floor <= start <= end <= stat.st_size:
            raise ValueError(f'Invalid timing boundaries: floor={floor}, start={start}, end={end}')
        for offset in {floor, start, end} - {0}:
            stream.seek(offset - 1)
            if stream.read(1) != b'\n':
                raise ValueError(f'Timing offset {offset} does not follow a complete row')
        stream.seek(start)
        during = stream.read(end - start).splitlines()
        prefix, first = bounded_previous(stream, floor, start, len(during))
    return {
        'previous_end_offset': floor,
        'preceding_first_offset': first,
        'baseline_offset_check': 'pass' if first is not None else 'no_clean_rows',
        'preceding': statistics_by_field(prefix, include_median),
        'during': statistics_by_field(during, include_median),
        'before_snapshot': before,
        'after_snapshot': after,
    }
