"""Usage: mut21.py <mutation> <old folder> <new folder>  - the first reviewer's changes, on my copy. The strict rehearsal must fail on each."""
import runpy, shutil, sys
from pathlib import Path
m = runpy.run_path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/review41/evidence/mutations2.py')['M']
name, a, b = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
shutil.copytree(a / 'code', b / 'code'); shutil.copytree(a / 'rehearsal', b / 'rehearsal')
extra = {'files_nodigest': ('no digest compared by the reader', [('code/ledger41.py', "        need(sha(data) == pin, 'file_digest')\n", '')]),
         'printed': ('a reading in what the parent says', [('code/parent41.py', "XX", "XX")])}
for f, x, y in dict(m, **extra)[name][1]:
    p = b / f; t = p.read_text('utf-8')
    assert t.count(x) == 1, (name, f, t.count(x), x)
    p.write_text(t.replace(x, y), 'utf-8', newline='\n')
print('ok', name)
