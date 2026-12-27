import sys
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'rehearsal/read53.py'
t = p.read_text('utf-8')
a, b = t.index('def record(p):'), t.index('def gains(')
t = t[:a] + t[b:]
t = t.replace('import try53\nfrom fit29 import dual, joint\n', 'import try53\nfrom fit29 import dual, joint\nfrom read53_records import last, record\n')
assert t.count('read53_records') == 1
p.write_text(t, 'utf-8', newline='\n')
print('ok')
