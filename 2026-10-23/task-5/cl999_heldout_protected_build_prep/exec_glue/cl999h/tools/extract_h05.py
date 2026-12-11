"""CL999H supplement 01 on the PC: decode the hex blocks of the h05 console record into files and check them.

usage: python -I -B extract_h05.py CONSOLE OUTDIR EXPECTED_COUNT
  CONSOLE   the saved stdout of the h05 call (blocks '=====BEGIN <name> <sha256> <bytes>=====', hex lines,
            '=====END <name> <hextext sha256>=====')
  OUTDIR    exec_glue/cl999h/summaries; files are written as OUTDIR/<name> (registered/..., supplementary/..., the two
            manifests at the top); a file that already exists is refused
For every block: the hex text digest must equal the END line, the decoded bytes must have the BEGIN digest and size.
Then: each fetched file named in a fetched manifest must have that manifest's digest; every fetched file is scanned
with the #6759 deciding classes (must be 0). Prints names, sizes, digests and counts only; never content.
Exit 0 only if all checks pass and the block count equals EXPECTED_COUNT.
"""
import hashlib
import json
import os
import re
import sys

src, outdir, expected = sys.argv[1], sys.argv[2], int(sys.argv[3])
lines = open(src, encoding='utf-8', newline='').read().splitlines()
BEGIN = re.compile(r'^=====BEGIN (\S+) ([0-9a-f]{64}) (\d+)=====$')
DECIDING = [re.compile(p) for p in (rb'(?<![0-9.])[0-9]{16}(?![0-9])',
                                    rb'[0-9]{4}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+',
                                    rb'[0-9]{4}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+', rb'veh-[0-9]', rb'\|[0-9]{16}\|')]
bad, got = 0, {}
i = 0
while i < len(lines):
    m = BEGIN.match(lines[i])
    if not m:
        i += 1
        continue
    name, want, size = m.group(1), m.group(2), int(m.group(3))
    if '..' in name.split('/') or name.startswith('/') or name in got:
        print('STOP: bad or repeated name'); sys.exit(2)
    j = i + 1
    while j < len(lines) and not lines[j].startswith('=====END '):
        j += 1
    end = re.match(r'^=====END (\S+) ([0-9a-f]{64})=====$', lines[j]) if j < len(lines) else None
    if not end or end.group(1) != name:
        print('STOP: no END for %s' % name); sys.exit(2)
    text = '\n'.join(lines[i + 1:j])
    tsha = hashlib.sha256(text.encode('ascii')).hexdigest()
    data = bytes.fromhex(''.join(lines[i + 1:j]))
    sha = hashlib.sha256(data).hexdigest()
    ok = tsha == end.group(2) and sha == want and len(data) == size
    bad += not ok
    path = os.path.join(outdir, *name.split('/'))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'xb') as f:
        f.write(data)
    with open(path, 'rb') as f:
        disk = hashlib.sha256(f.read()).hexdigest()
    ok2 = disk == want
    bad += not ok2
    got[name] = disk
    print('FILE %s bytes %d sha256 %s hextext %s decoded %s on_disk %s' % (
        name, len(data), disk, 'MATCH' if tsha == end.group(2) else 'MISMATCH',
        'MATCH' if sha == want and len(data) == size else 'MISMATCH', 'MATCH' if ok2 else 'MISMATCH'))
    i = j + 1
print('BLOCKS %d expected %d' % (len(got), expected))
bad += len(got) != expected

checked = 0
for man in ('registered_manifest.json', 'supplementary_manifest.json'):
    if man not in got:
        print('MANIFEST %s not fetched' % man); bad += 1
        continue
    entries = json.load(open(os.path.join(outdir, man), encoding='utf-8'))
    for rel, want in sorted(entries.items()):
        if rel in got:
            checked += 1
            same = got[rel] == want
            bad += not same
            print('AGAINST_MANIFEST %s %s' % (rel, 'MATCH' if same else 'MISMATCH'))
        else:
            print('AGAINST_MANIFEST %s not fetched' % rel)
print('AGAINST_MANIFEST checked %d' % checked)

hits_total = 0
for name in sorted(got):
    with open(os.path.join(outdir, *name.split('/')), 'rb') as f:
        data = f.read()
    hits = sum(len(rx.findall(data)) for rx in DECIDING)
    hits_total += hits
    print('SCAN %s deciding %d' % (name, hits))
bad += hits_total != 0
print('SCAN total deciding %d' % hits_total)
print('RESULT %s' % ('PASS' if bad == 0 else 'FAIL (%d)' % bad))
sys.exit(0 if bad == 0 else 1)
