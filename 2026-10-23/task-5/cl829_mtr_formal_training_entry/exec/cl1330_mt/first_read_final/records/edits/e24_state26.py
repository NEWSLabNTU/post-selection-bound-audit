"""Edit 24, a test only: since edit 19 (review, stops 3) the missing record of a stage given again is made up inside no_C, before the next STATE. The process that dies after
that finish() has therefore written one STATE, not two. Everything the case protects is asked as before: closed without a person, stage_02 with finish_01_of_02, C there."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'state26.py'
t = p.read_text('utf-8')
a = "completed=(['write:C:1', 'write:C_product:2'], ['die_after_finish:1'], ['stage'], 1, 2),"
assert t.count(a) == 1
p.write_text(t.replace(a, a.replace("1, 2),", "1, 1),")), 'utf-8', newline='\n')
