from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/DRAFT_DELIVERY_20261224.md'); t=p.read_text('utf-8')
a='改之前的脚本在其中 8 条上不过、到第 9 条断掉 [C05]。'; assert t.count(a)==1
p.write_text(t.replace(a,'改之前的脚本在其中 8 条上不过，到“盘读不出”那一条自己断掉 [C05]。'),'utf-8',newline='\n')
