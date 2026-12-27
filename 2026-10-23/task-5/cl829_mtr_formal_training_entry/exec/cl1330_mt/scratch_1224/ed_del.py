from pathlib import Path
D=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive')
def ch(n,*pairs):
    p=D/n; t=p.read_text('utf-8')
    for a,b in pairs:
        assert t.count(a)==1,(n,t.count(a),a[:60]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n')
ch('template_delete.py',
("return dict(entries=len(ENTRIES), files=total[0], folders=total[1], links=total[2],","return dict(entries=len(ENTRIES), files=total[0], folders=total[1] + sum(kind(x[0])[0] == 'dir' for x in ENTRIES), links=total[2],"),
("[log[k] for k in ('files', 'links')] == [found[k] for k in ('files', 'links')]","all(log[k] == found[k] for k in ('files', 'folders', 'links'))"))
ch('try_delete.py',("L = lambda p: '\\\\\\\\?\\\\' + str(p)","L = lambda p: '\\\\\\\\?\\\\' + str(Path(p))"))
