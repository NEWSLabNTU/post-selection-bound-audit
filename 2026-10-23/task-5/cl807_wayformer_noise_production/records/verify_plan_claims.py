"""Check every `sha` claim in a document's ```claims block against the file it names (paths relative to task-5).
Prints one line per claim with the observed digest, then the document's own digest.
usage: python -B verify_plan_claims.py DOCUMENT
"""
from hashlib import sha256
from pathlib import Path
import re
import sys

T5 = Path(__file__).resolve().parents[2]
doc = Path(sys.argv[1])
raw = doc.read_bytes()
block = re.search(r'```claims\n(.*?)```', raw.decode('utf-8'), re.S)
if block is None:
    raise SystemExit('no claims block')
bad = 0
rows = [r for r in block.group(1).splitlines() if r.strip()]
for row in rows:
    cid, kind, rel, want = [p.strip() for p in row.split('|')]
    path = T5 / rel
    got = sha256(path.read_bytes()).hexdigest() if path.is_file() else 'MISSING'
    ok = kind == 'sha' and got == want
    bad += not ok
    print(cid, 'MATCH' if ok else 'DIFFERS', rel, got)
print('CLAIMS', len(rows), 'DIFFERING', bad)
print('DOCUMENT', doc.name, sha256(raw).hexdigest(), len(raw))
print('RESULT', 'PASS' if bad == 0 and rows else 'FAIL')
sys.exit(0 if bad == 0 and rows else 1)
