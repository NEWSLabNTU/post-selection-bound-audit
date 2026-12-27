from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records')
for f, pairs in (('edit24.py', [('import sha256\\n"),', 'import sha256\\nfrom pathlib import Path\\n"),')]),
                 ('state24.py', [("back=0, noroot=2, gone=3).get(case, 1), False))", "back=0, noroot=2, gone=4, damaged=2, journal=2, noC=2).get(case, 1), False))      # one after each stage or finish, one before the acceptance"),
                                 ("len(states()), handed.exists()), (10, 'records_changed', 1, False))", "len(states()), handed.exists()), (10, 'records_changed', 2, False))")])):
    t = (R / f).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (f, t.count(a), a)
        t = t.replace(a, b)
    (R / f).write_text(t, 'utf-8', newline='\n')
