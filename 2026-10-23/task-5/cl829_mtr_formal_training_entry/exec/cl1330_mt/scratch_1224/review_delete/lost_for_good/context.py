import re, sys
from pathlib import Path
import common_lost as K
F = Path(K.R) / 'from_c_1224' / 'session'
for w in sys.argv[1:]:
    print('=====', w)
    for s in sorted(F.rglob('*.json')):
        if s.name.endswith('.meta.json'): continue
        t = s.read_text('utf-8', 'replace').replace('\\\\', '/').replace('\\n', '\n')
        for m in list(re.finditer(re.escape(w), t))[:2]: print('--', s.relative_to(F), ':', t[max(0, m.start() - 900):m.end() + 500].replace('\n', '\n   '))
