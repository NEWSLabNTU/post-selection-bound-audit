def edit(name, pairs):
    t = open(name, encoding='utf-8', newline='').read().replace('\r\n', '\n')
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a)
        t = t.replace(a, b)
    with open(name, 'w', encoding='utf-8', newline='\n') as f:
        f.write(t)
edit('DRAFT.md', [
 ('6 个都没有超过 1 毫米，是作为陪测查的 [C16]。', '这 6 个动作里，64 条轨迹各自的差都不到 0.05 毫米，所以是作为陪测查的 [C16]；首选换了，是因为两条候选的概率本来就几乎并列。'),
 ('不读标签，和 08 的账用同一套程序，做完只等签字 [N05]。', '不读标签，程序在 06、07 上都跑通过，做完只等签字 [N05]。'),
 ('07 的两张卡对照还没做，要占用一次 GPU0；', '07 的两张卡对照还没做，要占用一次 GPU0 [N04]；'),
])
print('EDITED 3')
