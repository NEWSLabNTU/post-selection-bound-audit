from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/DRAFT_DELIVERY_20261224.md'); t=p.read_text('utf-8')
for a,b in (('在本机敲过三次 `python -c`（其中两次是空的）、一次 `python -m json.tool`、两次空的 `python -`，都没有碰数据','按会话记录数，昨晚起在本机敲过三次没有实际内容的 `python -c`、一次 `python -m json.tool`、三次空的 `python -`，都没有碰数据'),
 ('|偏离 0.1 秒格子超过|5,858 窗里，前 20 步任一步|5,858 窗里，最后一步|3,247 个可替换窗里，前 20 步任一步|3,247 个可替换窗里，最后一步|','|偏离超过|5,858 窗：以前任一帧的时间|5,858 窗：最后一步的步长|可替换的 3,247 窗：以前任一帧的时间|可替换的 3,247 窗：最后一步的步长|'),
 ('- 最大偏离：任一步 289.7 毫秒','- 最大偏离：任一帧的时间 289.7 毫秒'),('最后一步 100.0 毫秒 [C38]','最后一步的步长 100.0 毫秒 [C38]'),
 ('12-24 01:04 到 01:35 左右，','12-24 01:04 到 01:34，')):
    assert t.count(a)==1,a[:50]; t=t.replace(a,b)
p.write_text(t,'utf-8',newline='\n')
