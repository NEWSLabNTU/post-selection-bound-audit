# -*- coding: utf-8 -*-
"""Corrections from reading the filled documents through."""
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


patch(H / 'make_fill.py', [("F['SEEN2'], F['SEEN3'] = ('%d 窗' % v[0] for v in seen)", "F['SEEN2'], F['SEEN3'] = ('{:,} 窗'.format(v[0]) for v in seen)")])
patch(H / 'recheck_numbers.py', [("same('windows ' + tag, F[key].split()[0],", "same('windows ' + tag, F[key].split()[0].replace(',', ''),")])
patch(H / 'DRAFT_REPORT.md', [("所以它跑哪一次都不会过；它以前从没跑到过这一步 [N05]。", "所以这条检查每次都会不过。以前没有发现，是因为从来没有跑到过这一步 [N05]。"), ("分别是 {SEEN2}和 {SEEN3}，", "一处改动 {SEEN2}，一处改动 {SEEN3}，")])
patch(X / 'heldout_prep/DRAFT_WALK_HELDOUT_r2.md', [
    ("盲拟合、施加、逐窗重算、接标签，三颗一起，真输入、真账本、造的标签 [C81]。", "盲拟合、施加、逐窗重算、接标签，三颗一起 [C81]。输入是真的，标签是造的；06、07 用真账本，08 的账当时还没有，用 06 的分片换身份代替 [N05]。"),
    ("第 2 版这次在开发集真账本上跑过，结果和另算的一致 [C81]。", "第 2 版这次在开发集全部窗上跑过（06、07 真账本，08 替身），结果和另算的一致 [C81]。")])
