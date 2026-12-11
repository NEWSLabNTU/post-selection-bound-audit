"""Bind the filled handover documents to their exact saved passing receipts."""
import hashlib
import json
from pathlib import Path

folder = Path(__file__).resolve().parent
for name in ('DELIVERY_CL829_CPU_RECOVERY_GPU_BOUNDARY_V2', 'DELIVERY_CL829_GPU_BOUNDARY_V2'):
    path = folder / (name + '.md')
    raw = path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    good = []
    for receipt in folder.glob('CLAIMS_' + name + '*.txt'):
        rows = receipt.read_text(encoding='utf-8-sig').splitlines()
        if rows[-1:] == ['RESULT: PASS'] and 'draft sha256 after fill: ' + sha in rows:
            good.append(receipt.name)
    if len(good) != 1 or b'{{NOW}}' in raw:
        raise ValueError('Missing exact PASS or unresolved fill')
    print('HANDOVER', json.dumps({'path': str(path), 'sha256': sha, 'receipt': good[0], 'result': 'PASS'}))
