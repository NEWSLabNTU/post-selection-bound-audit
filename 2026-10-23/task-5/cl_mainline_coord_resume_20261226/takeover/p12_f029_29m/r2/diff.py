from pathlib import Path
from difflib import unified_diff
R=Path(__file__).resolve().parent
for a,b in (('full29.py','full29r2.py'),('job29.py','job29r2.py'),('run_full.ps1','run_full_r2.ps1')):
    print(''.join(unified_diff((R.parent/a).read_text().splitlines(True),(R/b).read_text().splitlines(True),a,b)))

