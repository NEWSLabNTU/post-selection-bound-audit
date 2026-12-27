from pathlib import Path
p = Path('scratch_1224/tk/watch_r3.py'); t = p.read_text('utf-8')
R = [("`supplement` 那一栏写着错在哪个文件、哪一行。", "`supplement` 那一栏写着错在哪个文件、哪一行 {{L joint41.py | lost = {} if result.supplement_fault is None}}。"),
     ("`status` 是 4 或 6：主表没有写出来。", "`status` 是 4 或 6：主表没有写出来 {{S mtr_sink40.py}}。"),
     ("`ACCESS` 和 `HANDED` 的摘要没有程序印，进程结束以后自己算一次再抄；", "`ACCESS` 和 `HANDED` 的摘要没有程序印，进程结束以后自己算一次再抄 {{S watch/look41.py}}；"),
     ("合并做完以前都不能挪、不能清，名字像用完了的也在内，一共 12 个。", "合并做完以前都不能挪、不能清，名字像用完了的也在内，一共 12 个 {{L release41.py | whether every shard is there}}。")]
for a, b in R:
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
