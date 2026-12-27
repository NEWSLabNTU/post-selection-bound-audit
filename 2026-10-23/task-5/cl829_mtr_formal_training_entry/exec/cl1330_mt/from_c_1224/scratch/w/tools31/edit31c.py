from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
p = F / 'body31.md'
t = p.read_text('utf-8')
for a, b in (
    ('每颗算完的结果只在内存里交给合并那一步，进程一退出就没了。', '每颗算完的结果只在内存里交给合并那一步 [C54]，进程一退出就没了。'),
    ('|没有算|原料在 C 日志、`C_product`，支撑照 F 日志。', '|没有算|原料在 C 日志 [C29][C31]、`C_product`，支撑照 F 日志。'),
    ('08B 和两份 O_CERT 照原安排，本件没有动它们。', '08B 和两份 O_CERT 照原安排，本件没有动它们 [N05]。'),
):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
q = F / 'claims31_extra.txt'
e = q.read_text('utf-8')
e += r'''N05 | nocode | 状态说明，08B 与两份 O_CERT 的文件未改
C47 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 191 | contains "Wayformer 1,121"
C54 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\orig\staged.py | 162 | contains "products[s]=x.product"
'''
q.write_text(e, 'utf-8', newline='\n')
