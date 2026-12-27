from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/WATCH_MTR_WOMD_FIRST_READ_20261224.md'); t=p.read_text('utf-8')
a='每次起跑都要重核，名字像用完了的也在内'; assert t.count(a)==1
p.write_text(t.replace(a,'每次起跑都要重核 [C11]，名字像用完了的也在内'),'utf-8',newline='\n'); print('ok')
