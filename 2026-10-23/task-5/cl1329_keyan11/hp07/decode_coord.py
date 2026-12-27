"""Research 11, static only. Decode the administrative code embedded in an
installer text so it can be read on the PC. Usage:
python -B decode_coord.py <installer.sh> <output folder>
Writes each embedded file once (exclusive create) and prints name, size, SHA-256.
"""
import ast, base64, hashlib, os, sys
from pathlib import Path

def main(src, out):
    text = Path(src).read_text(encoding='utf-8')
    line = next(l for l in text.splitlines() if l.startswith('RAW'))
    raw = ast.literal_eval(line.split('=', 1)[1].strip())
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for name, (pin, encoded) in sorted(raw.items()):
        data = base64.b64decode(encoded, validate=True)
        got = hashlib.sha256(data).hexdigest()
        assert got == pin, name
        with open(out / name, 'xb') as f:
            f.write(data)
        print(name, len(data), got)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
