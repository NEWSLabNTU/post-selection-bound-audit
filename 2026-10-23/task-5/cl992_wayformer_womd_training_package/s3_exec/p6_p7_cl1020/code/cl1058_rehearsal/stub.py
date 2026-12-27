"""Stand-in for ref_xy30.py, action_ledger.py and noise_r30.py, as code/cl1038_rehearsal/stub.py, but with the header fields the real programs write:
the real ledger header has no "segment"; it has "kind" and "reference_seal_sha256" (code/p7g/action_ledger.py)."""
import hashlib
import json
import os
import sys
import time
from pathlib import Path

raw = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == sys.argv[2]
p = json.loads(raw)
out = Path(p['output'])
root = out.parent.parent
out.mkdir(parents=True)
t0 = time.time()
name = out.name
how = json.loads((root / 'how.json').read_text())
time.sleep(how['show'])
(root / 'card' / str(os.getpid())).write_text('')
time.sleep(how['special'].get(name, how['seconds']))
bad = name in how['fail']
if not bad:
    head = dict(seed=p['seed'], peak_reserved_bytes=22024 * 2 ** 20)
    if p['segment'] == 'actions':
        head.update(kind='formal full-action ledger', reference_seal_sha256=p['reference_seal_sha256'])
    elif p['segment'] != 'reference':
        head.update(segment=p['segment'])
    head = json.dumps(head).encode()
    (out / 'HEADER.json').write_bytes(head)
    (out / 'SEAL.json').write_text(json.dumps(dict(status='sealed', files={'HEADER.json': dict(bytes=len(head), sha256=hashlib.sha256(head).hexdigest())})))
    os.chmod(str(out / 'SEAL.json'), 0o444)
with (root / 'RUNS.jsonl').open('a') as h:
    h.write(json.dumps(dict(seed=p['seed'], segment=p['segment'], name=name, start=t0, end=time.time(), allocator=os.environ.get('PYTORCH_CUDA_ALLOC_CONF'))) + '\n')
sys.exit(1 if bad else 0)
