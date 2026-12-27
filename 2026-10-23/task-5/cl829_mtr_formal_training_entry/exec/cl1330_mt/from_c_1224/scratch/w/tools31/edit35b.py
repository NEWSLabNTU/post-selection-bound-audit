from pathlib import Path
f = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/drive35.py')
t = f.read_text('utf-8')
for a, b in ((",\n          'scale': ['run_scale35.py']}", '}'), ("'WORKERS', 8", "'WORKERS', 6"), ('eight processes at a time (fewer if memory is short), one thread each', 'six processes at a time, one thread each; the scale test alone'),
             ("for group in (first, second, third):", "for group in (first, second, third, {'scale': ['run_scale35.py']}):")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
f.write_text(t, 'utf-8', newline='\n')
