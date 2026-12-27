"""Scans one shell script of THIS folder that holds exactly one kill -TERM "$p" (sent with ssh_log.py --allow-term-own):
removes that one form, as ssh_log.py does with that flag, then applies the refusal patterns (ndp_s5_port/l241/build241.scan);
prints SCAN_OK and the digest.  usage: python -I -B scan_term_01.py <script name>   (research 11, 2026-12-24)"""
import hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'ndp_s5_port' / 'l241'))
import build241

raw = (HERE / sys.argv[1]).read_bytes()
assert b'\r' not in raw
text = raw.decode('utf-8')
assert text.count('kill') == text.count('kill -TERM "$p"') == 1, 'exactly one signal form'
build241.scan(text.replace('kill -TERM "$p"', ''))
print('SCAN_OK', sys.argv[1], hashlib.sha256(raw).hexdigest())
