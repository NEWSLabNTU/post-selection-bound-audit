"""Print the original local scanner findings and source lines only."""
from pathlib import Path

here=Path(__file__).resolve().parent
for name in ('records/scan_q.txt','scan_q.py','exercise_q.py'):
    print(name)
    for i,row in enumerate((here/name).read_text(encoding='utf-8-sig').splitlines(),1):
        if name=='records/scan_q.txt':
            if 'flag' in row or 'candidates' in row:
                print(i,row)
        elif name=='scan_q.py':
            if 44<=i<=60:
                print(i,row)
        elif (i<=16 or 174<=i<=317 or 'connect' in row or 'socket' in row):
            print(i,row)
