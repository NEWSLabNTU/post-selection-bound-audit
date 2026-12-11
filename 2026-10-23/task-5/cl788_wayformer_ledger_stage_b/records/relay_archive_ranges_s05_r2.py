"""Transfer short disjoint ranges through the existing SSH host and verify the original archive."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import os
from pathlib import Path
import time

from relay_archive_stream_s05 import ARCHIVE, BYTES, PREFIX, PREFIX_SHA, RUN, SHA, insist, original, read_range


OUT = Path(__file__).resolve().parent/'s05_full_relay_ranges_01'
SIZE = 8 << 20
CONNECTION_ERRORS = ('not responding','timed out','connection closed','connection reset','broken pipe','connection aborted')


def fetch(index, first, count):
    for attempt in range(1,5):
        label = f'chunk_{index:03d}_try_{attempt}'
        path = OUT/(label+'.bin')
        with path.open('xb') as output:
            try:
                read_range(output,label,first,count)
            except ValueError:
                failed = (RUN/(label+'.stderr.txt')).read_text(encoding='utf-8',errors='replace').lower()
                if attempt == 4 or not any(marker in failed for marker in CONNECTION_ERRORS):
                    raise
                print(f'CL788_CHUNK_CONNECTION_RETRY index={index} attempt={attempt} saved_bytes={output.tell()}',flush=True)
            else:
                return index,path
        time.sleep(attempt)
    raise RuntimeError('chunk worker returned without a verified range')


def main():
    specs = [(index,first,min(SIZE,BYTES-first)) for index,first in enumerate(range(PREFIX,BYTES,SIZE))]
    insist('planned ranges total logical bytes', sum(x[2] for x in specs), BYTES-PREFIX)
    OUT.mkdir()
    results = {}
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(fetch,*spec) for spec in specs]
        try:
            for future in as_completed(futures):
                index,path = future.result()
                results[index] = path
                if len(results) % 8 == 0 or len(results) == len(specs):
                    print(f'CL788_CHUNK_PROGRESS complete={len(results)} total={len(specs)}',flush=True)
        except Exception:
            for future in futures:
                future.cancel()
            raise
    checksum = sha256()
    remaining = PREFIX
    with (original/'history_cache.tar').open('rb') as source, ARCHIVE.open('xb') as output:
        while remaining:
            data = source.read(min(remaining,4 << 20))
            if not data:
                raise ValueError('old archive prefix ended early')
            output.write(data)
            checksum.update(data)
            remaining -= len(data)
        insist('unchanged original prefix SHA-256',checksum.hexdigest(),PREFIX_SHA)
        for index in range(len(specs)):
            with results[index].open('rb') as stream:
                for data in iter(lambda: stream.read(4 << 20),b''):
                    output.write(data)
                    checksum.update(data)
        output.flush()
        os.fsync(output.fileno())
    insist('assembled file complete byte count',ARCHIVE.stat().st_size,BYTES)
    insist('assembled file complete SHA-256',checksum.hexdigest(),SHA)
    print('CL788_GZIP_ARCHIVE_VERIFIED',flush=True)


if __name__ == '__main__':
    main()
