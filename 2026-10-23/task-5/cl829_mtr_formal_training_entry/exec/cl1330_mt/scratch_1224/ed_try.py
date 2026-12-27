from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive/try_delete.py'); t=p.read_text('utf-8')
for a,b in (("stops('BASE itself', more(lambda x: x.base), 'not inside BASE')","stops('BASE itself, as the only entry', lambda x: setattr(x.m, 'ENTRIES', [(str(x.base), *x.m.look(str(x.base))[:4])]), 'not inside BASE')\nstops('BASE itself, beside the others', more(lambda x: x.base), 'inside another entry')"),
 ("+ '/stays'), 'BASE')","+ '/stays'), 'plain absolute')")):
    assert t.count(a)==1; t=t.replace(a,b)
p.write_text(t,'utf-8',newline='\n')
