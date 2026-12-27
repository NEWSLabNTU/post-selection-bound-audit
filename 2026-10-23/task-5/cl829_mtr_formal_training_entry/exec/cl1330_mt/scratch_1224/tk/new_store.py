import sys
from pathlib import Path
p = Path(sys.argv[1]); t = p.read_bytes().decode('utf-8')
for a, b in [("check('the eleven names = those check_records42 asks for, F, C and F_decision', set(s.ARMS), set(records.ALL) | {'F', 'C', 'F_decision'})", "check('the thirteen names = those check_records42 asks for, F, C, F_decision and the two of 2026-12-25', set(s.ARMS), set(records.ALL) | {'F', 'C', 'F_decision', 'F_gain', 'F_pick'})")]:
    assert t.count(a) == 1
    t = t.replace(a, b)
with open(p.with_name('test_store49.py'), 'xb') as f:
    f.write(t.encode('utf-8'))
