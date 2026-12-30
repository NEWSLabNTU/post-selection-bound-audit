"""Print-only, no import of deliverable or tests and no retry."""
from pathlib import Path
import sys
sys.stdout.reconfigure(encoding='utf-8')
here=Path(__file__).resolve().parent
for f,lo,hi in [('check_cell_q.py',471,485),('verify_q.py',154,165),('records/checks.txt',187,210)]:
    print(f)
    for i,line in enumerate((here/f).read_text('utf-8-sig').splitlines(),1):
        if lo<=i<=hi:print(i,line)
print('Python',sys.version)
print(type({}.keys()))
print(dir({}.keys()))
print(type(set()))
print(dir(set()))
