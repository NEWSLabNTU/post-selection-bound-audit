"""Shapes of M_X v2's saved v31 blobs, for writing the M_Y post-start check.  Prints; judges nothing.  Reads the pinned saved record only.

usage: python -I -B show_v31_shapes.py"""
import base64, hashlib, json, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
PATH = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_supp09_s3/records/v31/collected.txt'
with open(PATH, 'rb') as f:
    raw = f.read()
if hashlib.sha256(raw).hexdigest() != '3a0fcd8210b4231d8f6aced157558d8509c267dd6606b3c69bf46e89195a7fc8':
    sys.exit('STOP: v31 record')
blobs = {}
for ln in raw.decode('utf-8', 'replace').splitlines():
    if ln.startswith(('BLOB|', 'HEAD|')):
        k, d, b = ln.split('|')[1:]
        blobs[k] = base64.b64decode(b)
for k in sorted(blobs):
    print('BLOB', k, len(blobs[k]))
print('START_GPU', repr(blobs['v2.start_gpu'].decode()))
for k in ('v2.run_record', 's2.run_record'):
    r = json.loads(blobs[k])
    print(k, sorted(r))
    print('  source_sha256 keys', len(r['source_sha256']), sorted(r['source_sha256']))
    print('  env_whitelist', json.dumps(r.get('env_whitelist'))[:700])
for k in ('v2.events', 's2.events'):
    print('EVENTS', k)
    for ln in blobs[k].decode().splitlines():
        e = json.loads(ln)
        print('  %s keys=%s %s' % (e.get('kind'), sorted(e), json.dumps(e)[:400] if e.get('kind') == 'seeded' else ''))
for ln in blobs['v2.jobout'].decode('utf-8', 'replace').splitlines():
    e = json.loads(ln)
    print('JOBOUT', e.get('section'), sorted(e))
print('LINEAGE', json.loads(blobs['v2.lineage']))
