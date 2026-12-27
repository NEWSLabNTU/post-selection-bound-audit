from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/rehearsal/watch_try42.py'); t=p.read_text('utf-8')
i=t.index("    check('labels opened, each seed once'"); j=t.index('\n',i)
t=t[:i]+"    opened = (here / 'opened_labels.txt').read_text('utf-8').splitlines()\n    check('label files opened, each once', (len(opened), len(set(opened))), (6, 6))"+t[j:]
a="sorted(p.name for p in (root / 'admin').glob('START_*_20261006_*'))[:0], "; assert t.count(a)==1
t=t.replace(a,'').replace("(1, 4, [], True))","(1, 4, True))")
p.write_text(t,'utf-8',newline='\n')
