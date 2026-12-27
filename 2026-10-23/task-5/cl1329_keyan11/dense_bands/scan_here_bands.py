"""Scans one shell script of THIS folder (ndp_t1/r4/l241) with the refusal patterns of ssh_log.py, through
ndp_s5_port/l241/build241.scan, as ndp_s5_port/l241/scan_script.py does for its own folder; prints SCAN_OK and the
digest.  usage: python -I -B scan_here_01.py <script name>   (research 11, 2026-12-23)"""
import hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "cl1329_keyan11" / "ndp_s5_port" / "l241"))
import build241

raw = (HERE / sys.argv[1]).read_bytes()
assert b'\r' not in raw
build241.scan(raw.decode('utf-8'))
print('SCAN_OK', sys.argv[1], hashlib.sha256(raw).hexdigest())
