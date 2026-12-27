"""PC only. Negative control for the synthetic three-seed flow: the same script without the cache-folder variable.
It must fail in the first seed's model preparation the way HP07-a04 did. Counted replacement, new file.
usage: python -I -B make_nofix_01.py
"""
import hashlib
from pathlib import Path

D = Path(__file__).resolve().parent
H = lambda b: hashlib.sha256(b).hexdigest()
src = (D / 'trio_r2.sh').read_bytes()
assert H(src) == '3a528071fa5cb5756a3f6b5c20aa3da3433877179f95cb5f7e7f23010865fb20'
old = b", 'TORCHINDUCTOR_CACHE_DIR': '/tmp/torchinductor'}"
assert src.count(old) == 1 and src.count(b'TORCHINDUCTOR') == 1
out = src.replace(old, b"}")
with (D / 'trio_r2_nofix.sh').open('xb') as f:
    f.write(out)
print('trio_r2_nofix.sh', H(out), len(out))
