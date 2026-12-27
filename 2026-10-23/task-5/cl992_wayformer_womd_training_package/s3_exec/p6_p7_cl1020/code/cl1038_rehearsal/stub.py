"""Stand-in for ref_xy30.py, action_ledger.py and noise_r30.py: no model, no data; it shows itself on the stand-in card, sleeps, and writes HEADER.json and SEAL.json."""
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
    head = json.dumps(dict(seed=p['seed'], segment=p['segment'], peak_reserved_bytes=22024 * 2 ** 20)).encode()
    (out / 'HEADER.json').write_bytes(head)
    (out / 'SEAL.json').write_text(json.dumps(dict(status='sealed', files={'HEADER.json': dict(bytes=len(head), sha256=hashlib.sha256(head).hexdigest())})))
    os.chmod(str(out / 'SEAL.json'), 0o444)
with (root / 'RUNS.jsonl').open('a') as h:
    h.write(json.dumps(dict(seed=p['seed'], segment=p['segment'], name=name, start=t0, end=time.time(), allocator=os.environ.get('PYTORCH_CUDA_ALLOC_CONF'))) + '\n')
sys.exit(1 if bad else 0)
