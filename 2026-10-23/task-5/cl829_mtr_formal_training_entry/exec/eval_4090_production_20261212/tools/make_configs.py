"""payload/EVAL_FORMAL_118_GPU1.json = the accepted 118 config d0373c3c unchanged; _GPU0 = the same with CUDA_VISIBLE_DEVICES naming the other card."""
import hashlib
import json
from pathlib import Path
H = Path(__file__).resolve().parent.parent
raw = (H.parent / 'eval_4090_118_20261212/payload/EVAL_FORMAL_118.json').read_bytes()
assert hashlib.sha256(raw).hexdigest() == 'd0373c3cc703d9b4bb5bb94881fe95c037cbc3a283035169a791b483ef2745a0'
G1, G0 = b'GPU-911e7491-9515-5b40-860a-2a3e24c60be8', b'GPU-24d17003-cd42-7adc-fa80-2da689e6f151'
print('GPU1 uuid occurrences', raw.count(G1))
new = raw.replace(G1, G0)
a, b = json.loads(raw), json.loads(new)
assert raw.count(G1) == 1 and a['fields']['required_process_env']['value'].pop('CUDA_VISIBLE_DEVICES') == G1.decode() and b['fields']['required_process_env']['value'].pop('CUDA_VISIBLE_DEVICES') == G0.decode() and a == b
for n, d in (('GPU1', raw), ('GPU0', new)):
    p = H / 'payload' / ('EVAL_FORMAL_118_%s.json' % n)
    assert not p.exists()
    p.write_bytes(d)
    print(hashlib.sha256(d).hexdigest(), p.name)
