from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/body31.md')
t = p.read_text('utf-8')
for a, b in (
 ('两次都失败时，那一颗的进程不能退出，要先修好存储再写。放行件里请写明这一条。\n',
  '两次都失败时，那一颗的进程不能退出，要换一个新的私有目录，仍用 `F_product` 这个名字补写。`staged_r3.py` 第 9、10 行的注释说成在原目录补写，是错的，下一版改正，代码不受影响。放行件里请写明这一条。\n'),
 ('漏传时验收会不过。\n', '漏传时验收会不过。\n- 验收通过只说明表和 19 个字段齐全。C 对 F 的配对、第 12a 项等只查有没有，不逐格查内容。\n'),
):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
