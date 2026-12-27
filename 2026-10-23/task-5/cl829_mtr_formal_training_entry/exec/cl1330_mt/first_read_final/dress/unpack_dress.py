"""Files of the label-free pass, out of the saved output of f03_fetch_dress.sh; each one's digest and size must be what 241 printed. Usage: unpack_dress.py <output> <new folder>"""
import sys
from base64 import b64decode
from hashlib import sha256
from pathlib import Path
O = Path(sys.argv[2]); O.mkdir()
x = Path(sys.argv[1]).read_text('utf-8').splitlines()
for i, l in enumerate(x):
    if l.startswith('FILE '):
        _, name, h, n = l.split(' ')
        b = b64decode(x[i + 1])
        if '/' in name or sha256(b).hexdigest() != h or len(b) != int(n): sys.exit('not what 241 holds: ' + name)
        (O / name).write_bytes(b); print(h, n, name)
