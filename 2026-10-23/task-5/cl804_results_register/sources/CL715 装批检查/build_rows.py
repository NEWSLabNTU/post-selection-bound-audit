"""Build RESULT_SOURCES.csv for session 'CL715 装批检查' (CL804 step 1). No values written; locators only.
usage: python3 build_rows.py T5_ROOT OUT.csv"""
import csv, hashlib, json, os, re, sys
T5, OUT = sys.argv[1], sys.argv[2]
if os.path.exists(OUT): raise SystemExit('STOP: output exists')
R = 'cl715_autobot_single_sample_ledger\\records\\'
F = {'s23': R+'s23_x_run_out.txt', 's19': R+'s19_top1diff_out.txt', 's22b': R+'s22b_k_locate_top1diff_s20261008_out.txt',
     'xt': R+'X_TABLE_run1.json', 'm': R+'M_BANDS_run1.json', 's37': R+'s37_rebuild_a1_out.txt'}
def p(k): return os.path.join(T5, *F[k].split('\\'))
sha = {k: hashlib.sha256(open(p(k), 'rb').read()).hexdigest() for k in F}
REG_A4 = 'T5\\cl134_registration_amendment\\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:141'
RR = 'T5\\cl716_batch_position_answers_gate\\READING_RULE_CL716_PACKING_CERTIFICATE.md:'
G771 = 'T5\\cl771_gate_cl715_final\\GATE_CL771_CL715_FINAL.md'
G773 = 'T5\\cl773_gate_cl772\\GATE_CL773_CL772_DELIVERY.md'
SEEDS = ['20261006', '20261007', '20261008']
READ = ['H', 'U_R_swap', 'U_H_cv', 'U_G_direct', 'U_P_del', 'theta1', 'theta2', 'theta3', 'theta4']
DIRS = ['20261006 -> 20261007', '20261006 -> 20261008', '20261007 -> 20261006', '20261007 -> 20261008', '20261008 -> 20261006', '20261008 -> 20261007']
NUM = r'([-0-9.eE+]+)'
PZ = {'H': '收益上限（每窗最佳替换的收益）', 'U_R_swap': '随机替换的期望收益', 'U_H_cv': '登记替换策略 H_cv 实际执行的收益',
      'U_G_direct': '登记替换策略 G_direct 实际执行的收益', 'U_P_del': '登记删除策略 P_del 实际执行的收益', 'theta1': '删除策略的收益（θ1，与 P_del 相同）',
      'theta2': '删除策略所选对象相对随机删一个对象的超额收益', 'theta3': 'G_direct 所选替换相对同一对象各种替换平均的超额收益',
      'theta4': 'G_direct 所选替换相对删除同一对象的超额收益'}
PE = {'H': 'oracle headroom (best-swap gain per window)', 'U_R_swap': 'expected gain of a random swap', 'U_H_cv': 'realised gain of registered swap policy H_cv',
      'U_G_direct': 'realised gain of registered swap policy G_direct', 'U_P_del': 'realised gain of registered deletion policy P_del',
      'theta1': 'deletion-policy gain (theta1, equal to P_del)', 'theta2': 'excess gain of the deleted object chosen over deleting a random object',
      'theta3': 'excess gain of the G_direct swap over the mean swap of the same object', 'theta4': 'excess gain of the G_direct swap over deleting the same object'}
for _d in DIRS:
    PZ[_d] = '最佳动作迁移（%s）的收益' % _d; PE[_d] = 'gain of transferring the oracle action (%s)' % _d
rows = []
def add(**kw):
    kw.setdefault('status', 'current'); kw.setdefault('superseded_by', '-'); kw.setdefault('reason', '-'); kw.setdefault('nature', 'check')
    kw['row_id'] = 'CL715ZP-%03d' % (len(rows) + 1)
    kw['source_path'] = 'T5\\' + F[kw.pop('src')]; kw['source_sha256'] = sha[[k for k in F if 'T5\\' + F[k] == kw['source_path']][0]]
    kw.update(model='AutoBot', dataset='nuPlan', split='dev'); rows.append(kw); return kw['row_id']
# 1 two-level line, per seed (s23 line 38 = X_SUMMARY printed by cl715_x_run.py; totals from cl715_lib.compare_window_b)
TL = [('max_abs_xy30_all_modes_mm', '两种装批之间六个模态前30帧坐标的最大绝对差', 'max abs difference of six modes, first 30 frames, x/y, formal batch-128 vs batch-1', 'm_xy30', 'mm', NUM),
      ('top1_different', '得分最高的预测模态在两种装批下不同的动作数', 'number of actions whose highest-scoring mode differs between the two packings', 'n_top1diff', 'count', r'(\d+)'),
      ('max_top1_mean_dist_mm', '得分最高模态相同的动作里，该模态轨迹30帧平均距离的最大值', 'max 30-frame mean distance of the highest-scoring trajectory among actions whose highest-scoring mode is the same', 'd_top1_max', 'mm', NUM)]
