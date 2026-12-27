"""Copy one checkpoint to the local disk in parallel pieces, check its digest, and write a weights file and a job file that differ from the bound ones only in paths.
usage: python -B prep_local.py SEED2 JOB JOB_SHA DIR"""
import hashlib
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def need(c, m):
    if not c:
        raise SystemExit('REFUSED: ' + m)


s, job_path, job_sha, d = sys.argv[1], Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
raw = job_path.read_bytes()
need(hashlib.sha256(raw).hexdigest() == job_sha, 'job digest')
job = json.loads(raw)
spec = json.loads(Path(job['lineage']).read_bytes())
need(spec['weights_sha256'] == job['checkpoint_sha256'], 'weights digest of the job')
src, dst, t = spec['weights'], d / ('w%s.ckpt' % s), time.time()
size, part = os.stat(src).st_size, 4 << 20
with open(dst, 'xb') as f:
    f.truncate(size)


def piece(at):
    end = min(size, at + part)
    with open(src, 'rb') as r, open(dst, 'r+b') as w:
        r.seek(at)
        w.seek(at)
        while at < end:
            b = r.read(min(1 << 20, end - at))
            need(b, 'short read')
            w.write(b)
            at += len(b)


with ThreadPoolExecutor(16) as ex:
    list(ex.map(piece, range(0, size, part)))
h = hashlib.sha256()
with open(dst, 'rb') as f:
    for b in iter(lambda: f.read(1 << 22), b''):
        h.update(b)
need(h.hexdigest() == spec['weights_sha256'] and dst.stat().st_size == size, 'local copy differs')
spec_out, job_out = d / ('WEIGHTS_%s.json' % s), d / ('job_s%s.json' % s)
spec_out.write_bytes((json.dumps(dict(spec, weights=str(dst)), sort_keys=True, indent=1) + '\n').encode())
text = (json.dumps(dict(job, lineage=str(spec_out)), sort_keys=True, indent=1) + '\n').encode()
job_out.write_bytes(text)
(d / ('job_s%s.sha' % s)).write_bytes((hashlib.sha256(text).hexdigest() + '\n').encode())
print('LOCAL', s, size, h.hexdigest(), 'seconds', round(time.time() - t, 1), 'job', hashlib.sha256(text).hexdigest(), flush=True)
