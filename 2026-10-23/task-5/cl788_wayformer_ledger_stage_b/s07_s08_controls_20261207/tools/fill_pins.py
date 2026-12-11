"""Fill @@TOKEN@@ pins of a derived .template with the sha256 of named files; writes the final file (must not exist).

Usage: fill_pins.py <template> <output> TOKEN=<file> [TOKEN=<file> ...]
"""
from pathlib import Path
from hashlib import sha256
import sys

template, output, pairs = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]
text = template.read_bytes().decode('utf-8')
filled = {}
for pair in pairs:
    token, path = pair.split('=', 1)
    token = '@@' + token + '@@'
    n = text.count(token)
    if n < 1:
        raise ValueError('token absent: ' + token)
    value = sha256(Path(path).read_bytes()).hexdigest()
    text = text.replace(token, value)
    filled[token] = (path, value, n)
if '@@' in text:
    raise ValueError('unfilled token remains')
with output.open('x', encoding='utf-8', newline='') as f:
    f.write(text)
for token, (path, value, n) in filled.items():
    print('FILLED', token, value, 'x%d' % n, 'from', path)
print('OUTPUT', output, sha256(output.read_bytes()).hexdigest())