for s in SEEDS:
    for key, zh, en, sym, unit, g in TL:
        rx = r'"two_level_line":\{.*?"%s":\{[^{}]*?"%s":%s' % (s, key, g)
        add(line='CL715', quantity_plain_zh=zh, quantity_plain_en=en, quantity_symbol=sym, unit=unit, seed=s, registration_ref=REG_A4,
            src='s23', locator_kind='text_line_regex', locator='line=38; regex=' + rx, gate_ref=G771)
# 2 K0b: the Top-1 flips (cl715_b_top1diff.py)
for s, k, ln, a in [('20261006', 's19', 18, 215), ('20261008', 's22b', 40, 495)]:
    for key, zh, en, sym in [('margin_formal', '得分最高模态翻转的那个动作，正式装批下两个模态的分数差', 'formal-ledger probability margin between the two flipped modes', 'margin_formal'),
                             ('max_abs_dp', '该动作六个模态分数在两种装批间的最大绝对差', 'max abs probability difference over six modes for that action', 'max_abs_dp')]:
        rx = r'"action_index":%d,.*?"%s":%s' % (a, key, NUM)
        add(line='CL715', quantity_plain_zh=zh + '（动作 %d）' % a, quantity_plain_en=en + ' (action %d)' % a, quantity_symbol=sym, unit='probability',
            seed=s, registration_ref=RR + '24', src=k, locator_kind='text_line_regex', locator='line=%d; regex=%s' % (ln, rx), gate_ref=G771)
# 3 K2 best-action certificate per seed (cl715_cert.py via K_SUMMARY, copied by cl715_x_run.py)
for s in SEEDS:
    for key, zh, en, sym, unit, g in [('certified_replaceable', '最佳替换在两种装批下必然相同的窗口数', 'windows whose best swap is certified identical under both packings', 'n_cert', 'count', r'(\d+)'),
                                      ('replaceable', '有可替换动作的窗口数', 'windows with at least one replacement action', 'n_repl', 'count', r'(\d+)'),
                                      ('day_equal_share_certified_replaceable', '最佳替换必然相同的窗口按车日等权的占比（有可替换动作的窗口内）', 'day-equal share of certified windows among replaceable windows', 'share_cert', 'share', NUM)]:
        rx = r'"K2_per_seed":\{.*?"%s":\{.*?"%s":%s' % (s, key, g)
        add(line='CL715', quantity_plain_zh=zh, quantity_plain_en=en, quantity_symbol=sym, unit=unit, seed=s, registration_ref=RR + '25',
            src='s23', locator_kind='text_line_regex', locator='line=38; regex=' + rx, gate_ref=G771)
# 4 K3 per-seed b
for s in SEEDS:
    for r in READ:
        rx = r'"K3_per_system":\{.*?"%s":\{.*?"%s":\{"b":%s' % (s, r, NUM)
        add(line='CL715', quantity_plain_zh='“%s”在两种装批之间可能相差的上限' % PZ[r], quantity_plain_en='upper bound on the change of "%s" between the two packings' % PE[r],
            quantity_symbol='b[%s]' % r, unit='mm', seed=s, registration_ref=RR + '26', src='s23', locator_kind='text_line_regex', locator='line=38; regex=' + rx, gate_ref=G771)
for r in READ:
    rx = r'"K3_three_system":\{.*?"%s":\{"b3":%s' % (r, NUM)
    add(line='CL715', quantity_plain_zh='“%s”三个种子平均值在两种装批之间可能相差的上限' % PZ[r], quantity_plain_en='upper bound on the change of the three-seed mean of "%s" between the two packings' % PE[r],
        quantity_symbol='b3[%s]' % r, unit='mm', seed='3seed_mean', registration_ref=RR + '26', src='s23', locator_kind='text_line_regex', locator='line=38; regex=' + rx, gate_ref=G771)
# 5 K4 migration bound and pairs share
for d in DIRS:
    rx = r'"K4_migration":\{.*?"%s":\{"b_full":%s' % (d, NUM)
    add(line='CL715', quantity_plain_zh='“%s”在两种装批之间可能相差的上限' % PZ[d], quantity_plain_en='upper bound on the change of "%s" between the two packings' % PE[d],
        quantity_symbol='b_full', unit='mm', seed=d, registration_ref=RR + '27', src='s23', locator_kind='text_line_regex', locator='line=38; regex=' + rx, gate_ref=G771)
for s in SEEDS:
    rx = r'"K4_pairs_per_seed":\{.*?"%s":\{[^{}]*?"pooled_share":%s' % (s, NUM)
    add(line='CL715', quantity_plain_zh='窗内成对动作里收益之差落在界内的对数占比（合并）', quantity_plain_en='pooled share of within-window action pairs whose gain difference is within the bound',
        quantity_symbol='share_pairs', unit='share', seed=s, registration_ref=RR + '27', src='s23', locator_kind='text_line_regex', locator='line=38; regex=' + rx, gate_ref=G771)
