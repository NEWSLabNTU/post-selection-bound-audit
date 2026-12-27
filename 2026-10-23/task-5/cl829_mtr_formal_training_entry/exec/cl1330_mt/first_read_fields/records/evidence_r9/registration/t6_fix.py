"""t6_second.py on the scratch copy fix/staged_r9.py; the first pass records are compared with those of version 9."""
import sys, runpy
from pathlib import Path
here = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff9_rev1')
sys.path.insert(0, str(here / 'fix'))
import staged_r9; assert 'fix' in staged_r9.__file__
src = (here / 't6_second.py').read_text('utf-8').replace("('second_' + case)", "('fixed_' + case)")
exec(compile(src, 't6', 'exec'))
