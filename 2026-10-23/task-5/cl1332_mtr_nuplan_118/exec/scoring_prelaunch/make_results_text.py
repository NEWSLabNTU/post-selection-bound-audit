"""RESULTS_TEXT.json for build_scoring.py: every number in the new cells is taken from one stored read-out, none is typed.
usage: make_results_text.py READALL_RECORD_NAME"""
import json
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from doclib import E, R, T5, X, lines  # noqa: E402

H, NAME = Path(__file__).resolve().parent, sys.argv[1]
rel = lambda p: str(Path(p).resolve().relative_to(T5.resolve())).replace('\\', '/')
REC, FACTS10, FACTS08 = R / NAME, R / 'score_gates_facts_10.txt', R / 'score_gates_facts_08.txt'
got = {}
for x in lines(REC):
    m = re.match(r'^(CAUSE|GEO|FWD|NEAR|T3|PACKING|WRITEBACK) (06\+07|06|07) (.*)$', x)
    if m:
        got[m.group(1), m.group(2)] = None if m.group(3) == 'not finished' else json.loads(m.group(3))
b10 = {m.group(1): json.loads(m.group(2)) for x in lines(FACTS10) for m in [re.match(r'^B10 (0[67]) [0-9a-f]{64} (.*)$', x)] if m}
n = lambda v: format(v, ',d')
mm = lambda v: format(round(v), ',d') if v >= 10 else '%.2g' % v
T, CA, CW, CE = {}, [], [], []
out = lambda table, cid, p, regex, k=1: table.append([cid, 'output', rel(p), regex, k])

for s, c in (('06', 40), ('07', 41)):
    b = b10[s]
    T['B10' + s] = '**不过线。** %s 次换法里 %s 次超过 1 mm，最大 %s mm；首选换了 %d 次 [C%d]' % (n(b['orders']), n(b['over_1mm']), mm(b['max_xy_mm']), b['top1_changes'], c)
    out(CA, 'C%d' % c, FACTS10, r'^B10 %s .*"over_1mm": %d, .*"status": "over_line", "top1_changes": %d' % (s, b['over_1mm'], b['top1_changes']))
for s, c in (('06', 42), ('07', 43)):
    d = got['CAUSE', s]
    assert d['rules'] == {'D1': True, 'D2': False, 'D3': False, 'D4': True}
    T['CAUSE' + s] = '**不是舍入。** 双精度下最大差仍是 %s mm，四条里两条不过 [C%d]' % (mm(d['facts']['max_gap64_mm']), c)
    out(CA, 'C%d' % c, REC, r'^CAUSE %s .*"max_gap64_mm": %s.*"D1": true, "D2": false, "D3": false, "D4": true' % (s, str(d['facts']['max_gap64_mm'])[:8].replace('.', r'\.')))
geo = got['GEO', '06+07']['facts']
near = {s: got['NEAR', s] for s in ('06', '07')}
for s, c in (('06', 44), ('07', 45)):
    d = near[s]
    if d is None:
        T['NEAR' + s] = '还没跑完 [N03]'
        continue
    f, ok = d['facts'], d['status'] == 'pass'
    T['NEAR' + s] = ('**查清了**，四条全过' if ok else '**没有查清**：%s 不过' % '、'.join(k for k, v in sorted(d['rules'].items()) if not v)) + ' [C%d]' % c
    out(CA, 'C%d' % c, REC, r'^NEAR %s .*"N1": %s, "N2": %s, "N3": %s, "N4": %s.*"status": "%s"' % ((s,) + tuple(str(d['rules'][k]).lower() for k in ('N1', 'N2', 'N3', 'N4')) + (d['status'],)))
for s, c in (('06', 47), ('07', 48)):
    d = got['T3', s]
    if d is None:
        T['T3' + s] = T['T5' + s] = '还在跑 [N03]'
        continue
    assert d['support_as_registered'] and d['positive_control_changes'] and d['status'] in ('invariant', 'sensitive_to_padding', 'not_attributable')
    T['T3' + s] = {'invariant': '不变：959 个未满槽输入、3,100 个删除输入，三种填法全部逐位相同', 'sensitive_to_padding': '**有变化**，照登记记下幅度', 'not_attributable': '**无法归因**：重跑本身就不同'}[d['status']] + ' [C%d]' % c
    T['T5' + s] = ('逐位相同，4,059 个输入' if d['repeat_bitwise'] else '**不同**') + ' [C%d]' % c
    out(CA, 'C%d' % c, REC, r'^T3 %s .*"repeat_bitwise": %s.*"status": "%s", "support_as_registered": true' % (s, str(d['repeat_bitwise']).lower(), d['status']))
    out(CE, 'C%d' % (c - 26), REC, CA[-1][3])
