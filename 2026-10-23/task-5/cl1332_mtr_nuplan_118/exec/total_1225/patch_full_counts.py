from pathlib import Path
def edit(name, pairs):
    p = Path(name)
    s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
    for a, b in pairs:
        assert s.count(a) == 1, (s.count(a), a[:80])
        s = s.replace(a, b)
    p.write_bytes(s.encode('utf-8'))
edit('DRAFT_REPORT.md', [('其中 37 种错误绑定都在开标签之前被拒 [C21]', '其中 36 种错误绑定都在开标签之前被拒 [C21]'),
    ('演练用的是真账本和造的标签，', """全量比小演练少 9 项：读证书账失败、证书判定失败、写盘失败、两种残差超限、三种坏标签窗、标签文件摘要不对。这 9 种故障程序里就定为只在小规模造 [C76]，而且**只用 06 的包做过** [N05]。07 的包没有单独造过这些故障，两份包的程序相同，只有种子和绑定不同 [N05]。

演练用的是真账本和造的标签，""")])
edit('build_report.py', [("c.out('C35', ", "c.out('C76', REC / 'small_s06_b.log', r'^PASS (R13 formal result survives|R14 residual flagged, other windows unchanged|R15 damaged label window set aside, others unchanged|R16 a label file with another digest is closed unread)', 9)\nc.out('C35', ")])
