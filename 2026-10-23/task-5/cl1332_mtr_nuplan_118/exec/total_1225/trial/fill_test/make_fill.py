"""FILL.json for the four documents: every number comes from a fetched record; a part whose record is not finished stays out and the builders then refuse.
usage: make_fill.py [--k7 RECORD]"""
import json
import re
import sys
from pathlib import Path
H = Path(__file__).resolve().parent
HH = Path('D:\\Codex\\2026-10-23\\task-5\\cl1332_mtr_nuplan_118\\exec\\total_1225')
sys.path.insert(0, str(HH.parent / 'scoring_prelaunch'))
from doclib import E, R, T5, X, lines  # noqa: E402
REC = H / 'records'
rel = lambda p: str(Path(p).resolve().relative_to(T5.resolve())).replace('\\', '/')
F, CL, todo = {}, [], []
out = lambda cid, p, regex, k=1: CL.append([cid, 'output', rel(p), regex, k])
n = lambda v: format(int(v), ',d')
F.update(_radii_line=191, _rank_line="doc['status'] == 'pass' if gate == 'RANK' else settled(", _ties_regex='^MAP_TIES .*"status": "pass"', _files_ok_n=1, _cor_line='报 07 的事后赢家里切换动作占多少')

# ---- write-back of seed 07
W = R / 'score_gates_lookc_readwb_01.txt'
tab = {m.group(1): json.loads(m.group(2)) for x in lines(W) for m in [re.match(r'^READING (\w+) (.*)$', x)] if m}
wb, = [json.loads(x[8:]) for x in lines(W) if x.startswith('WB07 r2 ')]
assert any(x == 'WB07 same numbers in both runs True' for x in lines(W)) and wb['complete'] and tab['windows'] == tab['windows_with_replacements'] == 100 and tab['replacements'] == wb['replacements'] and tab['switched'] == wb['top1_changes']
s, q, a, b = tab['switched_mm'], tab['not_switched_mm'], tab['window_max_all_mm'], tab['window_max_without_switched_mm']
out('C36', W, r'^WB07 same numbers in both runs True$')
out('C37', W, r'^READING switched %d$' % tab['switched'])
out('C38', W, r'^READING windows_with_switch %d$' % tab['windows_with_switch'])
out('C39', W, r'^READING not_switched_mm ."max": %s.*"n": %d, .*"over_1mm": %d' % (('%.4f' % (int(q['max'] * 1e4) / 1e4)).replace('.', r'\.'), q['n'], q['over_1mm']))
out('C40', W, r'^READING switched_mm ."max": %s.*"over_10mm": %d' % (('%.2f' % (int(s['max'] * 1e2) / 1e2)).replace('.', r'\.'), s['over_10mm']))
out('C41', W, r'^READING window_max_all_mm .*"over_1mm": %d' % a['over_1mm'])
out('C42', W, r'^READING window_max_without_switched_mm ."max": %s.*"over_1mm": %d' % (('%.4f' % (int(b['max'] * 1e4) / 1e4)).replace('.', r'\.'), b['over_1mm']))
out('C43', W, r'^WB07 r2 .*"over_1mm": %d, .*"replacements": %d, .*"unchanged_inputs": %d, "unchanged_inputs_max_mm": 0\.0' % (wb['over_1mm'], wb['replacements'], wb['unchanged_inputs']))
worst, = [json.loads(x[6:]) for x in lines(W) if x.startswith('WORST ')]
assert worst['top1_same']
out('C46', W, r'^WORST .*"max_xy_m": 0\.9136.*"scored_mean_mm": 0\.3286.*"top1_same": true')
F['WB_LINE'] = '\n'.join([
    '**跑完了。** 100 窗，%s 个替换动作；两遍跑出的数逐项相同 [C36]。' % n(tab['replacements']), '',
    '|更正件第三节要的量|07|', '|---|---|',
    '|首选换成另一条的动作|**%d 个**，占 %.3f%% [C37]|' % (tab['switched'], 100 * tab['switched_share']),
    '|有这种动作的窗|%d 窗，占 %d%% [C38]|' % (tab['windows_with_switch'], round(100 * tab['windows_with_switch_share'])),
    '|没换时，首选的 30 帧平均位移|中位 %.4f 毫米，第 99 百分位 %.1f，最大 %.1f；超过 1 毫米的 %d 个 [C39]|' % (q['median'], q['p99'], q['max'], q['over_1mm']),
    '|换了时，新旧首选的 30 帧平均位移|中位 %d 毫米，最大 %d；全部超过 10 毫米 [C40]|' % (round(s['median']), round(s['max'])),
    '|每窗最大位移，算全部动作|中位 %.3f 毫米，最大 %d；超过 1 毫米的 %d 窗 [C41]|' % (a['median'], round(a['max']), a['over_1mm']),
    '|每窗最大位移，去掉换了首选的动作|中位 %.3f 毫米，最大 %.1f；超过 1 毫米的 %d 窗 [C42]|' % (b['median'], b['max'], b['over_1mm']), '',
    '- **怎么读：** 在替换动作里，次序带来的底噪几乎全在那 %d 个换了首选的动作上。去掉它们，每窗事后上界因次序而变的量不超过 %.1f 毫米 [N04]。这是 07 一颗、登记的 100 窗，不外推到另两颗 [N04]。' % (tab['switched'], b['max'] + .05 if round(b['max'], 1) < b['max'] else b['max']),
    '- 输入本来就一样的 %s 个动作，两种写回的输出一点不差 [C43]。所以上表的差不是重跑噪声 [N04]。' % n(wb['unchanged_inputs']),
    '- 若看全部 64 条候选里动得最多的那一条，超过 1 毫米的有 %s 个动作 [C43]。最大的一个动了 %d 毫米，而那次首选只动了 %.2f 毫米 [C46]。' % (n(wb['over_1mm']), round(1000 * worst['max_xy_m']), worst['scored_mean_mm'])])
