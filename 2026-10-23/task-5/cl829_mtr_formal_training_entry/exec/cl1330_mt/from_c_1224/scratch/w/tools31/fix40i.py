from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/drive_big40.py')
t = p.read_text('utf-8')
for a, b in (("('  ' if r.returncode == want else '!!')", "('  ' if r.returncode in want else '!!')"),
             ("n, runs / k, 'few'], 0) for k", "n, runs / k, 'few'], (0,)) for k"), ("runs / 's06', 'real'], 0)])", "runs / 's06', 'real'], (0,))])"),
             ("data / 'joint', *s.values()], 0)))", "data / 'joint', *s.values()], (0,))))"), ("*state], 2)))", "*state], (0, 2))))             # both: complete; 2: small cells held back")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
