from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
def sub(name, *pairs):
    t = (F / name).read_text('utf-8')
    for old, new in pairs:
        assert t.count(old) == 1, (name, old[:80], t.count(old))
        t = t.replace(old, new)
    (F / name).write_text(t, 'utf-8', newline='\n')
sub('drive38.py', ("rec = here / 'records/r8'\n", "rec = here / (sys.argv[2] if len(sys.argv) > 2 else 'records/r8')\n"),
    ("Usage: drive38.py <new data folder>", "Usage: drive38.py <new data folder> [another folder for the outputs]"),
    ("*D('finish_' + k, '.')]", "*D('finish_' + k, '.'), '8']"))
sub('check_code38.py', ("'staged_r8.py', LOST)", "'staged_r8.py', 7)"))
