from pathlib import Path
import difflib
B=Path(__file__).resolve().parent
for n in ('meter.in','render.py','check.py','PLAN.txt'):
 print('file',n)
 print(''.join(difflib.unified_diff((B.parent/'r2'/n).read_text().splitlines(True),(B/n).read_text().splitlines(True),fromfile='r2/'+n,tofile='r3/'+n)))