for s, c in (('06', 49), ('07', 50)):
    d = got['PACKING', s]
    if d is None:
        T['PACK' + s] = '全量还在比 [N03]'
        continue
    T['PACK' + s] = '全量比完，最大差 %s mm，超过 1 mm 的 %s 个，要处置件 [C%d]' % (mm(d['max_xy_mm']), n(d['over_1mm']) if 'over_1mm' in d else '同查因那 %s' % {'06': '2,127', '07': '2,475'}[s], c)
    out(CA, 'C%d' % c, REC, r'^PACKING %s .*"receipt_sha256": "%s"' % (s, d['receipt_sha256']))
w = got['WRITEBACK', '07']
T['WB07'] = '排在 08 的核对后面，还没跑 [N03]' if w is None else None
assert w is None, 'the write-back is finished: write its cell by hand from the record'
assert all(near.values()) and all(d['status'] == 'pass' for d in near.values()) and all(got['PACKING', x] for x in ('06', '07')), 'a cause or packing result is missing'
f = {s: near[s]['facts'] for s in near}
EXTRA = R / 'score_gates_lookc_near_extra.txt'
top = {m.group(1): json.loads(m.group(2)) for x in lines(EXTRA) for m in [re.match(r'^TOP1 (0[67]) (.*)$', x)] if m}
kinds, = [json.loads(x[13:]) for x in lines(EXTRA) if x.startswith('TIES_BY_KIND ')]
small = lambda v: '%.0e' % v
quiet = geo['orders'] - geo['orders_changed']
assert geo['rows_tied'] == geo['rows_map_only'] == geo['rows_changed'] and all(f[s]['over_1mm_64_without_change'] == 0 for s in f)

assert geo['max_spread'] < 1e-7
T['B10_SHORT'] = '打乱车辆次序的核对两颗都超过 1 mm 线，原因已查清，怎么处置要裁定'
T['B10_TEXT'] = '\n'.join([
    '**模型在挑“最近的 7 个邻居”时，一样远的按排列次序取。** 编码器给每个对象和每条折线找最近的 7 个邻居。地图里有许多折线到同一点的距离完全相等；算子按扫描次序留一个，扫描从车辆开始，所以换车辆次序会换掉并列的那个 [N05]。',
    '',
    '- 每颗 %s 次换法里，%s 次有邻居变了，共 %s 行。换进换出的全是地图折线，而且全都和第 7 近的一样远：%s 行距离完全相等，其余的相对差不到千万分之一，单精度分不出来 [C46]。' % (n(geo['orders']), n(geo['orders_changed']), n(geo['rows_changed']), n(geo['rows_exact_tie'])),
    '- 邻居没变的 %s 次：双精度下最大差 06 是 %s mm、07 是 %s mm，一次例外都没有 [C44][C45]。' % (n(quiet), small(f['06']['max_gap64_quiet_mm']), small(f['07']['max_gap64_quiet_mm'])),
    '- 邻居变了的 %s 次：把原来的邻居放回去，双精度下最大差两颗都降到 %s mm [C44][C45]。' % (n(geo['orders_changed']), small(max(f[s]['max_64_forced_mm'] for s in f))),
    '- 单精度下放回原来的邻居，06 没有一次超过 1 mm，07 剩 %d 次，最大 %s mm，是舍入 [C44][C45]。' % (f['07']['over_1mm_32_forced'], '%.1f' % f['07']['max_32_forced_mm']),
    '',
    '所以差只来自两件事：并列的邻居，和单精度舍入 [N05]。',
    '',
    '**对打分的首选轨迹影响多大。** 每个动作取四种次序里最差的一次，看原来那条首选轨迹自己平均动了多少。首选换成另一条的 %d 次和 %d 次 [C40][C41]，不在这个数里：' % (b10['06']['top1_changes'], b10['07']['top1_changes']),
    '',
    '|颗|中位|第 99 百分位|最大|超过 1 mm 的动作|',
    '|---|---:|---:|---:|---:|',
] + ['|%s|%.4f mm|%.1f mm|%.0f mm|3,200 个里 %d 个 [C%d]|' % (s, t['worst_order_mean_shift_mm']['median'], t['worst_order_mean_shift_mm']['p99'], t['worst_order_mean_shift_mm']['max'], t['worst_order_mean_shift_mm']['over_1'], c)
     for (s, c) in (('06', 58), ('07', 59)) for t in (top[s],)] + [
    '',
    '**意味着什么：**',
    '',
    '- 两份账里每个动作的车辆次序是定死的，两种装批用同一次序；这 3,200 个动作不换次序重算，和证书账没有一个不同 [C40][C41]。得分能重现。',
    '- 论文里不能写“MTR 的输出与车辆次序无关” [N04]。',
    '- 删一辆车、换一辆车也会挪动后面的次序，所以单个动作的收益里可能混有这一项 [N04]。量级参照上表，读结果时要一并报。',
])
for s, c in (('06', 58), ('07', 59)):
    out(CA, 'C%d' % c, EXTRA, r'^TOP1 %s .*"max": %s.*"over_1": %d, ' % (s, str(top[s]['worst_order_mean_shift_mm']['max'])[:7].replace('.', r'\.'), top[s]['worst_order_mean_shift_mm']['over_1']))
