from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive/try_delete.py'); t=p.read_text('utf-8')
a="deep = L(x.base / 'w/two') + '\\\\d' * 1400\nos.makedirs(deep)\n"; assert t.count(a)==1
t=t.replace(a,"for k in range(1, 1401):\n    os.mkdir(L(x.base / 'w/two') + '\\\\d' * k)\n"); p.write_text(t,'utf-8',newline='\n')
