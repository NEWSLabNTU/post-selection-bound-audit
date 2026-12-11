"""CL436 supplement 11, T2: memory of a real read's release document at formal scale (locators and join maps).

Label-free: takes the rehearsal release's `locators` and `annotations.track_id_counts` (training-side IDs, paths, digests,
converter track counts), repeats them to the registered pre-native count under new 16-character IDs, and measures what
loading and holding that document costs a fresh process. Writes T/release_scaled.json and prints one JSON line.
"""
import hashlib
import json
import os
import subprocess
import sys


def status(key):
    with open('/proc/self/status', encoding='ascii', errors='replace') as f:
        for line in f:
            if line.startswith(key + ':'):
                return int(line.split()[1]) * 1024


if sys.argv[1:2] == ['--load']:
    before = status('VmRSS')
    with open(sys.argv[2], 'rb') as fh:                   # as verify_release: hash the file, then parse it
        digest = hashlib.sha256(fh.read()).hexdigest()
    with open(sys.argv[2], encoding='utf-8') as fh:
        doc = json.load(fh)
    print(json.dumps({'peak_increase': status('VmHWM') - before, 'held': status('VmRSS') - before,
                      'scenes': len(doc['locators']), 'file_bytes': os.path.getsize(sys.argv[2])}))
    sys.exit(0)

T = os.environ['S11_T']
with open(os.path.join(T, 'layout.json'), encoding='utf-8') as fh:
    n = json.load(fh)['prenative']
with open(os.path.join(T, 't1', 'rehearsal_real', 'release', 'positive', 'RELEASE.json'), encoding='utf-8') as fh:
    src = json.load(fh)
ids = sorted(src['locators'])
loc, counts = {}, {}
for i in range(n):
    sid, base = '%016x' % i, ids[i % len(ids)]
    loc[sid] = dict(src['locators'][base], scenario_id=sid, path='%s.%d' % (src['locators'][base]['path'], i))
    counts[sid] = src['annotations']['track_id_counts'][base]
path = os.path.join(T, 'release_scaled.json')
with open(path, 'x', encoding='utf-8') as fh:
    fh.write(json.dumps(dict(src, locators=loc, annotations=dict(src['annotations'], track_id_counts=counts)),
                        sort_keys=True))
p = subprocess.run([sys.executable, '-B', os.path.abspath(__file__), '--load', path], capture_output=True, text=True)
sys.stderr.write(p.stderr)
print(p.stdout.strip())
sys.exit(p.returncode)
