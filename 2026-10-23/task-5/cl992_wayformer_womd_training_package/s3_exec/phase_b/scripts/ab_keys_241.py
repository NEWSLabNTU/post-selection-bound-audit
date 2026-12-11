# CL992-S3 phase B step 7 (P8), the AutoBot side: identity rows of the 100 AutoBot training roots on 241, printed to
# stdout and never written to a file on 241 (owner 2026-12-07 22:47: write only this task's womd_v1 directory; the rows
# are streamed through the PC into 142 womd_v1/p8 by p8_inputs_relay.sh).  Each row is the output of the deployed
# s3checks_r2.h5_identity_rows (the function behind `s3checks_r2.py extract-keys`, phase A acceptance plan row P8:
# extract-keys under 241 env_stage0 h5py), written as json.dumps(row, sort_keys=True) like extract-keys does.
# stderr: the digest of the s3checks_r2.py imported, one count line per root, and a final ABKEYS_DONE line.
# Read-only: run with python -I -B (no bytecode written); opens the 0.h5 files read-only through h5py.
# usage (241, program on stdin): python -I -B - CODE_DIR CACHE_DIR SHARD [SHARD ...]
import hashlib, json, sys

code, cache, shards = sys.argv[1], sys.argv[2], sys.argv[3:]
mod = code.rstrip('/') + '/s3checks_r2.py'
with open(mod, 'rb') as f:
    sys.stderr.write('ABKEYS_MODULE %s sha256=%s\n' % (mod, hashlib.sha256(f.read()).hexdigest()))
sys.path.insert(0, code)
import s3checks_r2 as C  # noqa: E402

total = bad = 0
for s in shards:
    rid = 'training-' + s
    n = miss = 0
    for row in C.h5_identity_rows(cache.rstrip('/') + '/' + rid + '/0.h5', rid):
        sys.stdout.write(json.dumps(row, sort_keys=True) + '\n')
        n += 1
        if not row.get('scenario_id') or row.get('center_objects_id') in (None, ''):
            miss += 1
    total += n
    bad += miss
    sys.stderr.write('ABKEYS_ROOT %s records=%d unmappable=%d\n' % (rid, n, miss))
    sys.stderr.flush()
sys.stdout.flush()
sys.stderr.write('ABKEYS_DONE roots=%d records=%d unmappable=%d\n' % (len(shards), total, bad))
