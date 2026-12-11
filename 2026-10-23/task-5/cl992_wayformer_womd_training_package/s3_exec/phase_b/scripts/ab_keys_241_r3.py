# r3 of ab_keys_241.py (r1 0b0e0829... ran twice and was stopped; r2 0c966602... was recorded and never ran; both stay
# as delivered).  CL992-S3 phase B step 7 (P8), the AutoBot side.
# Why: r1 read root training-00008 through h5py record by record; on 241 (cache on /dev/sdb, rotational) that is many
# small random reads (/proc at 23:05:40: state D, 113,598,464 B from disk in 341 s, no root finished in over 6 min),
# so 100 roots would have taken over 10 h.  r3 reads each 0.h5 once, sequentially, in 16 MiB pieces, at most RATE
# bytes per second (the 100 files hold 332,879,391,161 B: about 1.9 h at 50 MB/s, inside the estimated step-6 time on
# 142, so the cap costs the P8 schedule nothing and leaves the shared disk to its other readers), into memory (largest
# file 3,703,850,103 B; MemAvailable 94,408,468 kB at 23:08:08), and hands the bytes to the same deployed function,
# s3checks_r2.h5_identity_rows, as a file-like object (h5py opens Python file objects).  Rows, their order and their
# format are r1's.  No file is written on 241 (owner 2026-12-07 22:47); rows go to stdout.
# stderr: the digest of the s3checks_r2.py imported, per root a count line (records, unmappable, bytes, read and parse
# seconds), and ABKEYS_DONE with the number of roots given.  Read-only: python -I -B, files opened read-only.
# usage (241, program on stdin): python -I -B - CODE_DIR CACHE_DIR RATE_BYTES_PER_S SHARD [SHARD ...]
import hashlib, io, json, os, sys, time

code, cache, rate, shards = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4:]
mod = code.rstrip('/') + '/s3checks_r2.py'
with open(mod, 'rb') as f:
    sys.stderr.write('ABKEYS_MODULE %s sha256=%s\n' % (mod, hashlib.sha256(f.read()).hexdigest()))
sys.path.insert(0, code)
import s3checks_r2 as C  # noqa: E402

PIECE = 16 * 1024 * 1024
total = bad = 0
for s in shards:
    rid = 'training-' + s
    t0 = time.monotonic()
    with open(cache.rstrip('/') + '/' + rid + '/0.h5', 'rb', buffering=0) as f:
        size = os.fstat(f.fileno()).st_size
        buf = bytearray(size)
        mv = memoryview(buf)
        off = 0
        while off < size:
            k = f.readinto(mv[off:off + PIECE])
            if not k:
                break
            off += k
            ahead = off / rate - (time.monotonic() - t0)
            if ahead > 0:
                time.sleep(ahead)
        mv.release()
    if off != size:
        sys.stderr.write('ABKEYS_SHORT_READ %s read=%d size=%d\n' % (rid, off, size))
        sys.exit(5)
    t1 = time.monotonic()
    src = io.BytesIO(buf)
    del buf
    n = miss = 0
    for row in C.h5_identity_rows(src, rid):
        sys.stdout.write(json.dumps(row, sort_keys=True) + '\n')
        n += 1
        if not row.get('scenario_id') or row.get('center_objects_id') in (None, ''):
            miss += 1
    del src
    total += n
    bad += miss
    sys.stderr.write('ABKEYS_ROOT %s records=%d unmappable=%d bytes=%d read_s=%.1f parse_s=%.1f\n' % (
        rid, n, miss, size, t1 - t0, time.monotonic() - t1))
    sys.stderr.flush()
sys.stdout.flush()
sys.stderr.write('ABKEYS_DONE roots=%d records=%d unmappable=%d\n' % (len(shards), total, bad))
