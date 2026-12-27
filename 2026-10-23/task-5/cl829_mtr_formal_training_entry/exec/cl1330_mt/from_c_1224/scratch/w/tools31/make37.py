"""run_seed37.py: the list of functions to put back had the name another branch uses (fault FDE_column). drive37.py runs it into records/r8."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
t = (F / 'run_seed36.py').read_text('utf-8')
for old, new, n in (("right = [(m, k, getattr", "originals = [(m, k, getattr", 1), ("for m, k, f in right:", "for m, k, f in originals:", 1), ('run_seed36', 'run_seed37', 1)):
    assert t.count(old) == n, old
    t = t.replace(old, new)
(F / 'run_seed37.py').write_text(t, 'utf-8', newline='\n')
t = (F / 'drive36.py').read_text('utf-8')
for old, new in (('run_seed36.py', 'run_seed37.py'), ('records/r7', 'records/r8'), ('drive36', 'drive37')):
    assert old in t
    t = t.replace(old, new)
(F / 'drive37.py').write_text(t, 'utf-8', newline='\n')
