"""Renders a diagnostic template of this folder with dryx.py embedded (research 11, 2026-12-22).
  python -I -B render_diag.py <template name> <output name>
Scans the result with the refusal patterns of ssh_log.py (via build241.scan) and prints the digests."""
import base64, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build241

tpl = (HERE / sys.argv[1]).read_bytes().decode('utf-8')
assert tpl.count('__DRYX_B64__') == 1 and '\r' not in tpl
dryx = (HERE / 'dryx.py').read_bytes()
text = tpl.replace('__DRYX_B64__', base64.b64encode(dryx).decode('ascii'))
build241.scan(text)
(HERE / sys.argv[2]).write_bytes(text.encode('utf-8'))
print('dryx', hashlib.sha256(dryx).hexdigest())
print('template', hashlib.sha256(tpl.encode('utf-8')).hexdigest())
print('script', hashlib.sha256(text.encode('utf-8')).hexdigest())
