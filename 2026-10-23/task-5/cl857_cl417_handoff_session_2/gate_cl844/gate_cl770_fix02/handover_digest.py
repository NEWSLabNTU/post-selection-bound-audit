"""Print the exact filled gate digest only when its adjacent receipt passes."""
import hashlib
from pathlib import Path

root = Path(__file__).resolve().parent
draft = root / 'GATE_CL770_FIX02.md'
receipt = root / ('CLAIMS_' + draft.stem + '.txt')
lines = receipt.read_text(encoding='utf-8-sig').splitlines()
actual = hashlib.sha256(draft.read_bytes()).hexdigest()
assert lines[-1] == 'RESULT: PASS'
assert lines[1] == 'draft sha256 after fill: ' + actual
assert '{{NOW}}' not in draft.read_text(encoding='utf-8')
print('HANDOVER', str(draft), actual)
