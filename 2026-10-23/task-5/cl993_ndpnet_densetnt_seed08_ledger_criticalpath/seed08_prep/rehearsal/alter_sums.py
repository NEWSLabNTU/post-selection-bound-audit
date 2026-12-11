"""Copy a deploy script with the digest line of ndp08_waiter.py in its sha256sum block changed (one hex digit).
Usage: python3 -B alter_sums.py <deploy in> <deploy out (new)>"""
import sys
from pathlib import Path

lines = Path(sys.argv[1]).read_text().split('\n')
hits = [i for i, x in enumerate(lines) if x.endswith('  ndp08_waiter.py') and len(x.split()[0]) == 64]
assert len(hits) == 1, hits
d = lines[hits[0]]
lines[hits[0]] = ('0' if d[0] != '0' else '1') + d[1:]
with open(sys.argv[2], 'x', newline='\n') as f:
    f.write('\n'.join(lines))
