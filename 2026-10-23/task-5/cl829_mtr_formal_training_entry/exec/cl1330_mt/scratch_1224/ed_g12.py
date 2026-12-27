from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/DRAFT_DELIVERY_20261224.md'); t=p.read_text('utf-8')
for a,b in (('真读时超过容差，那一颗的读取就丢了，见第二节。','真读时超过容差，那一颗的读取多半就丢了，见第二节。'),('不同的是运行名、目录，以及正式','不同的是这八个空格、运行名、目录，以及正式')):
    assert t.count(a)==1,a; t=t.replace(a,b)
p.write_text(t,'utf-8',newline='\n'); print('ok')
