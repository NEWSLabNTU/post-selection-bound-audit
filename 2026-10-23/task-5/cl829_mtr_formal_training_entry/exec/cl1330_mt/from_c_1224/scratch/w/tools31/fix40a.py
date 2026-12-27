from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
p = F / 'run_records40.py'
t = p.read_text('utf-8')
a = "(f / 'C').write_bytes(rows(lambda r: None, lambda h: h.update(formal=pin))((f / 'C').read_bytes()))"
assert t.count(a) == 1
t = t.replace(a, "(f / 'C').write_bytes(head(lambda h: h.update(formal=pin))((f / 'C').read_bytes()))")
p.write_text(t, 'utf-8', newline='\n')
