"""Edits of my own unsent draft body31.md after supplement 02: each old text exactly once."""
from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/body31.md')
t = p.read_text('utf-8')
def cut(a, b, new):
    global t
    assert t.count(a) == 1 and t.count(b) == 1, (a, t.count(a), b, t.count(b))
    i, j = t.index(a), t.index(b)
    assert i < j
    t = t[:i] + new + t[j:]
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub('- 对照表查出四处以后无法从已存数据补算的内容，见第三节。其中噪声一处还关系到主账首读能不能先开始。\n',
    '- 对照表查出四处以后无法从已存数据补算的内容。投影与符号、第 12b 项已按补充件二 [C53] 在补，另件交。剩下两处要取舍，见第三节，其中噪声一处还关系到主账首读能不能先开始。\n')
sub('后三处要在首读之前定，读完就补不了。噪声一处只有另批一次读取才能补。\n', '这两处都要在首读之前定。\n')
cut('|第 12b 项，沿行驶方向的偏差剖面|登记了', '|C 侧敏感性里的描述臂和安慰剂|', '')
sub('另有三样会落盘，而登记的可写清单 [C01] 没有点名，请一并确认：\n', '还有一处请明示：补充件二写了投影不算 C，没有写第 12b 项算不算。C 对 F 的比较范围包含描述性读数 [C42]，所以我建议第 12b 项两侧都算，程序相同，不需要新的前向。没有答复之前，我只接 F 一侧。\n\n另有三样会落盘，而登记的可写清单 [C01] 没有点名，请一并确认：\n')
sub('|第 12b 项，偏差剖面|没有代码|无|**补不回，见第三节**|', '|第 12b 项，偏差剖面 [C37]|没有代码|无|**只能在读取时算**，正按补充件二补。只做评估侧|')
sub('|投影与符号|没有代码|无|**补不回，见第三节**|', '|投影与符号 [C40]|没有代码|无|**只能在读取时算**，正按补充件二补|')
sub('|第 9、10 项，噪声|没有代码|无|**要另批读取，见第三节**|', '|第 9、10 项，噪声|没有代码|无|**只有另批读取才能补，见第三节**|')
p.write_text(t, 'utf-8', newline='\n')
