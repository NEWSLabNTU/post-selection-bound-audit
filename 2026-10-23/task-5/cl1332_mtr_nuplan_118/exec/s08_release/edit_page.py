from pathlib import Path
H = Path(__file__).resolve().parent
def sub(p, pairs):
    s = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert s.count(a) == 1, (p.name, s.count(a), a[:50])
        s = s.replace(a, b)
    p.write_bytes(s.encode('utf-8'))
sub(H / 'DRAFT_PAGE.md', [('它的摘要是 `1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db` [C50]。', '它的摘要是 `1a24fe93…e3db`，全文在 `T5\\cl1332_mtr_nuplan_118\\exec\\kit08\\CHECKPOINT_08.json` [C50]。'),
                          ('九份作业的 `RESULT.json` 也在里面。', '九份作业的 `RESULT.json` 也在里面，一共 21 份 [C56]。')])
sub(H / 'build_page.py', [("for n, t in ((1,", "c.out('C56', D / 'SUMS.txt', r'^[0-9a-f]{64}  \\S+  <- ', 21)\nfor n, t in ((1,")])
sub(H.parent / 'total_1225/DRAFT_REPORT.md', [('08 这一份的摘要是 `1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db` [C31]。', '08 这一份的摘要是 `1a24fe93…e3db`，全文在 `kit08\\CHECKPOINT_08.json` [C31]。')])
