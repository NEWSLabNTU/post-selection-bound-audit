"""Print filled recovery artifact digests with their matching adjacent PASS receipts."""

import hashlib
import json
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
names = ['RECOVERY_ACCEPTANCE_PLAN_CL829.md', 'DELIVERY_CL829_WOMD_ATTRIBUTION_RECOVERY.md',
         'DELIVERY_CL829_WRITE_SCOPE_RECOVERY_PREP.md']
if sys.argv[1:] == ['--include-nuplan']:
    names.append('DELIVERY_CL829_NUPLAN_MEMBERSHIP_RECOVERY.md')
    names.append('DELIVERY_CL829_RECOVERY_CLOSEOUT.md')
elif sys.argv[1:]:
    raise ValueError('Unknown handover selection')
for name in names:
    path = HERE / name
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    receipts = []
    for candidate in HERE.glob('CLAIMS_' + path.stem + '*.txt'):
        text = candidate.read_text(encoding='utf-8')
        if text.rstrip().endswith('RESULT: PASS') and ('draft sha256 after fill: ' + digest) in text:
            receipts.append(candidate)
    if '{{NOW}}' in raw.decode('utf-8') or not receipts:
        raise ValueError('No exact filled-byte PASS receipt for ' + name)
    print('RECOVERY_HANDOVER', json.dumps({'path': str(path), 'sha256': digest, 'bytes': len(raw),
          'matching_receipts': [str(receipt) for receipt in receipts], 'result': 'PASS'}, sort_keys=True))