assert s['over_10mm'] == s['n'] and wb['unchanged_inputs_max_mm'] == 0
F['WB_STATUS'] = '有。两遍相同：%s 个替换里 %d 个换了首选，在 %d 窗 [C41]' % (n(tab['replacements']), tab['switched'], tab['windows_with_switch'])

# ---- key comparator
K = REC / 'keys.log'
npass = sum(x.startswith('PASS ') for x in lines(K))
assert 'KEYS_TEST PASS []' in lines(K)
out('C44', K, r'^KEYS_TEST PASS ')
out('C45', K, r'^PASS Q', npass - 1)
F['KEYS_LINE'] = '开发集 2,915 窗一次跑通，和四份清单比，多、少、重复、不合格全是 0；造了 16 种坏例和 3 种该拒的配置，都被查出或拒绝 [C44][C45]。'
bad = [x for x in lines(K) if re.match(r'^PASS Q[1-5] ', x) and ' rc 3 ' in x]
ref = [x for x in lines(K) if x.startswith('PASS Q7 ')]
F['KEYS_LINE'] = F['KEYS_LINE'].replace('16 种', '%d 种' % len(bad)).replace('3 种该拒', '%d 种该拒' % len(ref))

# ---- development whole chain
C = REC / 'chain.log'
cl = lines(C)
mins = lambda x: '%d 分钟' % max(1, round(float(x) / 60))
U, KC, U2, ONE, TWO = REC / 'sup.log', REC / 'kept.log', REC / 'sup2.log', 'SELFTEST top1 = kept position 0 is seen', 'J5 the endpoint numbers are marked descriptive and stay out of the statistics'
ul, kl, u2 = (lines(p) if p.is_file() else [] for p in (U, KC, U2))
assert all(x.rstrip().endswith(' FAIL ' + TWO) for x in ul if re.match(r'^ *\d+ FAIL ', x)) and all(x == 'RESULT: FAIL ' + TWO for x in ul if x.startswith('RESULT: FAIL')), 'the supplement failed in another way: stop and report'
assert not any(re.match(r'^(?:RESULT: )?FAIL ', x) for x in u2), 'supplement 02 failed: stop and report'
if 'CHAIN_END' in cl and 'RESULT: FAIL ' + TWO in ul and 'RESULT: PASS' in u2 and 'COUNT_END' in kl:
    assert sum(bool(re.match(r'^ *\d+ FAIL ', x)) for x in ul) == 1
    npass = sum(bool(re.match(r'^ *\d+ PASS ', x)) for x in cl)
    bad1 = [x for x in cl if re.match(r'^ *\d+ FAIL ', x)]
    assert len(bad1) == 1 and bad1[0].endswith(' FAIL %s {}' % ONE) and 'RESULT: FAIL ' + ONE in cl, bad1          # exactly the one failure that is explained in the text, nothing else
    counts = [[int(v) for v in m.groups()] for x in kl for m in [re.match(r'^COUNT prod_formal_s0[67] windows 2915 actions (\d+) \| kept position 0 is not the top-1 (\d+) \| stored top1 differs from the recomputed one (\d+) ', x)] if m]
    assert len(counts) == 2 and all(v == [2563170, 0, 0] for v in counts), counts
    seen = [[int(v) for v in m.groups()] for x in ul for m in [re.match(r"^ *\d+ PASS S[23] SELFTEST .* really changed (\d+); seen .*'S0': (\d+)", x)] if m]
    assert len(seen) == 2 and all(a == b > 0 for a, b in seen), seen
    cost = {(m.group(1), m.group(2)): float(m.group(3)) for x in cl for m in [re.match(r'^ *\d+ COST (apply|join) (\S+) rc \d+ seconds (\d+)$', x)] if m}
    fit = [int(m.group(1)) for x in cl for m in [re.match(r'^ *\d+ FIT_RECEIPT \d+ SUCCESS 0 seconds (\d+)$', x)] if m]
    j3, j4 = ([x for x in ul if re.match(r'^ *\d+ PASS %s ' % k, x)][0] for k in ('J3', 'J4'))
    refused = sum(' PASS A9 refuses ' in x for x in cl)
    faults = len({x.split(' SELFTEST ')[1].split(' is seen')[0] for x in cl if ' PASS SELFTEST ' in x})
    assert len(fit) == 3
    out('C47', C, r'^RESULT: FAIL SELFTEST top1 = kept position 0 is seen$')
    out('C78', U2, r'^RESULT: PASS$')
    out('C85', U, r'^ *\d+ FAIL J5 the endpoint numbers are marked descriptive and stay out of the statistics')
    out('C86', U2, r'^PASS T5 the word endpoint is a column name at one place only .*"join_r1_good": ..\.sentences\.endpoints')
    out('C87', U2, r'^PASS T[1-5] ', 5)
    out('C88', U2, r'^PASS SELFTEST .* is refused ', 5)
    out('C89', U2, r'^PASS T1 the first revision holds no endpoint error ')
    out('C90', U2, r'^PASS T2 the statistics of both revisions are the same bytes ')
    out('C79', C, r'^ *\d+ FAIL ')
    out('C80', KC, r'^COUNT prod_formal_s0[67] windows 2915 actions 2563170 . kept position 0 is not the top-1 0 ', 2)
    out('C81', U, r'^ *\d+ PASS S1 the fault as first written changes nothing on this ledger ')
    out('C82', U, r'^ *\d+ PASS S[23] SELFTEST ', 2)
    out('C48', C, r'^ *\d+ PASS ', npass)
    out('C49', C, r'^ *\d+ PASS A9 refuses ', refused)
    out('C50', U, r'^ *\d+ PASS J[1-4] ', 4)
    out('C51', C, r'^ *\d+ FIT_RECEIPT \d+ SUCCESS 0 seconds ', 3)
    out('C52', C, r'^ *\d+ COST [a-z]+ [a-z0-9_]*good rc 0 seconds ', 3)
    F['CHAIN_LINE'] = '整程跑到底了，%d 项核对过了 %d 项。没过的 1 项是我的一处自测；补核里又有 1 项没过，是我的一条检查写错了。两处原因都查明了，改对以后都过 [C47][C48][C78]，见第五节。' % (npass + 1, npass)
    F['SEEN2'], F['SEEN3'] = ('{:,} 窗'.format(v[0]) for v in seen)
    grow = lambda x: 1.0 * x * 4975485 / 2563170 / 60
    F['APPLY_TIME'], F['JOIN_TIME'] = ('约 %d 分钟' % (5 * -(-grow(cost[k]) // 5)) for k in (('apply', 'good'), ('join', 'join_r2_good')))          # by the number of actions, rounded up to five minutes
    F['CHAIN_TABLE'] = '\n'.join(['|步骤|结果|', '|---|---|', '|三颗盲拟合|三颗都成功，各 %d 到 %d 分钟 [C51]|' % (round(min(fit) / 60), round(max(fit) / 60)),
        '|施加，对照另写的逐窗重算|两套阈值下，每个臂、名单、菜单都一致；故意改错的 6 种里，%d 种被查出 [C48]，另 1 种见表下|' % faults,
        '|该拒的情形|%d 种都停下，没留下包 [C49]|' % refused,
        '|接标签第 2 版|登记结果和第 1 版逐字节相同；只多存三秒终点误差，标“描述用”，不进统计 [C50][C87]|',
        '|两种误差，对照另算的|逐动作和逐臂相差都小于一亿分之一毫米，补核里做的 [C50]|',
        '|用时|施加约 %s，接标签约 %s [C52]|' % (mins(cost['apply', 'good']), mins(cost['join', 'join_r2_good']))])
    assert faults == 5
    F['_j'] = [j3, j4]
else:
    todo.append('chain')

# ---- full rehearsals
STEPS = ('a1', 'f3', 'packing comparison', 'refusals', 'scoring, both ledgers')
WANT_PACK = {'06': '55270a18e161d05f983f783f0fb9f826156647523d161fa15573b23c7dc2a505', '07': '94593ef5a523dd70ba0dfb484a8fd61850a28f092e66b9d811848cd41f3bf711'}
full = {}
for k, sd in enumerate(('06', '07')):
    src = REC / ('full_s%s.log' % sd)
    t = lines(src)
    p = [x for x in t if x.startswith('REHEARSAL PASS')]
    if not p or not any(x.endswith(' FULL_END') or x == 'FULL_END' for x in t):
        todo.append('full ' + sd)
        continue
    cost = {m.group(1): json.loads(m.group(2)) for x in t for m in [re.match(r'^COST (.*?) (\{.*)$', x)] if m}
    assert set(STEPS) <= set(cost), sorted(cost)
    pack, = [x.split()[1] for x in t if x.startswith('PACKING_RECEIPT ')]
    assert pack == WANT_PACK[sd], pack
    full[sd] = dict(count=p[0].split()[2], refusals=sum(x.startswith('PASS R03 refused before the label file: ') for x in t), hours=sum(v['seconds'] for v in cost.values()) / 3600, score=cost['scoring, both ledgers']['seconds'] / 3600,
                    peak=max(v['largest_process_GiB'] for v in cost.values()), low=min(v['least_available_GiB'] for v in cost.values()))
    a = 53 + 2 * k
    out('C%d' % a, src, r'^REHEARSAL PASS %s \[\]$' % p[0].split()[2])
    out('C%d' % (a + 1), src, r'^PACKING_RECEIPT %s$' % pack)
    F['FULL' + sd] = '%s 项全过 [C%d]。用时 %.1f 小时，单个进程最多用 %.1f GiB 内存 [N05]。装批比对的回执和 118 上那份逐字节相同 [C%d]' % (p[0].split()[2].split('/')[0], a, full[sd]['hours'], full[sd]['peak'], a + 1)
if len(full) == 2:
    assert len({v['refusals'] for v in full.values()}) == len({v['count'] for v in full.values()}) == 1
    F.update(FULL_LINE='06、07 全量合成标签演练都全过；真读标签仍等四次签字 [C53][C55]。', REFUSALS=str(full['06']['refusals']), _refusals=full['06']['refusals'], _full_count=full['06']['count'])
    F['COST_ROWS'] = '\n'.join('|%s [C%d]|%.1f 小时|%.1f 小时|%.1f GiB|%.0f GiB|' % (sd, c, v['hours'], v['score'], v['peak'], v['low']) for (sd, v), c in zip(sorted(full.items()), (36, 37)))
else:
    F.update(_refusals=36, _full_count='60/60')          # trial values from the small rehearsal; _todo keeps the final build shut
F['_full'] = full

# ---- the disposition trial in the entry's own mode
dis = {}
for k, sd in enumerate(('06', '07')):
    src = REC / ('disp_s%s.log' % sd)
    t = [x for x in lines(src) if re.match(r'^DISPOSITIONS 202610%s PASS ' % sd, x)]
    if not t:
        todo.append('disp ' + sd)
        continue
    dis[sd] = t[0].split()[3]
    out('C%d' % (57 + k), src, r'^DISPOSITIONS 202610%s PASS %s$' % (sd, dis[sd]))
if len(dis) == 2:
    F['DISP241'] = '同一组情形在 241 上、用评分入口自己的装批回执又跑了一遍，06 是 %s，07 是 %s，全对 [C57][C58]。' % (dis['06'], dis['07'])

# ---- the disk while the rehearsals ran: the lowest of the looks
WL = REC / 'watch241.txt'
free = [int(m.group(1)) for x in (lines(WL) if WL.is_file() else []) for m in [re.match(r'^.* free +(\d+)G ', x)] if m]
if free and not any(x.startswith('full') for x in todo):
    F.update(DISK='%d GiB' % min(free), _disk='%dG' % min(free), _disk_n=free.count(min(free)))
else:
    F.update(_disk='267G', _disk_n=1)
    todo.append('disk')

# ---- seed 08
J = R / 's08_judge_read13.txt'
S13 = R / 's08_checks_read_13.txt'
out('C59', J, r'^PASS K[158] ', 3)
out('C60', S13, r'^PASS K4[fc] equal 18832 of 18832$', 2)
out('C61', S13, r'^VERDICT cause established: single-precision rounding, amplified by map selection$', 2)
out('C62', J, r'^PAIR K6[ab] .* top1 0 keptset 0 .* >1mm 15$', 2)
out('C63', J, r'^PAIR K7 alone_vs_[fl][a-z_]*_batch .*top1 0 keptset 0 >0\.1mm 9 >1mm 2$', 2)
k7 = sorted(R.glob('score_gates_lookc_k7read_a02_*.txt'))
kt = lines(k7[-1]) if k7 else []
if any(x.startswith('VERDICT ') for x in kt):
    crit = [x for x in kt if re.match(r'^(PASS|FAIL) F[1-5]$', x)]
    F['_k7'] = [x for x in kt if x.startswith(('FACT ', 'VERDICT ', 'CONTROL '))]
    assert len(crit) == 5
    if all(x.startswith('PASS') for x in crit) and any(x == 'VERDICT cause established: single-precision rounding, amplified by map selection' for x in kt):
        out('C64', k7[-1], r'^PASS F[1-5]$', 5)
        out('C65', k7[-1], r'^VERDICT cause established: single-precision rounding, amplified by map selection$')
        out('C67', R / 's08_start_prod_01.txt', r'^2026-12-25T21:50:56\+08:00 start prod_formal_s08 waits 0 failures 0 second_card_mib 0$')
        out('C66', k7[-1], r'^FACT control: 5 of 9 listed windows above 0\.1 mm again, 0 other windows above 0\.1 mm, map selection changed by the functions alone in 4 windows$')
        FE = R / 'score_gates_lookc_prod08_formal_end_01.txt'
        out('C68', FE, r'^2026-12-26T01:20:54\+08:00 end prod_formal_s08 rc 0$')
        out('C69', FE, r'^RESULT ."actions": 2563170, .*"complete": true, .*"job": "prod_formal_s08", .*"labels_read": false, .*"missing": 0, .*"seconds": 12594\.9, ')
        out('C70', FE, r'^."event": "second_card", "free": true, ')
        F['S08_LINE'] = '生产前核对做完。三处超过 1 毫米的，原因都是单精度舍入 [C61][C65]；单独跑那一处，实现差异没有排除 [C66]。放行件写于 12 月 25 日 21:40；正式账当晚 21:50:56 起跑 [C67]，26 日 01:20:54 跑完，2,563,170 个动作一个不缺 [C68][C69]。证书账接着用两张卡在跑 [C70]。{S08_NOW}'
        F['S08_TABLE'] = '\n'.join(['|核对|结果|', '|---|---|', '|作业齐全、批内位置和组成、造的未来字段不改输出|过 [C59]|', '|两张卡对照|正式账和证书账各 18,832 个动作，逐字节相同 [C60]|',
            '|换批大小，两种比法|各有 15 个动作超过 1 毫米，最大 23.5 毫米；首选和保留的六条都没变 [C62]。**超线**，查因五条全过，原因是单精度舍入，被选折线那一步放大 [C61]|',
            '|2,915 窗原生输入，单独跑和同批跑|2 窗超过 1 毫米，最大 19.7 毫米；首选没变 [C63]。**超线**，查因五条全过，原因相同 [C64][C65]|', '',
            '单独跑那一处要两句一起读：**原因查明，是单精度舍入** [C65]；**实现差异没有排除**，原因只是舍入时，也有可能出现这种读数 [C66]。只换注意力函数、仍用单精度时，9 个超过 0.1 毫米的窗里有 5 个再次超过，4 个窗的折线选择变了 [C66]。这个写法和 07 那次相同 [N05]。', '',
            '1 毫米线没有动，照“超线”登记 [N05]。照你给 06、07 的处置办法进生产 [N04]。'])
    else:
        todo.append('K7 RULE NOT HELD: stop and report')
else:
    todo.append('k7')

# ---- the item at the N6 start (walk only): seconds with 4 workers on every ninth development window, scaled by the number of actions
NL, ACTIONS = REC / 'n6.log', 4975485
nt = lines(NL) if NL.is_file() else []
if any(x == 'RESULT PASS' for x in nt):
    sec = [[float(v) for v in m.group(1).split()] for x in nt for m in [re.search(r' FACT item seconds, 4 workers: ([0-9. ]+); ', x)] if m][0]
    act = [int(m.group(1)) for x in nt for m in [re.search(r' FACT 324 windows, ([0-9]+) actions, ', x)] if m][0]
    pick = lambda pat: [m.groups() for x in nt for m in [re.search(pat, x)] if m][0]
    z, w = pick(r' PASS S6 without an N6 step the group .* ([0-9]+) of ([0-9]+) windows$'), pick(r' PASS S6 must fail: .* seen in ([0-9]+) of ([0-9]+) windows$')
    assert len(sec) == 6 and z[0] == z[1] and w[0] == w[1]
    up = lambda v: '%.1f' % (int(v * 10) / 10 + 0.1)          # rounded upward
    out('C72', NL, r'^RESULT PASS$')
    out('C73', NL, r'^ *[0-9]+ FACT item seconds, 4 workers: ')
    out('C74', X / 'heldout_n6/CHECK_PC_03.txt', r'^FACT gains 40 MB per ledger, 239 MB for six; Top-1 kept in memory 1\.19 GB per ledger, 7\.2 GB for six$')
    out('C75', NL, r'^ *[0-9]+ PASS S9 [a-z_]+: recorded as missing, the join ends, registered files unchanged ', 2)
    F.update(N6_MIN=up(sum(sec) / 2 * ACTIONS / act / 60), N6_MIN6=up(sum(sec) * ACTIONS / act / 60), N6_ZERO='%s 个“N6 不出手、又有合法替换”的窗次全部相同' % z[0], N6_WRONG='同样这 %s' % w[0])
else:
    todo.append('n6')
F['_todo'] = todo
F['_claims_report'] = CL
extra = H / 'FILL_EXTRA.json'          # sentences written by hand after the runs, each with its own claims
if extra.is_file():
    e = json.loads(extra.read_text(encoding='utf-8'))
    F['_claims_report'] = CL + e.pop('_claims_report', [])
    F.update(e)
(H / 'FILL.json').write_bytes((json.dumps(F, ensure_ascii=False, indent=1) + '\n').encode('utf-8'))
print('todo', todo, 'keys', sorted(k for k in F if not k.startswith('_')))
