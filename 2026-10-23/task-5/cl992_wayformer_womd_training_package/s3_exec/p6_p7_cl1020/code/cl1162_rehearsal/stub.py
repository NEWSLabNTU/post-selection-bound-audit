"""Stand-in for ref_xy30.py, action_ledger.py and noise_r30.py.  It runs out of memory when the other users' processes in others.txt leave less than it needs
(32150 - 22670 = 9480 MiB), with torch's own exception class.  how.json: seconds per folder name; fail: folder name -> value | oom | seal_then_oom (after half its time)."""
import hashlib
import json
import os
import sys
import time
import traceback
from pathlib import Path

raw = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == sys.argv[2]
p = json.loads(raw)
out = Path(p['output'])
root, name = Path(sys.argv[1]).resolve().parents[1], out.name             # the waiter's side: the sets lie elsewhere (CL1162)
out.mkdir(parents=True)
(out / 'START.json').write_text(json.dumps(dict(pid=os.getpid(), params_sha256=sys.argv[2])))
how = json.loads((root / 'how.json').read_text())
t0, error = time.time(), None
seconds, fail = how['special'].get(name, how['seconds']), how['fail'].get(name)
(root / 'card' / str(os.getpid())).write_text('')


def oom():
    import torch
    return torch.OutOfMemoryError('CUDA out of memory. Tried to allocate 2.00 GiB. GPU 0 has a total capacity of 31.36 GiB of which 1.02 GiB is free. Stand-in.')


def seal():
    head = dict(seed=p['seed'], peak_reserved_bytes=22024 * 2 ** 20)
    if p['segment'] == 'actions':
        head.update(kind='formal full-action ledger', reference_seal_sha256=p['reference_seal_sha256'])
    elif p['segment'] != 'reference':
        head.update(segment=p['segment'])
    head = json.dumps(head).encode()
    (out / 'HEADER.json').write_bytes(head)
    (out / 'SEAL.json').write_text(json.dumps(dict(status='sealed', files={'HEADER.json': dict(bytes=len(head), sha256=hashlib.sha256(head).hexdigest())})))
    os.chmod(str(out / 'SEAL.json'), 0o444)


try:
    while time.time() - t0 < seconds:
        if sum(int(x.split()[1]) for x in (root / 'others.txt').read_text().splitlines()) > 32150 - 22670:
            raise oom()
        if fail and time.time() - t0 > seconds / 2:
            if fail == 'seal_then_oom':
                seal()
            raise ValueError('a stand-in fault that has nothing to do with memory') if fail == 'value' else oom()
        time.sleep(.05)
    seal()
except BaseException as e:
    error = type(e).__name__
    (out / 'FAILED.json').write_text(json.dumps(dict(type=error, message=str(e), trace=traceback.format_exc())))
    raise
finally:
    (root / 'card' / str(os.getpid())).unlink()
    with (root / 'RUNS.jsonl').open('a') as h:
        h.write(json.dumps(dict(seed=p['seed'], segment=p['segment'], name=name, start=t0, end=time.time(), error=error, params_sha256=sys.argv[2],
                                program=str(Path(__file__).resolve()), allocator=os.environ.get('PYTORCH_CUDA_ALLOC_CONF'))) + '\n')
