"""CL800 step 5 (own check): decodes the saved stdout of remote/s800_fetch.sh (base64 gzip tar) into a NEW directory,
refusing absolute or '..' member paths and any member that is not a regular file, then compares the SHA-256 of every
extracted file with the list the server printed on stderr ("SHA <hash>  <path>"): same set of paths, same hashes.
Writes FETCH_SHA256_LOCAL.txt and FETCH_SHA256_REMOTE.txt beside the extracted tree.  Refuses to reuse an existing dir.
Opens no file's content beyond hashing it.
usage: python -I -B unpack_fetch.py SSH_DIR OUT_DIR"""
import base64
import hashlib
import io
import os
import sys
import tarfile

sys.stdout.reconfigure(encoding='utf-8')
sd, out = sys.argv[1:3]
if os.path.exists(out):
    sys.exit('refusing to reuse %s' % out)
raw = open(os.path.join(sd, 'stdout.txt'), 'rb').read()
data = base64.b64decode(b''.join(raw.split()), validate=True)
remote = {}
for ln in open(os.path.join(sd, 'stderr.txt'), encoding='utf-8'):
    if ln.startswith('SHA '):
        h, p = ln[4:].rstrip('\n').split('  ', 1)
        remote[p] = h
bad = 0
os.makedirs(os.path.join(out, 'real_v13'))
root = os.path.join(out, 'real_v13')
with tarfile.open(fileobj=io.BytesIO(data), mode='r:gz') as t:
    for m in t.getmembers():
        n = m.name
        if n.startswith('/') or '..' in n.split('/') or not m.isfile():
            print('REFUSED member %r' % n)
            bad += 1
            continue
        dst = os.path.join(root, *n.split('/'))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, 'wb') as f:
            f.write(t.extractfile(m).read())
local = {}
for dp, _, fs in os.walk(root):
    for f in fs:
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, root).replace(os.sep, '/')
        local[rel] = hashlib.sha256(open(p, 'rb').read()).hexdigest()
with open(os.path.join(out, 'FETCH_SHA256_LOCAL.txt'), 'w', encoding='utf-8', newline='\n') as f:
    for k in sorted(local):
        f.write('%s  %s\n' % (local[k], k))
with open(os.path.join(out, 'FETCH_SHA256_REMOTE.txt'), 'w', encoding='utf-8', newline='\n') as f:
    for k in sorted(remote):
        f.write('%s  %s\n' % (remote[k], k))


def check(name, obs, exp):
    global bad
    ok = obs == exp
    bad += not ok
    print('CHECK %s observed=%s expected=%s %s' % (name, obs, exp, 'PASS' if ok else 'FAIL'))


check('n_files_local_eq_remote', len(local), len(remote))
check('paths_only_local', sorted(set(local) - set(remote))[:10], [])
check('paths_only_remote', sorted(set(remote) - set(local))[:10], [])
check('hash_mismatches', sorted(k for k in local if k in remote and local[k] != remote[k])[:10], [])
check('no_npy', [k for k in local if k.endswith('.npy')], [])
check('key_files_present', [k for k in ('driver_rc.txt', 'run/driver/selection_record.json', 'run/readout/readout.json',
                                         'run/identity_check.json') if k not in local], [])
for k in ('driver_rc.txt', 'run/driver/selection_record.json', 'run/readout/readout.json', 'run/identity_check.json'):
    print('SHA256 %s %s' % (local.get(k), k))
print('SHA256 %s FETCH_SHA256_LOCAL.txt' % hashlib.sha256(open(os.path.join(out, 'FETCH_SHA256_LOCAL.txt'), 'rb').read()).hexdigest())
print('RESULT=%s' % ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