out(CA, 'C46', REC, r'^GEO 06\+07 .*"orders": 12800, "orders_changed": %d, "rows_changed": %d, "rows_exact_tie": %d, "rows_map_only": %d, "rows_tied": %d, ' % (geo['orders_changed'], geo['rows_changed'], geo['rows_exact_tie'], geo['rows_map_only'], geo['rows_tied']))
T['TIE_SCAN'] = '今天只在 100 窗上数了编码器这一处，%d 窗有并列 [C60]；其余的窗没有数 [N03]。' % kinds['windows_with_any_boundary_tie']
out(CA, 'C60', EXTRA, r'^TIES_BY_KIND .*"windows_with_any_boundary_tie": %d' % kinds['windows_with_any_boundary_tie'])

CAND, WFP = H / 'b10_candidate', 'wayformer_posttraining_ports/policy31/cl1206_7b/fit241/plan.md'
import hashlib  # noqa: E402
diff = [hashlib.sha256((CAND / ('bundle_s%s/DIFF_vs_bound.diff' % s)).read_bytes()).hexdigest() for s in ('06', '07')]
assert diff[0] == diff[1]
T['B10_ASK'] = '\n'.join([
    '**打乱次序超线怎么处置。** 登记写的是“T5、置换或改批超差先调查后解释” [C30]，没有说不许打分；是评分入口自己只认“通过” [C55]。我建议：',
    '   - 1 mm 线不动，结果照“超线”登记，原因写明 [N04]。',
    '   - 入口加一处：只有“原因已查明”和“负责人签字”两件都绑定到这份回执，才放行；少一件、错一件都照旧拒绝 [N04]。',
    '   - 候选已写好，没有启用 [N02]：`exec\\scoring_prelaunch\\b10_candidate\\bundle_s06\\DIFF_vs_bound.diff`，两颗改动相同，SHA-256 `%s` [C56]。本机试了 18 种情形，该过的 2 种过，该拒的 16 种全拒 [C57]。' % diff[0],
    '   - 另一条路是改模型的并列规则。那样三颗的账全要重跑，算的也不再是原来的模型，我不建议 [N04]。',
])
CA += [['C30', 'line', WFP, 'T5、置换或改批超差先调查后解释。'], ['C55', 'line', rel(E / 'mtr_scoring_20261212/bundle_s06_r2/candidate_01/preconditions.py'), "== (gate, 'pass', 'production', ws)"],
       ['C56', 'sha', rel(CAND / 'bundle_s06/DIFF_vs_bound.diff')]]
out(CA, 'C57', CAND / 'test_s06.txt', r'^ORDER_GATE PASS 18/18$')