# 6 band readings: CL715 one-directional check (superseded) and CL772 strict range (current)
M = json.load(open(p('m'), encoding='utf-8'))['rows']
def mrow(kind, seed, reading):
    for i, x in enumerate(M):
        if x['kind'] == kind and (seed is None or x.get('seed') == seed) and (reading is None or x.get('reading') == reading or x.get('band', '').endswith(reading)):
            return i
    raise SystemExit('no M row %s %s %s' % (kind, seed, reading))
ZH = '“%s”的已存统计区间相对 0 与登记实用阈值的判读在两种装批之间不变（是/否）'
EN = 'reading of the stored interval of "%s" relative to 0 and the registered practical threshold unchanged between the two packings (yes/no)'
SUP = 'CL715 只把带两端各向外放宽 b（cl715_cert.py reading_check），未查向内一侧，也未计 q 与 ŝe 随装批的变动；由 CL772 M 项严格范围的两向检查取代，读法未变'
plan = [('per_system', s, r, s) for s in SEEDS for r in READ] + [('three_system', None, r, '3seed_mean') for r in READ] + [('migration', None, d, d) for d in DIRS]
for kind, s, r, seedcol in plan:
    i = mrow(kind, s, r)
    lab = r
    pt = (kind == 'three_system' and r == 'H')
    new = add(line='CL772', quantity_plain_zh=('“%s”三个种子平均的点值（没有已存区间）相对 0 与登记实用阈值的判读在两种装批之间不变（是/否）' % PZ[lab]) if pt else ZH % PZ[lab],
              quantity_plain_en=('reading of the point value (no stored interval) of the three-seed mean of "%s" relative to 0 and the registered practical threshold unchanged between the two packings (yes/no)' % PE[lab]) if pt else EN % PE[lab], quantity_symbol='reading_unchanged', unit='boolean', seed=seedcol,
              registration_ref=RR + '26', src='m', locator_kind='json_key', locator='rows.%d.reading_unchanged' % i, gate_ref=G773)
    if not (kind == 'three_system' and r == 'H'):
        add(line='CL772', quantity_plain_zh='“%s”统计区间两端在两种装批之间可能移动的范围离 0 或登记实用阈值的最小距离' % PZ[lab], quantity_plain_en='smallest distance from the possible-movement ranges of the interval ends of "%s" to 0 or the registered practical threshold' % PE[lab],
            quantity_symbol='min_dist_0_delta', unit='mm', seed=seedcol, registration_ref=RR + '26', src='m', locator_kind='json_key',
            locator='rows.%d.min_distance_of_ranges_to_0_or_delta' % i, gate_ref=G773)
    if kind == 'per_system':
        rx = r'"K3_per_system":\{.*?"%s":\{.*?"%s":\{[^{}]*?"band_reading_unchanged":(true|false|null)' % (s, r)
        old = dict(src='s23', locator_kind='text_line_regex', locator='line=38; regex=' + rx)
    elif kind == 'three_system':
        if r == 'H':
            continue
        rx = r'"K3_three_system":\{.*?"%s":\{.*?"check":\{[^{}]*?"band_reading_unchanged":(true|false|null)' % r
        old = dict(src='s23', locator_kind='text_line_regex', locator='line=38; regex=' + rx)
    else:
        old = dict(src='xt', locator_kind='json_key', locator='directions.%s.check_b_full.band_reading_unchanged' % r)
    add(line='CL715', quantity_plain_zh=ZH % PZ[lab], quantity_plain_en=EN % PE[lab], quantity_symbol='reading_unchanged', unit='boolean', seed=seedcol,
        registration_ref=RR + '26', status='superseded', superseded_by=new, reason=SUP, gate_ref=G771, **old)
# 7 R rebuild on an exclusive card, seed 20261008 (cl715_s02_compare.py; COMPARE line printed in s37)
for key, zh, en, g, unit in [('windows_listed', '重建名单的窗口数', 'windows listed for the exclusive-card rebuild', r'(\d+)', 'count'),
                             ('same', '重建后与已存账本逐位相同的窗口数', 'windows bitwise identical to the stored ledger after rebuild', r'(\d+)', 'count'),
                             ('different', '重建后与已存账本不同的窗口数', 'windows differing from the stored ledger after rebuild', r'(\d+)', 'count'),
                             ('outcome', '重建结果类别（a 全同 / b 共卡窗不同 / c 对照窗不同）', 'rebuild outcome class (a all same / b co-tenancy window differs / c control differs)', r'"([abc])"', 'category')]:
    rx = r'"%s":%s' % (key, g)
    add(line='CL772', quantity_plain_zh=zh, quantity_plain_en=en, quantity_symbol='R_' + key, unit=unit, seed='20261008', registration_ref='none',
        src='s37', locator_kind='text_line_regex', locator='line=66; regex=' + rx, gate_ref=G773)
COLS = 'row_id,line,quantity_plain_zh,quantity_plain_en,quantity_symbol,unit,model,dataset,split,seed,nature,registration_ref,source_path,source_sha256,locator_kind,locator,status,superseded_by,reason,gate_ref'.split(',')
with open(OUT, 'x', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=COLS); w.writeheader()
    for r in rows: w.writerow({c: r[c] for c in COLS})
print('rows', len(rows))
