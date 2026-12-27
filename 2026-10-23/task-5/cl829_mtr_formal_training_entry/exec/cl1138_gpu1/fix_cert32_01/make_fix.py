"""Writes cert_check.py from the installed version 099ad915: the same three lines zero32.py has had from the start. noise_curve.py reads sys.argv[3] as the seed
when it is imported; in cert_check.py argument 3 is the output folder. usage: python -I -B make_fix.py (in this folder; cert_check.py must not exist)"""
import hashlib
from pathlib import Path
raw = Path("cert_check_v1.py").read_bytes()
assert hashlib.sha256(raw).hexdigest() == "099ad915d0c06f06f05d7da0b75d0482a80077852492ac1f8c1d7aa8047a6300" and not Path("cert_check.py").exists()
old = b"import host_check\nimport noise_share as w\n"
new = b"argv, sys.argv = sys.argv, sys.argv[:1]   # noise_curve.py takes argument 3 for the seed when it is imported; without arguments it reads CURVE_SEED\nimport host_check\nimport noise_share as w\nsys.argv = argv\n"
assert raw.count(old) == 1
Path("cert_check.py").write_bytes(raw.replace(old, new))
print(hashlib.sha256(Path("cert_check.py").read_bytes()).hexdigest())
