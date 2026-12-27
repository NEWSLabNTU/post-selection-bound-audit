"""Every line of the 80 files of the program that speaks of ties, duplicates or equal forecasts, and every line of the wrapper that stopped the NDPNet read.
Observed lines are printed; what must be seen: the wrapper's own two lines, and no such rule among the lines of the program. Usage: tie_words.py <PROGRAMS json> <code> <wrappers.py>"""
import json, re, sys
from hashlib import sha256
from pathlib import Path
listed, code, wrap = json.loads(Path(sys.argv[1]).read_text('utf-8')), Path(sys.argv[2]), Path(sys.argv[3])
files = sorted(p for p in code.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
print('files', len(files), 'wrapper', sha256(wrap.read_bytes()).hexdigest())
word = re.compile(r'\bties?\b|\btied\b|duplicat|identical|positive tie|wrappers', re.I)
n = 0
for p in files:
    if p.suffix != '.py':
        continue
    for i, x in enumerate(p.read_bytes().decode('utf-8').splitlines(), 1):
        if word.search(x):
            stops = bool(re.search(r'\braise\b|\bneed\(|\bcheck\(|\bassert\b|sys\.exit', x))
            n += 1
            print('%s:%d%s | %s' % (p.relative_to(code).as_posix(), i, ' STOPS' if stops else '', x.strip()[:190]))
print('lines', n)
for i, x in enumerate(wrap.read_bytes().decode('utf-8').splitlines(), 1):
    if re.search(r'positive tie|n_tie|tie', x) and (i in range(350, 430)):
        print('WRAPPER %d | %s' % (i, x.strip()[:190]))
