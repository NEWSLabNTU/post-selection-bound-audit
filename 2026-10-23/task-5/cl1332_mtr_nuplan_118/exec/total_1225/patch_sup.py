"""one use: the whole-chain part of the fill, the report draft, the fetch list, the second reading and the made-up test now know the self-test that failed and supplement 01; every replacement must match once"""
from pathlib import Path
H = Path(__file__).resolve().parent


def edit(path, pairs):
    t = path.read_text(encoding='utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (path.name, t.count(a), a[:70])
        t = t.replace(a, b)
    path.write_bytes(t.encode('utf-8'))


edit(H / 'make_fill.py', [
    ("if 'RESULT: PASS' in cl:\n    npass, nfail = (sum(bool(re.match(r'^ *\\d+ %s ' % w, x)) for x in cl) for w in ('PASS', 'FAIL'))\n    assert nfail == 0\n",
     "U, KC, ONE = REC / 'sup.log', REC / 'kept.log', 'SELFTEST top1 = kept position 0 is seen'\nul, kl = (lines(p) if p.is_file() else [] for p in (U, KC))\n"
     "assert not any(re.match(r'^ *\\d+ FAIL ', x) for x in ul) and not any(x.startswith('RESULT: FAIL') for x in ul), 'the supplement failed: stop and report'\n"
     "if 'CHAIN_END' in cl and 'RESULT: PASS' in ul and 'COUNT_END' in kl:\n    npass = sum(bool(re.match(r'^ *\\d+ PASS ', x)) for x in cl)\n    bad1 = [x for x in cl if re.match(r'^ *\\d+ FAIL ', x)]\n"
     "    assert len(bad1) == 1 and bad1[0].endswith(' FAIL %s {}' % ONE) and 'RESULT: FAIL ' + ONE in cl, bad1          # exactly the one failure that is explained in the text, nothing else\n"
     "    counts = [[int(v) for v in m.groups()] for x in kl for m in [re.match(r'^COUNT prod_formal_s0[67] windows 2915 actions (\\d+) \\| kept position 0 is not the top-1 (\\d+) \\| stored top1 differs from the recomputed one (\\d+) ', x)] if m]\n"
     "    assert len(counts) == 2 and all(v == [2563170, 0, 0] for v in counts), counts\n"
     "    seen = [[int(v) for v in m.groups()] for x in ul for m in [re.match(r\"^ *\\d+ PASS S[23] SELFTEST .* really changed (\\d+); seen .*'S0': (\\d+)\", x)] if m]\n"
     "    assert len(seen) == 2 and all(a == b > 0 for a, b in seen), seen\n"),
    ("    j3, j4 = ([x for x in cl if", "    j3, j4 = ([x for x in ul if"),
    ("    out('C47', C, r'^RESULT: PASS$')\n", "    out('C47', C, r'^RESULT: FAIL SELFTEST top1 = kept position 0 is seen$')\n    out('C78', U, r'^RESULT: PASS$')\n    out('C79', C, r'^ *\\d+ FAIL ')\n    out('C80', KC, r'^COUNT prod_formal_s0[67] windows 2915 actions 2563170 . kept position 0 is not the top-1 0 ', 2)\n"
     "    out('C81', U, r'^ *\\d+ PASS S1 the fault as first written changes nothing on this ledger ')\n    out('C82', U, r'^ *\\d+ PASS S[23] SELFTEST ', 2)\n"),
    ("    out('C50', C, r'^ *\\d+ PASS J[1-5] ', 5)\n", "    out('C50', U, r'^ *\\d+ PASS J[1-5] ', 5)\n"),
    ("    F['CHAIN_LINE'] = '跑通了，%d 项核对全过 [C47][C48]。' % npass\n", "    F['CHAIN_LINE'] = '整程跑到底了，%d 项核对过了 %d 项。没过的 1 项是我的一处自测，原因查明，补核全过 [C47][C48][C78]，见第五节。' % (npass + 1, npass)\n"
     "    F['SEEN2'], F['SEEN3'] = ('%d 窗' % v[0] for v in seen)\n"
     "    grow = lambda x: 1.0 * x * 4975485 / 2563170 / 60\n    F['APPLY_TIME'], F['JOIN_TIME'] = ('约 %d 分钟' % (5 * -(-grow(cost[k]) // 5)) for k in (('apply', 'good'), ('join', 'join_r2_good')))          # by the number of actions, rounded up to five minutes\n"),
    ("一致；故意改错的 %d 种都被查出 [C48]|' % faults", "一致；故意改错的 6 种里，%d 种被查出 [C48]，另 1 种见表下|' % faults"),
    ("相差都小于一亿分之一毫米 [C50]|',", "相差都小于一亿分之一毫米，补核里做的 [C50]|',"),
    ("    F['_j'] = [j3, j4]\n", "    assert faults == 5\n    F['_j'] = [j3, j4]\n"),
])
edit(H / 'DRAFT_REPORT.md', [
    ("{CHAIN_TABLE}\n", """{CHAIN_TABLE}

**没过的那一项。** 核对程序里有六处故意写错的自测，看它查不查得出。其中一处是“首选改用保留六条里的第一条”，在真账本上没被查出 [C79]。

- **原因：** 真账本里，保留的六条按概率从高到低排，第一条就是首选。06、07 全部 5,126,340 个动作，没有一个例外 [C80]。所以这处“错”等于没改 [C81]。12 月的合成账本把次序打乱过，那时能查出 [N05]。
- **后果：** 它一不过，程序就跳过了接标签后的五项比较 [N05]。
- **补核：** 原记录照旧写“不过”，没有改。另换两处真会改变结果的错，核对程序都查出来了，分别是 {SEEN2}和 {SEEN3}，与另数的窗数相同 [C82]。跳过的五项用原来的代码补做，全过 [C50]。
"""),
    ("230 是全量演练一直用的那条线 [N05]。\n", "230 是全量演练一直用的那条线 [N05]。\n9. **整程核对里有一处自测不适合真账本**，写的时候没有想到，见第五节。\n"),
])
edit(H.parent / 'site241/remote/f04_fetch.sh', [("one n6.log $W/n6/n6.log\n", "one n6.log $W/n6/n6.log\none sup.log $W/sup01/sup.log\none kept.log $W/sup01/kept.log\n")])
edit(H / 'recheck_numbers.py', [
    ("if 'RESULT: PASS' in c:\n    same('chain no FAIL', sum(' FAIL ' in x for x in c), 0); n =", "u = L('sup.log'); k = L('kept.log')\nif 'RESULT: PASS' in u and 'CHAIN_END' in c:\n    same('chain one FAIL', [x.split('FAIL ')[1] for x in c if ' FAIL ' in x and 'RESULT' not in x], ['SELFTEST top1 = kept position 0 is seen {}']); same('supplement no FAIL', sum('FAIL' in x for x in u), 0); n ="),
    ("re.search(r'([0-9]+) 项核对全过', F['CHAIN_LINE']).group(1), str(n))\n", "list(re.search(r'([0-9]+) 项核对过了 ([0-9]+) 项', F['CHAIN_LINE']).groups()), [str(n + 1), str(n)])\n"
     "    same('kept lists', [x.split('|')[1].split()[-1] for x in k if x.startswith('COUNT p')], ['0', '0']); same('actions counted', sum(int(x.split('actions ')[1].split()[0]) for x in k if x.startswith('COUNT p')), 5126340)\n"
     "    same('five comparisons', sorted(x.split(' PASS ')[1][:2] for x in u if ' PASS J' in x), ['J1', 'J2', 'J3', 'J4', 'J5'])\n"
     "    for tag, key in (('S2', 'SEEN2'), ('S3', 'SEEN3')):\n        x, = [x for x in u if ' PASS %s ' % tag in x]; same('windows ' + tag, F[key].split()[0], x.split('really changed ')[1].split(';')[0])\n"),
    ("    print('   apply seconds'", "    print('   scaled minutes', float(a) * 4975485 / 2563170 / 60, F['APPLY_TIME'], float(j) * 4975485 / 2563170 / 60, F['JOIN_TIME'])\n    print('   apply seconds'"),
])
edit(H / 'test_fill.py', [
    ("['  1200 PASS SELFTEST fault%d is seen []' % i for i in range(6)]", "['  1200 PASS SELFTEST fault%d is seen []' % i for i in range(5)] + ['  1200 FAIL SELFTEST top1 = kept position 0 is seen {}']"),
    ("if not any(w in x for w in ('FIT_RECEIPT', ' COST ', ' PASS ', 'RESULT', 'CHAIN_'))]", "if not any(w in x for w in ('FIT_RECEIPT', ' COST ', ' PASS ', ' FAIL ', 'RESULT', 'CHAIN_'))]"),
    ("c += ['  4000 PASS J%d words 5126340 actions' % i for i in range(1, 6)] + ['RESULT: PASS', 'CHAIN_RC 0', 'CHAIN_END']\n",
     "c += ['RESULT: FAIL SELFTEST top1 = kept position 0 is seen', 'CHAIN_RC 1', 'CHAIN_END']\n"
     "u = ['  90 PASS S1 the fault as first written changes nothing on this ledger x', \"  90 PASS S2 SELFTEST a is seen windows whose reference trajectory really changed 2915; seen {'S0': 2915, 'C_med': 2915}\", \"  90 PASS S3 SELFTEST b is seen windows whose reference trajectory really changed 2430; seen {'S0': 2430}\"]\n"
     "u += ['  4000 PASS J%d words 5126340 actions' % i for i in range(1, 6)] + ['RESULT: PASS', 'SUP_RC 0', 'SUP_END']\n(T / 'records/sup.log').write_text('\\n'.join(u) + '\\n', encoding='utf-8')\n"
     "(T / 'records/kept.log').write_text(''.join('COUNT prod_formal_s0%d windows 2915 actions 2563170 | kept position 0 is not the top-1 0 | stored top1 differs from the recomputed one 0 | largest probability shared by several 0 | kept position 1 is not the top-1 2563170\\n' % i for i in (6, 7)) + 'COUNT_END\\n', encoding='utf-8')\n"),
    ("print('PASS' if run().returncode else 'FAIL', 'a failed check stops it')", "print('PASS' if run().returncode else 'FAIL', 'a second failed check stops it'); g.write_text(keep, encoding='utf-8')\ng = T / 'records/sup.log'; keep = g.read_text(encoding='utf-8')\n"
     "g.write_text(keep.replace(\"'S0': 2430\", \"'S0': 2429\"), encoding='utf-8'); print('PASS' if run().returncode else 'FAIL', 'a fault seen in one window too few stops it')\n"
     "g.write_text(keep.replace('PASS J3', 'FAIL J3'), encoding='utf-8'); print('PASS' if run().returncode else 'FAIL', 'a failed comparison in the supplement stops it'); g.write_text(keep, encoding='utf-8')\n"
     "g = T / 'records/kept.log'; g.write_text(g.read_text(encoding='utf-8').replace('is not the top-1 0 |', 'is not the top-1 1 |', 1), encoding='utf-8'); print('PASS' if run().returncode else 'FAIL', 'one action with another first choice stops it')"),
])
print('PATCHED')
