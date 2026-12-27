from pathlib import Path
p = Path('make_fill.py'); s = p.read_text(encoding='utf-8')
def swap(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:60])
    return s.replace(a, b)
start, end = s.index('# ---- development whole chain'), s.index("F['_claims_report'] = CL\n")
new = '''# ---- development whole chain
C = REC / 'chain.log'
cl = lines(C)
mins = lambda x: '%d 分钟' % max(1, round(float(x) / 60))
if 'RESULT: PASS' in cl:
    npass, nfail = (sum(bool(re.match(r'^ *\\\\d+ %s ' % w, x)) for x in cl) for w in ('PASS', 'FAIL'))
    assert nfail == 0
    cost = {(m.group(1), m.group(2)): float(m.group(3)) for x in cl for m in [re.match(r'^ *\\\\d+ COST (apply|join) (\\\\S+) rc \\\\d+ seconds (\\\\d+)$', x)] if m}
    fit = [int(m.group(1)) for x in cl for m in [re.match(r'^ *\\\\d+ FIT_RECEIPT \\\\d+ SUCCESS 0 seconds (\\\\d+)$', x)] if m]
    j3, j4 = ([x for x in cl if re.match(r'^ *\\\\d+ PASS %s ' % k, x)][0] for k in ('J3', 'J4'))
    refused = sum(' PASS A9 refuses ' in x for x in cl)
    faults = len({x.split(' SELFTEST ')[1].split(' is seen')[0] for x in cl if ' PASS SELFTEST ' in x})
    assert len(fit) == 3
    out('C47', C, r'^RESULT: PASS$')
    out('C48', C, r'^ *\\\\d+ PASS ', npass)
    out('C49', C, r'^ *\\\\d+ PASS A9 refuses ', refused)
    out('C50', C, r'^ *\\\\d+ PASS J[1-5] ', 5)
    out('C51', C, r'^ *\\\\d+ FIT_RECEIPT \\\\d+ SUCCESS 0 seconds ', 3)
    out('C52', C, r'^ *\\\\d+ COST (apply|join) (good|join_r2_good) rc 0 seconds ', 2)
    F['CHAIN_LINE'] = '跑通了，%d 项核对全过 [C47][C48]。' % npass
    F['CHAIN_TABLE'] = '\\\\n'.join(['|步骤|结果|', '|---|---|', '|三颗盲拟合|三颗都成功，各 %s 到 %s [C51]|' % (mins(min(fit)), mins(max(fit))),
        '|施加，对照另写的逐窗重算|两套阈值下，每个臂、名单、菜单都一致；故意改错的 %d 种都被查出 [C48]|' % faults,
        '|该拒的情形|%d 种都停下，没留下包 [C49]|' % refused,
        '|接标签第 2 版|登记结果和第 1 版逐字节相同；只多存三秒终点误差，标“描述用”，不进统计 [C50]|',
        '|两种误差，对照另算的|逐动作和逐臂相差都小于一亿分之一毫米 [C50]|',
        '|用时|施加约 %s，接标签约 %s [C52]|' % (mins(cost['apply', 'good']), mins(cost['join', 'join_r2_good']))])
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
    cost = {m.group(1): json.loads(m.group(2)) for x in t for m in [re.match(r'^COST (.*?) (\\\\{.*)$', x)] if m}
    assert set(STEPS) <= set(cost), sorted(cost)
    pack, = [x.split()[1] for x in t if x.startswith('PACKING_RECEIPT ')]
    assert pack == WANT_PACK[sd], pack
    full[sd] = dict(count=p[0].split()[2], refusals=sum(x.startswith('PASS R03 refused before the label file: ') for x in t), hours=sum(v['seconds'] for v in cost.values()) / 3600, score=cost['scoring, both ledgers']['seconds'] / 3600,
                    peak=max(v['largest_process_GiB'] for v in cost.values()), low=min(v['least_available_GiB'] for v in cost.values()))
    a = 53 + 2 * k
    out('C%d' % a, src, r'^REHEARSAL PASS %s \\\\[\\\\]$' % p[0].split()[2])
    out('C%d' % (a + 1), src, r'^PACKING_RECEIPT %s$' % pack)
    F['FULL' + sd] = '%s 项全过 [C%d]。用时 %.1f 小时，单个进程最多用 %.1f GB 内存 [N05]。装批比对的回执和 118 上那份逐字节相同 [C%d]' % (p[0].split()[2].split('/')[0], a, full[sd]['hours'], full[sd]['peak'], a + 1)
if len(full) == 2:
    assert len({v['refusals'] for v in full.values()}) == len({v['count'] for v in full.values()}) == 1
    F.update(FULL_LINE='06、07 全量合成标签演练都全过；真读标签仍等四次签字 [C53][C55]。', REFUSALS=str(full['06']['refusals']), _refusals=full['06']['refusals'], _full_count=full['06']['count'])
    F['COST_ROWS'] = '\\\\n'.join('|%s [C%d]|%.1f 小时|%.1f 小时|%.1f GB|%.0f GB|' % (sd, c, v['hours'], v['score'], v['peak'], v['low']) for (sd, v), c in zip(sorted(full.items()), (36, 37)))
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
free = [int(m.group(1)) for x in (lines(WL) if WL.is_file() else []) for m in [re.match(r'^host: .* free +(\\\\d+)G ', x)] if m]
if free and not any(x.startswith('full') for x in todo):
    F.update(DISK='%d GB' % min(free), _disk='%dG' % min(free), _disk_n=free.count(min(free)))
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
out('C63', J, r'^PAIR K7 alone_vs_(first_in_natural|last_in)_batch .*top1 0 keptset 0 >0\\\\.1mm 9 >1mm 2$', 2)
k7 = sorted(R.glob('score_gates_lookc_k7read_a02_*.txt'))
kt = lines(k7[-1]) if k7 else []
if any(x.startswith('VERDICT ') for x in kt):
    crit = [x for x in kt if re.match(r'^(PASS|FAIL) F[1-5]$', x)]
    F['_k7'] = [x for x in kt if x.startswith(('FACT ', 'VERDICT ', 'CONTROL '))]
    assert len(crit) == 5
    if all(x.startswith('PASS') for x in crit) and any(x == 'VERDICT cause established: single-precision rounding, amplified by map selection' for x in kt):
        out('C64', k7[-1], r'^PASS F[1-5]$', 5)
        out('C65', k7[-1], r'^VERDICT cause established: single-precision rounding, amplified by map selection$')
        F['S08_LINE'] = '生产前核对做完；三处超过 1 毫米的都查明是单精度舍入 [C61][C65]。两份作业已备好，等放行件。'
        F['S08_TABLE'] = '\\\\n'.join(['|核对|结果|', '|---|---|', '|作业齐全、批内位置和组成、造的未来字段不改输出|过 [C59]|', '|两张卡对照|正式账和证书账各 18,832 个动作，逐字节相同 [C60]|',
            '|换批大小，两种比法|各有 15 个动作超过 1 毫米，最大 23.5 毫米；首选和保留的六条都没变 [C62]。**超线**，查因五条全过，原因是单精度舍入，被选折线那一步放大 [C61]|',
            '|2,915 窗原生输入，单独跑和同批跑|2 窗超过 1 毫米，最大 19.7 毫米；首选没变 [C63]。**超线**，查因五条全过，原因相同 [C64][C65]|', '',
            '1 毫米线没有动，照“超线”登记 [N05]。照你给 06、07 的处置办法，08 可以进生产，只差放行件 [N04]。'])
    else:
        todo.append('K7 RULE NOT HELD: stop and report')
else:
    todo.append('k7')
F['_todo'] = todo
'''.replace('\\\\', '\\')
s = s[:start] + new + s[end:]
s = swap(s, "    F['_claims_report'] = CL + e.pop('_claims_report', [])", "    F['_claims_report'] = CL + e.pop('_claims_report', [])")
p.write_bytes(s.encode('utf-8'))
for name, anchor in (('build_report.py', "for cid, kind, path, *rest in FILL['_claims_report']:"), ('build_scoring_r2.py', "def fill(name):")):
    q = Path(name); t = q.read_text(encoding='utf-8')
    if "FILL['_todo']" not in t:
        t = swap(t, anchor, "if FILL['_todo'] and '--draft' not in sys.argv:\n    sys.exit('NOT FINISHED %s' % FILL['_todo'])\n" + ('\n\n' if anchor.startswith('def') else '') + anchor)
        q.write_bytes(t.encode('utf-8'))
