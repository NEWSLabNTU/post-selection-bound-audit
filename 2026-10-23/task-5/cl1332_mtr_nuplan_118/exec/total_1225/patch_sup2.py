# -*- coding: utf-8 -*-
"""Supplement 01 ended with one failure of its own (J5, a word search that hits an old column name); supplement 02 checks that property.  Adapt fill, recheck, test, report and walk.  Each replacement must hit once."""
import shutil
from pathlib import Path
H = Path(__file__).resolve().parent
X = H.parent
ONE = 'J5 the endpoint numbers are marked descriptive and stay out of the statistics'


def patch(p, pairs):
    keep = p.with_name(p.stem + '.before_sup2' + p.suffix)
    assert not keep.exists(), keep
    t = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (p.name, t.count(a), a[:90])
        t = t.replace(a, b)
    shutil.copyfile(p, keep)
    p.write_bytes(t.encode('utf-8'))
    print('OK', p.name, len(pairs))


patch(X / 'site241/remote/f04_fetch.sh', [('one kept.log $W/sup01/kept.log\n', 'one kept.log $W/sup01/kept.log\none sup2.log $W/sup02/sup02.log\n')])

patch(H / 'make_fill.py', [
    ("U, KC, ONE = REC / 'sup.log', REC / 'kept.log', 'SELFTEST top1 = kept position 0 is seen'\nul, kl = (lines(p) if p.is_file() else [] for p in (U, KC))\n",
     "U, KC, U2, ONE, TWO = REC / 'sup.log', REC / 'kept.log', REC / 'sup2.log', 'SELFTEST top1 = kept position 0 is seen', '%s'\nul, kl, u2 = (lines(p) if p.is_file() else [] for p in (U, KC, U2))\n" % ONE),
    ("assert not any(re.match(r'^ *\\d+ FAIL ', x) for x in ul) and not any(x.startswith('RESULT: FAIL') for x in ul), 'the supplement failed: stop and report'\n",
     "assert all(x.rstrip().endswith(' FAIL ' + TWO) for x in ul if re.match(r'^ *\\d+ FAIL ', x)) and all(x == 'RESULT: FAIL ' + TWO for x in ul if x.startswith('RESULT: FAIL')), 'the supplement failed in another way: stop and report'\nassert not any(re.match(r'^(?:RESULT: )?FAIL ', x) for x in u2), 'supplement 02 failed: stop and report'\n"),
    ("if 'CHAIN_END' in cl and 'RESULT: PASS' in ul and 'COUNT_END' in kl:\n",
     "if 'CHAIN_END' in cl and 'RESULT: FAIL ' + TWO in ul and 'RESULT: PASS' in u2 and 'COUNT_END' in kl:\n    assert sum(bool(re.match(r'^ *\\d+ FAIL ', x)) for x in ul) == 1\n"),
    ("    out('C78', U, r'^RESULT: PASS$')\n",
     "    out('C78', U2, r'^RESULT: PASS$')\n    out('C85', U, r'^ *\\d+ FAIL J5 the endpoint numbers are marked descriptive and stay out of the statistics')\n    out('C86', U2, r'^PASS T5 the word endpoint is a column name at one place only .*\"join_r1_good\": ..\\.sentences\\.endpoints')\n    out('C87', U2, r'^PASS T[1-5] ', 5)\n    out('C88', U2, r'^PASS SELFTEST .* is refused ', 5)\n    out('C89', U2, r'^PASS T[12] the (?:first revision holds no endpoint error|statistics of both revisions are the same bytes) ', 2)\n"),
    ("    out('C50', U, r'^ *\\d+ PASS J[1-5] ', 5)\n", "    out('C50', U, r'^ *\\d+ PASS J[1-4] ', 4)\n"),
    ("没过的 1 项是我的一处自测，原因查明，补核全过 [C47][C48][C78]，见第五节。'", "没过的 1 项是我的一处自测；补核里又有 1 项没过，是我的一条检查写错了。两处原因都查明了，改对以后都过 [C47][C48][C78]，见第五节。'"),
    ("只多存三秒终点误差，标“描述用”，不进统计 [C50]|'", "只多存三秒终点误差，标“描述用”，不进统计 [C50][C87]|'")])

patch(H / 'recheck_numbers.py', [
    ("u = L('sup.log'); k = L('kept.log')\nif 'RESULT: PASS' in u and 'CHAIN_END' in c:\n", "u = L('sup.log'); k = L('kept.log'); u2 = L('sup2.log')\nif 'RESULT: PASS' in u2 and 'SUP_END' in u and 'CHAIN_END' in c:\n"),
    ("same('supplement no FAIL', sum('FAIL' in x for x in u), 0);", "same('supplement one FAIL', [x.split('FAIL ')[1].strip() for x in u if ' FAIL ' in x and 'RESULT' not in x], ['%s']); same('supplement 02 no FAIL', sum('FAIL' in x for x in u2), 0); same('supplement 02 lines', sum(x.startswith('PASS ') for x in u2), 11);" % ONE),
    ("same('five comparisons', sorted(x.split(' PASS ')[1][:2] for x in u if ' PASS J' in x), ['J1', 'J2', 'J3', 'J4', 'J5'])", "same('four comparisons', sorted(x.split(' PASS ')[1][:2] for x in u if ' PASS J' in x), ['J1', 'J2', 'J3', 'J4'])")])

