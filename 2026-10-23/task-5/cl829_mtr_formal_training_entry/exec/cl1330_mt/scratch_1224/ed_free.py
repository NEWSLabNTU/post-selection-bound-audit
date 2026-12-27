from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/site241')
p=R/'pack_r2.py'; t=p.read_text('utf-8'); a='[ "$free" -ge 100 ]'; assert t.count(a)==1
p.write_text(t.replace(a,'[ "$free" -ge 40 ]      # 62 GB were free at 01:28, the whole run of 60 windows writes 0.2 GB'),'utf-8',newline='\n')
