"""Scans one shell script of this folder with the refusal patterns of ssh_log.py (via build241.scan); prints its digest.
  python -I -B scan_script.py <script name>   (research 11, 2026-12-22)"""
import hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build241

raw = (HERE / sys.argv[1]).read_bytes()
assert b'\r' not in raw
build241.scan(raw.decode('utf-8'))
print('SCAN_OK', sys.argv[1], hashlib.sha256(raw).hexdigest())
