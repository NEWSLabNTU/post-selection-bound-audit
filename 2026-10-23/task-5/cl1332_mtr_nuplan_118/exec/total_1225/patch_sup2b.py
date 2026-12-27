# -*- coding: utf-8 -*-
"""No vertical bar in a claim pattern: split those claims."""
from pathlib import Path
H = Path(__file__).resolve().parent
X = H.parent


def patch(p, pairs):
    t = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (p.name, t.count(a), a[:90])
        t = t.replace(a, b)
    p.write_bytes(t.encode('utf-8'))
    print('OK', p.name, len(pairs))


patch(H / 'make_fill.py', [("    out('C89', U2, r'^PASS T[12] the (?:first revision holds no endpoint error|statistics of both revisions are the same bytes) ', 2)\n",
                            "    out('C89', U2, r'^PASS T1 the first revision holds no endpoint error ')\n    out('C90', U2, r'^PASS T2 the statistics of both revisions are the same bytes ')\n")])
patch(H / 'DRAFT_REPORT.md', [("两版的统计结果逐字节相同 [C89]。", "两版的统计结果逐字节相同 [C89][C90]。")])
patch(X / 'heldout_prep/build_walk_heldout_r2.py', [
    ("c.out('C81', SU, r'^ *[0-9]+ PASS (?:A6 joins run to the end|J[34] (?:action|arm) losses equal the second computation) ', 3)\n", "c.out('C81', SU, r'^ *[0-9]+ PASS J[34] [a-z]* losses equal the second computation ', 2)\n"),
    ("c.out('C111', S2, r'^PASS (?:T[1-5] |SELFTEST .* is refused )', 10)\n", "c.out('C111', S2, r'^PASS T[1-5] ', 5)\nc.out('C112', S2, r'^PASS SELFTEST .* is refused ', 5)\n"),
    ("c.out('C109', CH, r'^ *[0-9]+ COST (?:apply good|join join_r2_good) rc 0 seconds ', 2)\n", "c.out('C109', CH, r'^ *[0-9]+ COST apply good rc 0 seconds ')\nc.out('C113', CH, r'^ *[0-9]+ COST join join_r2_good rc 0 seconds ')\n")])
patch(X / 'heldout_prep/DRAFT_WALK_HELDOUT_r2.md', [("造的五种错全被拒 [C111]。", "造的五种错全被拒 [C111][C112]。"), ("|{JOIN_TIME}|开发集实测，按动作数推算 [C109][N03]。", "|{JOIN_TIME}|开发集实测，按动作数推算 [C113][N03]。")])
