from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/DRAFT_DELIVERY_20261224.md'); t=p.read_text('utf-8')
a='复核又给说明补了四句（期限、连看、免标签那一遍丢了窗口怎么办）'; assert t.count(a)==1
p.write_text(t.replace(a,'复核又给说明补了三处（期限、连看、免标签那一遍丢了窗口怎么办）'),'utf-8',newline='\n'); print('ok')