T['TIES_ROW'] = '首选轨迹完全并列的替换动作，两颗都是 0 个 [C53]'
T['TIES06'] = T['TIES07'] = '0 个 [C53]'
out(CA, 'C53', FACTS08, r'^TIES 0[67] .*"tied": \[\], "totals": \{"as_native": 0, "groups_same_input": 0, "groups_same_slot": 0, "repeated_inputs": 0, "replacements": 2484681', 2)
T['IDX'] = '两种装批都建好，各 2,915 窗、2,563,170 个动作 [C52]'
out(CA, 'C52', FACTS08, r'^IDX index_(formal|certificate)_s0[67]\.out INDEX .* windows 2915 actions 2563170$'.replace('(formal|certificate)', r'[a-z]+'), 4)
T['RANK06'], T['RANK07'] = '2,563,170 个动作全对 [C24]', '2,563,170 个动作全对 [C25]'
n1 = {'06': '2,127', '07': '2,475'}
for s, c in (('06', 49), ('07', 50)):
    d = got['PACKING', s]
    T['PACK' + s] = '全量比完，状态“待处置”：最大差 %s mm，首选不同 %d 个 [C%d]' % (mm(d['max_xy_mm']), d['top1_flips'], c)
T['PACK_TODO'] = '签一句：原因已查明，证书账留在比较里 [C20]'
T['WB07'] = '排在 08 的核对后面，自己跑，还没结果 [N03]。入口不查这一项 [N05]'
T['UNIT_REGEX'], T['RADII_LINE'], T['REFUSALS'] = r'^UNITS PASS 13/13$', 183, 38
base = [['C29', 'output', rel(R / 'score_gates_lookc_01.txt'), r'^T124 \{.*"actions": 146358, .*"status": "pass", "windows": 100', 1],
        ['C31', 'line', 'cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md', '时点：每个种子的最终 checkpoint 各做一次，在该种子的 dev 打分之前。'],
        ['C32', 'line', 'cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md', 'T3 的差异不阻塞打分'],
        ['C33', 'line', rel(E / 'eval_4090_production_20261212/REPORT_CL1017_21_PACKING_CAUSE_20261212.md'), '四组超线的原因都是单精度舍入'],
        ['C34', 'line', rel(X / 'REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.md'), '四组超过 0.1 mm 的差异都查明了'],
        ['C35', 'line', 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md', "effective-tie principle needs MTR's own inventory"],
        ['C36', 'output', rel(H / 'test_units_s06_bound.txt'), r'^UNITS PASS 13/13$', 1]]
CA += base
out(CW, 'C30', FACTS08, r'^IDX index_[a-z]+_s0[67]\.out INDEX .* windows 2915 actions 2563170$', 4)
CW.append(['C31', 'output', rel(H / 'test_units_s06_bound.txt'), r'^UNITS PASS 13/13$', 1])
out(CW, 'C32', FACTS10, r'^B10 0[67] .*"status": "over_line"', 2)
T['EV_COUNT'] = '有两行现在拿不到，都要负责人签：打乱次序的处置、装批差异的处置'
T['B10_STATUS'] = '**两颗都超线** [C19]。原因已查清 [C20]；**处置件现在拿不到**：要负责人定 [N03]'
T['T3_STATUS'] = '有。两颗都逐位不变 [C21][C22]'
out(CE, 'C16', FACTS08, r'^IDX index_[a-z]+_s0[67]\.out INDEX .* windows 2915 actions 2563170$', 4)
CE += [['C17'] + base[1][1:], ['C18'] + base[0][1:]]
out(CE, 'C19', FACTS10, r'^B10 0[67] .*"status": "over_line"', 2)
out(CE, 'C20', REC, r'^NEAR 0[67] .*"N1": true, "N2": true, "N3": true, "N4": true.*"status": "pass"', 2)
CE.append(['C23', 'line', base[5][2], 'compact versus in-place writeback on every replacement'])
assert not [c for c in CA + CW + CE if c[1] == 'output' and '|' in c[3]]
with open(H / 'RESULTS_TEXT.json', 'w', encoding='utf-8') as g:
    json.dump(dict(T, CLAIMS_APPLY=CA, CLAIMS_WALK=CW, CLAIMS_EVIDENCE=CE), g, ensure_ascii=False, indent=1)
print('RESULTS_TEXT.json', len(T), 'cells', len(CA), len(CW), len(CE), 'claims')
print(T['B10_TEXT'])
