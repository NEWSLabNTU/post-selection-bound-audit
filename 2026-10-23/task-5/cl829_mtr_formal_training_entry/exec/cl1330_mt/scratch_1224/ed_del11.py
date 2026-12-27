from pathlib import Path
D=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive')
def ch(n,*pairs):
    p=D/n; t=p.read_text('utf-8')
    for a,b in pairs:
        assert t.count(a)==1,(n,t.count(a),a[:80]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n')
ch('template_delete.py',("        still(os.path.dirname(q))\n        k, s = kind(q)\n        if known","        k, s = kind(q)\n        still(os.path.dirname(q))\n        if known"))
ch('try_delete.py',("after_look(x, lambda: held(x.base / 'stays', 1.5))\nx.m.ENTRIES, keep = x.m.ENTRIES[2:], x.m.ENTRIES\n","during(x, 'three.dat', lambda: held(x.base / 'stays', 1.5))\n"))
