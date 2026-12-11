"""CL999H supplement 02 on the PC: decode the single policy.json block of the h06 console record and check it.

usage: python -I -B extract_h06.py CONSOLE SUMMARIES_DIR
Same block rules as extract_h05.py (hex text digest = END line; decoded digest and size = BEGIN line). Writes
SUMMARIES_DIR/registered/policy.json (must not exist). Then: its digest must equal the registered/policy.json entry of
the already fetched SUMMARIES_DIR/registered_manifest.json; the deciding scan classes must be 0. Prints names, sizes,
digests and counts only; never content. Exit 0 only if every check passes.
"""
import hashlib
import json
import os
import re
import sys

src, outdir = sys.argv[1:3]
lines = open(src, encoding='utf-8', newline='').read().splitlines()
DECIDING = [re.compile(p) for p in (rb'(?<![0-9.])[0-9]{16}(?![0-9])',
                                    rb'[0-9]{4}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+',
                                    rb'[0-9]{4}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+', rb'veh-[0-9]', rb'\|[0-9]{16}\|')]
NAME = 'registered/policy.json'
begins = [i for i, l in enumerate(lines) if l.startswith('=====BEGIN ')]
if len(begins) != 1:
    print('STOP: %d blocks, expected 1' % len(begins)); sys.exit(2)
i = begins[0]
m = re.match(r'^=====BEGIN (\S+) ([0-9a-f]{64}) (\d+)=====$', lines[i])
ends = [j for j, l in enumerate(lines) if l.startswith('=====END ')]
if not m or m.group(1) != NAME or len(ends) != 1 or ends[0] <= i:
    print('STOP: block form'); sys.exit(2)
j = ends[0]
end = re.match(r'^=====END (\S+) ([0-9a-f]{64})=====$', lines[j])
if not end or end.group(1) != NAME:
    print('STOP: END line form'); sys.exit(2)
text = '\n'.join(lines[i + 1:j])
tsha = hashlib.sha256(text.encode('ascii')).hexdigest()
data = bytes.fromhex(''.join(lines[i + 1:j]))
want, size = m.group(2), int(m.group(3))
ok_text, ok_dec = tsha == end.group(2), hashlib.sha256(data).hexdigest() == want and len(data) == size
if not (ok_text and ok_dec):
    print('STOP: hextext %s decoded %s; nothing written' % (ok_text, ok_dec)); sys.exit(1)
path = os.path.join(outdir, 'registered', 'policy.json')
with open(path, 'xb') as f:
    f.write(data)
with open(path, 'rb') as f:
    disk = hashlib.sha256(f.read()).hexdigest()
man = json.load(open(os.path.join(outdir, 'registered_manifest.json'), encoding='utf-8'))
ok_man = man.get(NAME) == disk
hits = sum(len(rx.findall(data)) for rx in DECIDING)
print('FILE %s bytes %d sha256 %s hextext MATCH decoded MATCH on_disk %s' % (NAME, len(data), disk,
                                                                            'MATCH' if disk == want else 'MISMATCH'))
print('AGAINST_MANIFEST %s %s' % (NAME, 'MATCH' if ok_man else 'MISMATCH'))
print('SCAN %s deciding %d' % (NAME, hits))
good = disk == want and ok_man and hits == 0
print('RESULT %s' % ('PASS' if good else 'FAIL'))
sys.exit(0 if good else 1)
