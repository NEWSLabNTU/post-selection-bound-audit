"""Print the filled dispatch digest after checking its exact adjacent receipt."""
import hashlib
from pathlib import Path

root = Path(__file__).resolve().parent
p = root / 'DISPATCH_CL770_REAL_ENTRY_INTEGRATION_01.md'
r = root / ('CLAIMS_' + p.stem + '.txt')
lines = r.read_text(encoding='utf-8-sig').splitlines()
h = hashlib.sha256(p.read_bytes()).hexdigest()
assert lines[-1] == 'RESULT: PASS'
assert lines[1] == 'draft sha256 after fill: ' + h
assert '{{NOW}}' not in p.read_text(encoding='utf-8')
print('HANDOVER', p, h)
