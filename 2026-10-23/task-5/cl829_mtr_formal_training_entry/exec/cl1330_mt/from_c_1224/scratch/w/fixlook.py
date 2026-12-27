from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/watch/look41.py');t=p.read_text('utf-8')
a="h, (last,) = read(a / ('HANDED_%s.json' % s))[0], [sorted(a.glob('EXIT_%s_*.json' % s))[-1:] or [None]]"
assert t.count(a)==1
t=t.replace(a,"h, last = read(a / ('HANDED_%s.json' % s))[0], (sorted(a.glob('EXIT_%s_*.json' % s)) or [None])[-1]")
p.write_text(t,'utf-8',newline='\n')
