"""Edits of my own unsent draft body30.md: each old text exactly once."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'body30.md'
t = p.read_text('utf-8')
for a, b in (
    ('- 真实数据里 14 个对齐字段会不会落到 4 窗以下，没有查。\n',
     '- 真实数据里 14 个对齐字段的窗数没有查。同为 31 个换出位的 Wayformer 有 1,121 个这样的窗 [C47]，预计不会落到 4 窗以下。\n'),
    ('|描述臂、第 12a 项的 C 侧数值|',
     '|第 8 项的 C 侧数值|没有算|原料在 C 日志，另要再用 CausalAgents 标注|以后可算|\n|描述臂、第 12a 项的 C 侧数值|'),
):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
