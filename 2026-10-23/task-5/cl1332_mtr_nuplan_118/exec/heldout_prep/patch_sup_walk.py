# -*- coding: utf-8 -*-
"""one use: the held-out walk now names the self-test that failed in the whole chain and points at supplement 01"""
from pathlib import Path
X = Path(__file__).resolve().parents[1]


def edit(path, pairs):
    t = path.read_text(encoding='utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (path.name, t.count(a), a[:70])
        t = t.replace(a, b)
    path.write_bytes(t.encode('utf-8'))


edit(X / 'heldout_prep/DRAFT_WALK_HELDOUT_r2.md', [
    ("这次在开发集上整程跑通 [C81]。", "这次在开发集上整程跑到底，结果核对过 [C81]；有一处自测要说明，见第五节。"),
    ("**程序都有了，整程在开发集上跑通了。**", "**程序都有了，整程在开发集上跑到底，结果核对过。**"),
    ("第 2 版这次在开发集真账本上跑过 [C81]。", "第 2 版这次在开发集真账本上跑过，结果和另算的一致 [C81]。"),
    ("这一行不补，不能批接标签 [N06]。\n", "这一行不补，不能批接标签 [N06]。\n\n**整程里有一处自测没过，查明了** [C105]。它故意把首选改用“保留六条里的第一条”，看核对程序查不查得出。真账本里那一条本来就是首选，06、07 全部动作无一例外 [C106]，所以等于没改。另换两处真的错，都查出来了 [C107]；因它停下而跳过的五项比较也补做了，全过 [C108]。留出那次的核对要换用这两处，不再用原来那一处 [N04]。\n"),
    ("|施加，得到动作包|241 CPU|{APPLY_TIME}|开发集实测，按窗数推算 [C81][N03]|", "|施加，得到动作包|241 CPU|{APPLY_TIME}|开发集实测，按动作数推算 [C109][N03]|"),
    ("|接标签和同次计算|241 CPU|{JOIN_TIME}|开发集实测，按窗数推算 [C81][N03]。", "|接标签和同次计算|241 CPU|{JOIN_TIME}|开发集实测，按动作数推算 [C109][N03]。"),
])
edit(X / 'heldout_prep/build_walk_heldout_r2.py', [
    ("c.out('C81', CH, r'^RESULT: PASS$')\n", "SU, KE = (X / 'total_1225/records' / n for n in ('sup.log', 'kept.log'))\nc.out('C81', SU, r'^RESULT: PASS$')\nc.out('C105', CH, r'^RESULT: FAIL SELFTEST top1 = kept position 0 is seen$')\n"
     "c.out('C106', KE, r'^COUNT prod_formal_s0[67] windows 2915 actions 2563170 . kept position 0 is not the top-1 0 ', 2)\nc.out('C107', SU, r'^ *[0-9]+ PASS S[23] SELFTEST ', 2)\nc.out('C108', SU, r'^ *[0-9]+ PASS J[1-5] ', 5)\nc.out('C109', CH, r'^ *[0-9]+ COST (?:apply good|join join_r2_good) rc 0 seconds ', 2)\n"),
    ("c.out('C84', CH, r'^ *[0-9]+ PASS J1 ')", "c.out('C84', SU, r'^ *[0-9]+ PASS J1 ')"),
    ("c.write(sys.argv[1], TEXT)", "import re  # noqa: E402\nleft = re.findall(r'(?<!\\{)\\{(?!NOW)[A-Z][A-Z0-9_]*\\}', TEXT)\nif left:\n    sys.exit('UNFILLED %s' % left)\nc.write(sys.argv[1], TEXT)"),
])
r = X / 'total_1225'
edit(r / 'DRAFT_REPORT.md', [("12 月的合成账本把次序打乱过，那时能查出 [N05]。", "12 月的合成账本把次序打乱过，那时能查出 [C83]。")])
edit(r / 'build_report.py', [("c.out('C35', R /", "c.out('C83', X / 'site241/out/c42_kept_01.txt', r'^/home/thsxw/cl829_mtr_apply/run_04/WORLD\\.log:53:PASS SELFTEST top1 = kept position 0 is seen .')\nc.out('C35', R /")])
print('PATCHED')
