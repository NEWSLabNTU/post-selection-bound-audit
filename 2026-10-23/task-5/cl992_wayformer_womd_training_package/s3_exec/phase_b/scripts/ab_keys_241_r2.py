# r2 of ab_keys_241.py (0b0e0829..., which stays as delivered): CL992-S3 phase B step 7 (P8), the AutoBot side.
# Why r2: attempt 1 (2026-12-07 22:59-23:07) read root training-00008 through h5py record by record; on 241 that is
# many small random reads (/proc at 23:05:40: state D, 113,598,464 B read from disk in 341 s, no root finished in over
# 6 min), so 100 roots would have taken over 10 h.  r2 reads each 0.h5 once sequentially into memory (one read call
# per file, no file written) and hands the bytes to the same deployed function, s3checks_r2.h5_identity_rows, as a
# file-like object (h5py opens Python file objects); rows, their order and their format are those of r1.
# Identity rows of the 100 AutoBot training roots go to stdout and never to a file on 241 (owner 2026-12-07 22:47);
# p8_inputs_relay_r2.sh streams them through the PC into 142 womd_v1/p8.
# stderr: the digest of the s3checks_r2.py imported, per root a count line with the bytes read and the read and parse
# seconds, and a final ABKEYS_DONE line.  Read-only: python -I -B (no bytecode written); files opened read-only.
# usage (241, program on stdin): python -I -B - CODE_DIR CACHE_DIR SHARD [SHARD ...]
import hashlib, io, json, sys, time

code, cache, shards = sys.argv[1], sys.argv[2], sys.argv[3:]
mod = code.rstrip('/') + '/s3checks_r2.py'
with open(mod, 'rb') as f:
    sys.stderr.write('ABKEYS_MODULE %s sha256=%s\n' % (mod, hashlib.sha256(f.read()).hexdigest()))
sys.path.insert(0, code)
import s3checks_r2 as C  # noqa: E402

total = bad = 0
for s in shards:
    rid = 'training-' + s
    t0 = time.monotonic()
    with open(cache.rstrip('/') + '/' + rid + '/0.h5', 'rb', buffering=0) as f:
        data = f.read()
    t1 = time.monotonic()
    nbytes = len(data)
    n = miss = 0
    for row in C.h5_identity_rows(io.BytesIO(data), rid):
        sys.stdout.write(json.dumps(row, sort_keys=True) + '\n')
        n += 1
        if not row.get('scenario_id') or row.get('center_objects_id') in (None, ''):
            miss += 1
    del data
    total += n
    bad += miss
    sys.stderr.write('ABKEYS_ROOT %s records=%d unmappable=%d bytes=%d read_s=%.1f parse_s=%.1f\n' % (
        rid, n, miss, nbytes, t1 - t0, time.monotonic() - t1))
    sys.stderr.flush()
sys.stdout.flush()
sys.stderr.write('ABKEYS_DONE roots=%d records=%d unmappable=%d\n' % (len(shards), total, bad))
