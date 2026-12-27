p = 'DRAFT_WALK_HELDOUT.md'
s = open(p, encoding='utf-8').read()
for a, b in (
    ("|校准尺度的供体重选，含赢家动作键|没有|第 445 行清内存之前加一段 [C27]|每套账 3.4 分钟 [C33]|",
     "|供体重选，含每窗每抽赢家的动作键。校准尺度一遍，原生尺度一遍|没有。标签合上后补不了|第 445 行清内存之前加一段 [C27]|每套账 3.4 加 3.3 分钟 [C33][C74]|"),
    ("|AM′ 强制替换供体对照|没有|与上一行同一段|已含在 3.4 分钟里 [C33]|", "|AM′ 强制替换供体对照|没有。同上|与上一行同一段|已含在 3.4 分钟里 [C33]|"),
    ("|D_e、D_δ|没有|同一段，三颗的轨迹和标签都还在内存|", "|双向照搬损失拆分 D_e、D_δ|没有。同上|同一段。三颗的账本随时可读，标签还在内存|"),
    ("|30 帧不全有效|不停。该窗记缺，相关对比写成不可用|已查：掩码位全部有效 [C16]|", "|30 帧不全有效|不停。该窗记缺，相关对比写成不可用|已查：4,817 窗全部合格，部分排除 0，两条路的掩码逐位相同 [C16][C20][C75]|"),
):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
p = 'build_walk_heldout.py'
s = open(p, encoding='utf-8').read()
s = s.replace("for n, t in {1:", "c.out('C74', SP, r'^donor redraw at the native start.*: 3\\.3 min$')\nc.line('C75', LOG, '\"partial_excluded\": 0')\nfor n, t in {1:", 1)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