patch(H / 'test_fill.py', [
    ("u += ['  4000 PASS J%d words 5126340 actions' % i for i in range(1, 6)] + ['RESULT: PASS', 'SUP_RC 0', 'SUP_END']\n",
     "u += ['  4000 PASS J%%d words 5126340 actions' %% i for i in range(1, 5)] + ['  4000 FAIL %s ', 'RESULT: FAIL %s', 'SUP_RC 1', 'SUP_END']\nshutil.copyfile(H.parent / 'site241/out/d10_sup02_01.txt', T / 'records/sup2.log')\n" % (ONE, ONE)),
    ("'a failed comparison in the supplement stops it'); g.write_text(keep, encoding='utf-8')\n",
     "'a failed comparison in the supplement stops it'); g.write_text(keep, encoding='utf-8')\ng = T / 'records/sup2.log'; keep = g.read_text(encoding='utf-8')\ng.write_text(keep.replace('PASS T4', 'FAIL T4').replace('RESULT: PASS', 'RESULT: FAIL T4'), encoding='utf-8'); print('PASS' if run().returncode else 'FAIL', 'a failed condition of supplement 02 stops it'); g.write_text(keep, encoding='utf-8')\n")])

patch(H / 'DRAFT_REPORT.md', [
    ("与另数的窗数相同 [C82]。跳过的五项用原来的代码补做，全过 [C50]。\n",
     "与另数的窗数相同 [C82]。跳过的五项用原来的代码补做，前四项过 [C50]，第五项没过 [C85]。\n\n"
     "**第五项没过，也是我的检查写错了。** 要核的是：三秒终点误差标明“描述用”，不进统计。我的写法是在统计结果里找“endpoint”这个词。可统计结果里本来就有一栏叫 `endpoints`，说的是主要、次要统计终点，和三秒误差无关 [C86]。所以它跑哪一次都不会过；它以前从没跑到过这一步 [N05]。\n\n"
     "- 原记录照旧写“不过”，没有改。\n"
     "- 改成按字段名逐个查，五条全过 [C87]；造的五种错全被拒 [C88]。\n"
     "- 最硬的凭据是这两条：第一版里没有三秒误差；两版的统计结果逐字节相同 [C89]。\n"),
    ("9. **整程核对里有一处自测不适合真账本**，写的时候没有想到，见第五节。\n",
     "9. **整程核对里我写错了两处**：一处自测不适合真账本，一条检查找错了词。见第五节。\n")])

patch(X / 'heldout_prep/DRAFT_WALK_HELDOUT_r2.md', [
    ("这次在开发集上整程跑到底，结果核对过 [C81]；有一处自测要说明，见第五节。", "这次在开发集上整程跑到底，结果核对过 [C81]；我自己的核对里有两处写错，见第五节。"),
    ("因它停下而跳过的五项比较也补做了，全过 [C108]。留出那次的核对要换用这两处，不再用原来那一处 [N04]。",
     "因它停下而跳过的五项比较也补做了，前四项过 [C108]，第五项没过 [C110]。\n\n**第五项没过，是我的检查找错了词** [C110]。它在统计结果里找“endpoint”，而那里本来就有一栏叫 `endpoints`，说的是主要、次要统计终点。改成按字段名查以后，五条全过，造的五种错全被拒 [C111]。\n\n留出那次的核对，要用改对后的这两处，不再用原来的写法 [N04]。")])

patch(X / 'heldout_prep/build_walk_heldout_r2.py', [
    ("SU, KE = (X / 'total_1225/records' / n for n in ('sup.log', 'kept.log'))\nc.out('C81', SU, r'^RESULT: PASS$')\n",
     "SU, KE, S2 = (X / 'total_1225/records' / n for n in ('sup.log', 'kept.log', 'sup2.log'))\nc.out('C81', SU, r'^ *[0-9]+ PASS (?:A6 joins run to the end|J[34] (?:action|arm) losses equal the second computation) ', 3)\n"),
    ("c.out('C108', SU, r'^ *[0-9]+ PASS J[1-5] ', 5)\n",
     "c.out('C108', SU, r'^ *[0-9]+ PASS J[1-4] ', 4)\nc.out('C110', SU, r'^ *[0-9]+ FAIL J5 the endpoint numbers are marked descriptive and stay out of the statistics')\nc.out('C111', S2, r'^PASS (?:T[1-5] |SELFTEST .* is refused )', 10)\n")])
