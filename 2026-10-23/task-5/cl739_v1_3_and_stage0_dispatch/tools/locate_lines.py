"""CL739 own tooling: print file:line of the first line containing each anchor (exact substring), plus file SHA-256.
usage: python -I -B tools/locate_lines.py CODE_DIR ANCHORS_TSV   (TSV: key<TAB>relative file<TAB>substring)"""
import hashlib
import os
import sys

root, spec = sys.argv[1], sys.argv[2]
missing = 0
for ln in open(spec, encoding='utf-8'):
    if not ln.strip() or ln.startswith('#'):
        continue
    key, rel, sub = ln.rstrip('\n').split('\t')
    p = os.path.join(root, rel)
    lines = open(p, encoding='utf-8').read().splitlines()
    hits = [i + 1 for i, x in enumerate(lines) if sub in x]
    sha = hashlib.sha256(open(p, 'rb').read()).hexdigest()[:8]
    if not hits:
        missing += 1
        print('%s\t%s\tMISSING\t%s' % (key, rel, sub))
    else:
        print('%s\t%s:%d\t(%d hits; file %s)\t%s' % (key, rel, hits[0], len(hits), sha, sub))
print('missing=%d' % missing)
sys.exit(1 if missing else 0)
