"""Fetch four disjoint compressed ranges and assemble the exact registered archive."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import os

from relay_archive_stream_s05 import ARCHIVE, BYTES, PREFIX, PREFIX_SHA, RUN, SAMPLE, SHA, insist, original, read_range


def fetch(part):
    index, first, count = part
    name = f'range_{index}'
    path = RUN/(name+'.bin')
    with path.open('xb') as output:
        read_range(output,name,first,count)
    return path


before = PREFIX+SAMPLE
size, extra = divmod(BYTES-before, 4)
sections = []
for index in range(4):
    length = size+int(index < extra)
    sections.append((index,before,length))
    before += length
insist('planned ranges end at original byte count',before,BYTES)
sample = RUN/'first_range.bin'
insist('initial range bytes',sample.stat().st_size,SAMPLE)

with ThreadPoolExecutor(max_workers=4) as pool:
    parts = list(pool.map(fetch,sections))

checksum = sha256()
remaining = PREFIX
with (original/'history_cache.tar').open('rb') as source, ARCHIVE.open('xb') as output:
    while remaining:
        block = source.read(min(remaining,4 << 20))
        if not block:
            raise ValueError('source partial archive no longer contains its accepted prefix')
        checksum.update(block)
        output.write(block)
        remaining -= len(block)
    insist('verified old prefix',checksum.hexdigest(),PREFIX_SHA)
    for path in [sample,*parts]:
        with path.open('rb') as part:
            for block in iter(lambda: part.read(4 << 20),b''):
                output.write(block)
                checksum.update(block)
    output.flush()
    os.fsync(output.fileno())
insist('assembled archive bytes',ARCHIVE.stat().st_size,BYTES)
insist('assembled archive SHA-256',checksum.hexdigest(),SHA)
print('CL788_GZIP_ARCHIVE_VERIFIED',flush=True)
