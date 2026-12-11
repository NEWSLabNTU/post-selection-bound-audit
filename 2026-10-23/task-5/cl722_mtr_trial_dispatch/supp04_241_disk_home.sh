set -euo pipefail
nvidia-smi -L
date -Ins
timeout -k 1s 58s /usr/bin/python3 -I -S -B - 1 <<'PY'
import concurrent.futures, fcntl, json, mmap, os, sys, threading, time
from pathlib import Path

path = Path('/home/thsxw/cl417_evo_relocated/womd_train/cache_v2/training-00008/0.h5')
chunk = 4 * 2**20
count = int(sys.argv[1])
size = path.stat().st_size
if not path.is_file() or path.resolve(strict=True) != path or size != 3231078608:
    raise ValueError('Training cache file identity or size differs')
limit = min(16 * 2**30, size) // count // chunk * chunk
clock = {}
def start():
    clock['start'] = time.monotonic()
barrier = threading.Barrier(count, action=start)
def reading(index):
    offset = index * limit
    observed = 0
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_DIRECT)
    try:
        if not fcntl.fcntl(fd, fcntl.F_GETFL) & os.O_DIRECT:
            raise ValueError('O_DIRECT not set on the open file')
        with mmap.mmap(-1, chunk) as buffer:
            barrier.wait(timeout=5)
            while observed < limit and time.monotonic() - clock['start'] < 55:
                current = os.preadv(fd, [buffer], offset + observed)
                if current != chunk:
                    raise ValueError('Unexpected direct-I/O short read')
                observed += current
    finally:
        os.close(fd)
    return {'offset': offset, 'bytes': observed}
with concurrent.futures.ThreadPoolExecutor(max_workers=count) as pool:
    counts = list(pool.map(reading, range(count)))
elapsed = time.monotonic() - clock['start']
total = sum(row['bytes'] for row in counts)
assert 0 < elapsed <= 60 and 0 < total <= 16 * 2**30
print('SUPP04_241_DIRECT', json.dumps({'mount': '/home', 'source': str(path), 'readers': count,
       'seconds': elapsed, 'bytes': total, 'mb_s': total / elapsed / 1e6, 'per_reader': counts}, sort_keys=True))
PY
date -Ins
