"""Scan a 241 script with the ssh_log DENY and rm rules (research 11, 2026-12-25; PC only, reads only).
usage: python -I -B scan_sh_01.py <script>"""
import hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'ndp_s5_port' / 'l241'))
import build241

b = Path(sys.argv[1]).read_bytes()
assert b'\r' not in b, 'CR in script'
build241.scan(b.decode('utf-8'))
print('SCAN_OK', Path(sys.argv[1]).name, hashlib.sha256(b).hexdigest(), len(b))
