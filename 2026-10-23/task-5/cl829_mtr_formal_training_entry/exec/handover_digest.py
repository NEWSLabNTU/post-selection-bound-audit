"""Print the exact filled report digest after checking its adjacent PASS receipt."""

import hashlib
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
report = HERE / 'STOP_CL829_R2_STEP2_118_WRITE_SCOPE.md'
receipt = HERE / 'CLAIMS_STOP_CL829_R2_STEP2_118_WRITE_SCOPE.txt'
raw = report.read_bytes()
digest = hashlib.sha256(raw).hexdigest()
text = receipt.read_text(encoding='utf-8')
recorded = re.findall(r'draft sha256 after fill: ([0-9a-f]{64})', text)
if '{{NOW}}' in raw.decode('utf-8') or text.rstrip().splitlines()[-1] != 'RESULT: PASS' or recorded != [digest]:
    raise ValueError('Filled report and adjacent PASS receipt do not agree')
print('HANDOVER_FILE', str(report))
print('HANDOVER_SHA256', digest)
print('HANDOVER_RECEIPT', str(receipt))
print('HANDOVER_RESULT PASS')
