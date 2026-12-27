from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
def sub(name, *pairs):
    t = (F / name).read_text('utf-8')
    for a, b, n in pairs:
        assert t.count(a) == n, (name, t.count(a), a[:90])
        t = t.replace(a, b)
    (F / name).write_text(t, 'utf-8', newline='\n')
sub('run_refuse40.py', (', 14 blank cells, absent:made-up fault', ', 13 blank cells, absent:made-up fault', 3))
