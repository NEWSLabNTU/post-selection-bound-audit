from pathlib import Path
def sub(name, pairs):
    p = Path('total_1225') / name; s = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:60])
        s = s.replace(a, b)
    p.write_bytes(s.encode('utf-8'))
sub('make_fill.py', [('两份作业已备好，等放行件。', '放行件 21:40 到，正式账 21:50:56 起跑 [C67]，证书账排在它后面。'), ('照你给 06、07 的处置办法，08 可以进生产，只差放行件 [N04]。', '照你给 06、07 的处置办法进生产 [N04]。'),
                     ("        out('C66', k7[-1],", "        out('C67', R / 's08_start_prod_01.txt', r'^2026-12-25T21:50:56\\+08:00 start prod_formal_s08 waits 0 failures 0 second_card_mib 0$')\n        out('C66', k7[-1],")])
sub('DRAFT_REPORT.md', [('**放行件要写明这两份作业摘要，** 生产程序逐字核对，少一个就不起 [C32]：', '**放行件写明了这两份作业摘要，** 生产程序逐字核对，少一个就不起 [C32]。启动只发了一次：'),
                        ('|08 的放行件，写明上面两份作业摘要|统筹起草，负责人签|\n', '')])
