from pathlib import Path
def edit(name, pairs):
    p = Path(name)
    s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
    for a, b in pairs:
        assert s.count(a) == 1, (s.count(a), a[:80])
        s = s.replace(a, b)
    p.write_bytes(s.encode('utf-8'))
edit('DRAFT_REPORT.md', [("- 正式留出模式现在一律拒绝", """**加答一问：接标签时多留 N6 起点上的逐替换增益** [C71]。能做，试验版在开发集上用造的标签跑过整套 [C72]。留出规模推算，每套账约 {N6_MIN} 分钟，六套约 {N6_MIN6} 分钟 [C73][N03]；硬盘 239 MB，内存 7.2 GB [C74]。它坏了只记缺，不连累主件 [C75]。算法和口径页要写明的三处，在更正版走查第四节末尾。

- 正式留出模式现在一律拒绝"""),
                          ("答统筹 12 月 25 日两条派发和更正件 [C01]。", "答统筹 12 月 25 日两条派发和更正件 [C01]，以及 26 日加的一问 [C71]。")])
edit('build_report.py', [("c.out('C35', ", "c.sha('C71', T5 / 'cl_mainline_round_20261225_night/NOTE_TO_COORDINATOR_NUPLAN_THIRD_ORIGIN_20261225.md', 'e1c046e1')\nc.out('C35', ")])
edit('make_fill.py', [("    F.update(N6_MIN=up(", "    out('C72', NL, r'^RESULT PASS$')\n    out('C73', NL, r'^ *[0-9]+ FACT item seconds, 4 workers: ')\n    out('C74', X / 'heldout_n6/CHECK_PC_03.txt', r'^FACT gains 40 MB per ledger, 239 MB for six; Top-1 kept in memory 1\\.19 GB per ledger, 7\\.2 GB for six$')\n"
                       "    out('C75', NL, r'^ *[0-9]+ PASS S9 (fault|dead_worker): recorded as missing, the join ends, registered files unchanged ', 2)\n    F.update(N6_MIN=up(")])
print('ok')
