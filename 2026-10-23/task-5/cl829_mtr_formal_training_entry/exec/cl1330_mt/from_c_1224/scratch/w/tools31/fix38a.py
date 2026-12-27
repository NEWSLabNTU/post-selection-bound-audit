from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
p = F / 'check_records38.py'
t = p.read_text('utf-8')
old = "                for b in '01':\n"
assert t.count(old) == 1
p.write_text(t.replace(old, "                for b in ('all', 'switch', 'stay'):\n"), 'utf-8', newline='\n')
p = F / 'make_shapes38.py'
t = p.read_text('utf-8')
old = "for k in K.RAW}\n"
assert t.count(old) == 1
p.write_text(t.replace(old, old + "out |= {'F_projection\\tdocument/intervals/%s/suppressed_small_cell\\tflag' % k for k in K.METRICS}\n"), 'utf-8', newline='\n')
