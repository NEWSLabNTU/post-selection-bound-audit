"""Copy four finished MTR ledgers from Lab Drive to the local disk of 241; every shard is compared with the digest in the ledger's own LEDGER.jsonl.  Reads no label.
usage: python -B copy_ledgers.py OUT_ROOT NAME LEDGER_SHA HEADER_SHA [NAME LEDGER_SHA HEADER_SHA ...]
Restartable: a finished shard keeps its final name, a half-written one ends in .part and is written again.  Stops when the disk has less than 200 GB free."""
import hashlib
import json
import os
import shutil
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SRC = Path('/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212')
FLOOR = 200 * 10 ** 9
WORKERS = 10


def sha(b):
    return hashlib.sha256(b).hexdigest()


def put(dst, data):
    part = dst.with_name(dst.name + '.part')
    with open(part, 'wb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(part, dst)


def one(job):
    src, dst, want = job
    if dst.exists():
        if sha(dst.read_bytes()) == want:
            return 0, 1
        raise SystemExit('a finished local shard has another digest: ' + str(dst))
    if shutil.disk_usage(dst.parent).free < FLOOR:
        raise RuntimeError('less than 200 GB free')
    for attempt in range(3):
        data = src.read_bytes()
        if sha(data) == want:
            put(dst, data)
            if sha(dst.read_bytes()) != want:
                raise RuntimeError('read back differs: ' + str(dst))
            return len(data), 0
        time.sleep(5)
    raise RuntimeError('digest differs from the ledger list three times: ' + src.name)


def main(root, names):
    root = Path(root)
    root.mkdir(mode=0o700, exist_ok=True)
    for name, led_sha, head_sha in names:
        t0 = time.time()
        src, out = SRC / name, root / name
        led = (src / 'LEDGER.jsonl').read_bytes()
        assert sha(led) == led_sha, 'ledger list digest differs: ' + name
        assert sha((src / 'HEADER.json').read_bytes()) == head_sha, 'header digest differs: ' + name
        (out / 'w').mkdir(mode=0o700, parents=True, exist_ok=True)
        rows = [json.loads(x) for x in led.decode('utf-8').splitlines()]
        assert len(rows) == 2915 == len({r['file'] for r in rows}) and all(r['file'].startswith('w/') and '/' not in r['file'][2:] for r in rows)
        done = kept = size = 0
        with ThreadPoolExecutor(WORKERS) as pool:
            for b, k in pool.map(one, [(src / r['file'], out / r['file'], r['sha256']) for r in rows]):
                done, kept, size = done + 1, kept + k, size + b
                if done % 200 == 0:
                    s = time.time() - t0
                    print('PROGRESS %s %d of 2915, %.1f GB in %.0f s, %.0f MB/s' % (name, done, size / 1e9, s, size / 1e6 / s), flush=True)
        for n in ('HEADER.json', 'JOB.json', 'RESULT.json', 'LEDGER.jsonl'):
            data = (src / n).read_bytes()
            if not (out / n).exists():
                put(out / n, data)
            assert (out / n).read_bytes() == data, n
        assert sorted(p.name for p in (out / 'w').iterdir()) == sorted(r['file'][2:] for r in rows), 'the local folder holds other files'
        print('COPIED %s shards 2915 kept %d bytes %d seconds %.0f' % (name, kept, size, time.time() - t0), flush=True)
    print('COPY_ALL_DONE', flush=True)


if __name__ == '__main__':
    a = sys.argv[2:]
    main(sys.argv[1], [a[i:i + 3] for i in range(0, len(a), 3)])
