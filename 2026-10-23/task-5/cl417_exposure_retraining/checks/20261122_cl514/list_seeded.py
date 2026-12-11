"""Listing for the 3.1b report: what the two formal runs recorded at seeding, and the source lines between seeding and model construction.

Saved files only.  It compares nothing, gives no verdict, and is not offered in place of the initial-weight comparison.

usage: python -I -B list_seeded.py"""
import base64, hashlib, json, sys

T5 = 'D:/Codex/2026-10-23/task-5/'
sys.stdout.reconfigure(encoding='utf-8', newline='\n')


def bound(rel, want):
    with open(T5 + rel, 'rb') as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        sys.exit('STOP: %s is %s' % (rel, got))
    print('input', rel, got)
    return data


man = {}
for ln in bound('cl117_port_entry/DELIVERY_MANIFEST_CL117.sha256', 'aa431b9fb3e9ef9fb5d74d17d84798c40cc6aa3400bacce162802656798d7464').decode('utf-8').splitlines():
    if ln.strip():
        h, n = ln.split(None, 1)
        man[n.lstrip('*').strip()] = h
blobs = {}
for ln in bound('cl417_exposure_retraining/checks/20261122_supp09_s3/records/v31/collected.txt',
                '3a0fcd8210b4231d8f6aced157558d8509c267dd6606b3c69bf46e89195a7fc8').decode('utf-8', 'replace').splitlines():
    if ln.startswith('BLOB|'):
        tag, digest, body = ln.split('|')[1:]
        blobs[tag] = base64.b64decode(body)
for tag in ('v2.events', 's2.events'):
    for ln in blobs[tag].decode('utf-8').splitlines():
        e = json.loads(ln)
        if e.get('kind') in ('seeded', 'device'):
            print('event', tag, json.dumps(e, sort_keys=True))
for rel, ranges in (('rev11/src/train_entry.py', ((68, 71), (685, 701), (715, 715), (845, 850))),
                    ('rev11/src/entry_determinism.py', ((77, 88),))):
    lines = bound('cl117_port_entry/' + rel, man[rel]).decode('utf-8').split('\n')
    for a, b in ranges:
        for i in range(a, b + 1):
            print('  %s:%d | %s' % (rel.split('/')[-1], i, lines[i - 1].rstrip()))
        print('  --')
print('listing_end')
