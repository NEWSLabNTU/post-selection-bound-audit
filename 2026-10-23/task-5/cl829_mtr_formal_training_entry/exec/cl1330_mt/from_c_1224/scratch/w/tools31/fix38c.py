from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
p = F / 'run_refuse38.py'
t = p.read_text('utf-8')
old = "        b = (out / 'ok' / k).read_bytes()\n        (folder / k).write_bytes(b.replace(b'1', b'2', 1) if k == N[key] else b)\n"
new = "        blob = (out / 'ok' / k).read_bytes()\n        (folder / k).write_bytes(blob.replace(b'1', b'2', 1) if k == N[key] else blob)\n"
assert t.count(old) == 1
t = t.replace(old, new)
assert t.count('for q in ') and 'for a, b' not in t
p.write_text(t, 'utf-8', newline='\n')
