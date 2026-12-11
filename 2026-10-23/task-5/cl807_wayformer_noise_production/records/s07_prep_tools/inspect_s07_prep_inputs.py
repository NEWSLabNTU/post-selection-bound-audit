r"""CL807 seed 07, dispatch 46d78c38 section 6, owner ruling 2026-12-07 (scope note option 1): read-only inspection of
seed 06's NAS binding, NAS copy receipt and MTR binding on the PC. For each it checks the digest and prints the top-level
keys. For the receipt it prints every value except the 'files' list, of which it prints only the count. It also checks
whether json.dumps(indent=2) of the parsed document reproduces the bytes exactly, and which encoding options are needed.
Writes nothing.
usage: python -I -B inspect_s07_prep_inputs.py
"""
from hashlib import sha256
import json
from pathlib import Path

TASK = Path(__file__).resolve().parents[2]
FILES = {
    'NAS_INPUT_BINDING_S06_r1.json': '623a916e127b23997522e5463b2441dc1a54faa0ddf8bbaa46250585025ef485',
    'NAS_COPY_RECEIPT_S06.json': '0d68a41a337585908ce22614c5cee58d853effb636d8053fab0b3cf5a7953671',
    'MTR_WATCH_BINDING_S06_RECORD_r4.json': '830217cda859eca08658a62ab200aaa15c2701d384f15600ccb39e86e62b3c78',
}
for name, want in FILES.items():
    raw = (TASK / name).read_bytes()
    got = sha256(raw).hexdigest()
    print('FILE', name, 'sha256', got, 'MATCH' if got == want else 'DIFFERS', 'bytes', len(raw))
    doc = json.loads(raw)
    print('  keys(order)', list(doc))
    for opts in (dict(indent=2), dict(indent=2, ensure_ascii=False), dict(indent=2, sort_keys=True),
                 dict(indent=2, sort_keys=True, ensure_ascii=False)):
        for tail in (b'', b'\n'):
            if json.dumps(doc, **opts).encode('utf-8') + tail == raw:
                print('  reproduces with', opts, 'trailing_newline', tail == b'\n')
    if name.startswith('NAS_COPY'):
        for k, v in doc.items():
            print('  ', k, '=', (f'list of {len(v)}' if k == 'files' else json.dumps(v, ensure_ascii=False)))
