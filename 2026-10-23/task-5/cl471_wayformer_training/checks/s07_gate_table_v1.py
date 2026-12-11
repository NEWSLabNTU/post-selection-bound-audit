"""CL471 start, step 0 addition: every file in the approval table of the gate ruling still has the SHA approved there.
The table is read from the ruling file itself (pinned by the SHA the user sent)."""
import datetime
import hashlib
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
GATE = H.parent / 'cl508_cl471_s06_gate/GATE_CL471_S06_AND_RULINGS.md'
GATE_SHA = 'b755f6cc1f728ae3c4c6f76652cce22c43d19f236541d2c15d8be22fef035958'
data = GATE.read_bytes()
print('CHECKED_AT', datetime.datetime.now().astimezone().isoformat(timespec='seconds'))
if hashlib.sha256(data).hexdigest() != GATE_SHA:
    print('DO_NOT_SEND the ruling file differs')
    sys.exit(3)
rows = re.findall(r'^\| `((?:remote|checks)\\[^`]+)` \| `([0-9a-f]{64})` \|', data.decode('utf-8'), re.M)
bad = 0
for path, want in rows:
    got = hashlib.sha256((H / path.replace('\\', '/')).read_bytes()).hexdigest()
    print('%s %s %s' % ('OK  ' if got == want else 'DIFF', got, path))
    bad += got != want
print('rows=%d differences=%d' % (len(rows), bad))
if len(rows) != 8 or bad:
    print('DO_NOT_SEND')
    sys.exit(3)
print('APPROVED_BYTES')
