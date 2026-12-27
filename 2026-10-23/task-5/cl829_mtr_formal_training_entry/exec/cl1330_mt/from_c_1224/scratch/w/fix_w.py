from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/watch/test_watch41.py'); t=p.read_text('utf-8')
a="""check('a step ended with 20', rc, 4)
"""
b="""check('a step ended with 20 and its seed is handed over: the points come first, the step is printed', (rc, says(out, 'rc 20')), (7, True))
(r / 'admin/HANDED_20261006.json').rename(OUT / 'handed_of_failed.json')
rc, out, err = run('look41.py', r)
check('a step ended with 20', rc, 4)
"""
assert t.count(a)==1; t=t.replace(a,b)
p.write_text(t,'utf-8',newline='\n')
