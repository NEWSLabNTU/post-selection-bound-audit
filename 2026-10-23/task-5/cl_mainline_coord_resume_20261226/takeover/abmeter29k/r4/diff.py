from pathlib import Path
import difflib
B=Path(__file__).resolve().parent
for n in ('meter.in','render.py','check.py','PLAN.txt'):
 print('file',n)
 print(''.join(difflib.unified_diff((B.parent/'r3'/n).read_text().splitlines(True),(B/n).read_text().splitlines(True),fromfile='r3/'+n,tofile='r4/'+n)))
