from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive/try_delete.py'); t=p.read_text('utf-8')
for a,b in (("during(x, 'deep\\\\b.bin', lambda: os.unlink(x.base / 'w/one/自造数据 与 空格/c d.txt'))","during(x, 'c d.txt', lambda: os.unlink(x.base / 'w/one/自造数据 与 空格/c d.txt'))"),
 ("(2, True, [], [], [False] * 3) if r['files'] == 8 else (2, True, ['c d.txt'], [], [False] * 3))","(2, True, ['c d.txt'], [], [False] * 3))")):
    assert t.count(a)==1,a; t=t.replace(a,b)
p.write_text(t,'utf-8',newline='\n')
