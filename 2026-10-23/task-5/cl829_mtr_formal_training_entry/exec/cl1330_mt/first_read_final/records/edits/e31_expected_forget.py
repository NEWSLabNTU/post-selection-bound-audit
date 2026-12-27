"""Edit 31, rehearsal/run41.py only. In C_moved the third seed is made to forget the truth on purpose ('forget'), so that the source is asked a second time and refuses. Since edit 30 that
refusal has its own line behind the access record. The expected value of my new check did not know that case (first run: records/final31/run41_C_moved_before_e31.txt). Usage: e31_expected_forget.py <folder with rehearsal/>"""
import sys
from pathlib import Path
p = Path(sys.argv[1]) / 'rehearsal/run41.py'
t = p.read_text('utf-8')
a = ".read_bytes().splitlines()] for s in SEEDS], [[None, 0]] * 3)\n"
assert t.count(a) == 1
p.write_text(t.replace(a, ".read_bytes().splitlines()] for s in SEEDS],\n          [[None, 0]] * 2 + [[None, 0, 0] if name == 'C_moved' else [None, 0]])      # there the source is asked once more on purpose and refuses\n"), 'utf-8', newline='\n')
