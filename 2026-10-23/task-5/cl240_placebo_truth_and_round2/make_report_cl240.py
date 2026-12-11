"""Render REPORT_CL240 tables from results/real/out/{SUMMARY,RUN_CHECKS}.json and results/stage1/ac_out/AC.json.
Writes results/TABLES_CL240.md (mechanical; the report text around it is written by hand)."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REAL = os.path.join(HERE, 'results', 'real', 'out')
AC = os.path.join(HERE, 'results', 'stage1', 'ac_out', 'AC.json')
SYS = ('20261006', '20261007', '20261008')
PL = (('donor', '供体'), ('sign', '符号翻转'), ('rot', '旋转'))


def f(x, d=6):
    if x is None:
        return 'NA'
    if isinstance(x, (int,)) and not isinstance(x, bool):
        return '{:,}'.format(x)
    if isinstance(x, float):
        return ('%.' + str(d) + 'f') % x
    return str(x)


def band(q, d=3):
    b = (q or {}).get('band')
    if not b:
        return '—'
    if not b.get('usable'):
        return '不可用（%s）' % '; '.join(b.get('reasons', []))
    return '[%s, %s]' % (f(b['low'], d), f(b['high'], d))


def main():
    S = json.load(open(os.path.join(REAL, 'SUMMARY.json'), encoding='utf-8'))['summary']
    RC = json.load(open(os.path.join(REAL, 'RUN_CHECKS.json'), encoding='utf-8'))
    A = json.load(open(AC, encoding='utf-8'))
    P, T = S['per_seed'], S['three_seed']
    o = []
    w = o.append
    # ---------------- summary table
    w('## 1. 摘要表\n')
    w('单位 mm（比值、R²、余弦无单位）。三颗平均：均值量取三颗种子的算术平均；比值的主列取"平均量之比"，括号内为"比值的平均"。带：名义 98.75%，日级学生化重抽，按日配对（三颗平均的带用逐日三颗平均序列）。\n')
    w('| 量 | 20261006 | 20261007 | 20261008 | 三颗平均 |')
    w('|---|---|---|---|---|')

    def row(label, per, three):
        w('| %s | %s | %s | %s | %s |' % (label, per(P['20261006']), per(P['20261007']), per(P['20261008']), three))
    row('H̄', lambda p: f(p['H']['value'], 3), f(T['H']['value'], 3))
    for k, lab in PL:
        row("H̄′（%s）" % lab, lambda p, k=k: f(p['Hp_' + k]['value'], 3), f(T['Hp_' + k]['value'], 3))
    row('ρ_pl = H̄′(供体) ÷ H̄', lambda p: f(p['rho_H_donor'], 4),
        '%s（%s）' % (f(T['rho_H_donor_ratio_of_means'], 4), f(T['rho_H_donor_mean_of_ratios'], 4)))
    row('H̄ − H̄′(供体)', lambda p: f(p['diff_H_donor']['value'], 3), f(T['diff_H_donor']['value'], 3))
    row('　带', lambda p: band(p['diff_H_donor']), band(T['diff_H_donor']))
    row('W̄′(供体) ÷ W̄', lambda p: f(p['Wratio_donor'], 4),
        '%s（%s）' % (f(T['Wratio_donor_ratio_of_means'], 4), f(T['Wratio_donor_mean_of_ratios'], 4)))
    row('PT-1 合并 R²（Pearson²）', lambda p: f(p['pt1_pooled']['R2_squared_pearson'], 4), f(T['pt1_pooled_R2_mean'], 4) + '（三颗 R² 的平均）')
    row('PT-1 余弦 cos(δ, −e) 均值', lambda p: f(p['pt1_cos_delta_minus_e']['action_distribution']['mean'], 4), f(T['pt1_cos_mean_mean'], 4))
    for pair, rec in S['pt4']['pairs'].items():
        for j, t in enumerate(rec['tertiles']):
            ds = list(t['directions'].items())
            w('| PT-4 %s 第 %d 层（cos %s–%s） | %s | | | |' % (pair.replace('_', '/'), j + 1, f(t['cos_min'], 3), f(t['cos_max'], 3),
                                                       '；'.join('%s %s' % (d, f(v['ratio'], 4)) for d, v in ds)))
    w('')
    # ---------------- PT-2 full
    w('## 2. PT-2 安慰剂真值（完整表）\n')
    for tag, name in (('H', '替换（主）'), ('Hdel', '删除（重复第 3 节主量）')):
        W_ = 'W' if tag == 'H' else 'Wdel'
        w('### %s\n' % name)
        w('| 量 | 20261006 | 20261007 | 20261008 | 三颗平均 |')
        w('|---|---|---|---|---|')
        row('%s̄' % tag.replace('H', 'H'), lambda p: '%s %s' % (f(p[tag]['value'], 3), band(p[tag])), '%s %s' % (f(T[tag]['value'], 3), band(T[tag])))
        row('%s̄' % W_, lambda p: f(p[W_]['value'], 3), f(T[W_]['value'], 3))
        for k, lab in PL:
            row('%s′（%s）' % (tag, lab), lambda p, k=k: f(p['%sp_%s' % (tag, k)]['value'], 3), f(T['%sp_%s' % (tag, k)]['value'], 3))
            row('ρ（%s）' % lab, lambda p, k=k: f(p['rho_%s_%s' % (tag, k)], 4),
                '%s（%s）' % (f(T['rho_%s_%s_ratio_of_means' % (tag, k)], 4), f(T['rho_%s_%s_mean_of_ratios' % (tag, k)], 4)))
            row('差 − %s′（%s） 与带' % (tag, lab), lambda p, k=k: '%s %s' % (f(p['diff_%s_%s' % (tag, k)]['value'], 3), band(p['diff_%s_%s' % (tag, k)])),
                '%s %s' % (f(T['diff_%s_%s' % (tag, k)]['value'], 3), band(T['diff_%s_%s' % (tag, k)])))
            row('%s′（%s）' % (W_, lab), lambda p, k=k: f(p['%sp_%s' % (W_, k)]['value'], 3), f(T['%sp_%s' % (W_, k)]['value'], 3))
            rk = 'Wratio_%s' % k if tag == 'H' else 'Wdelratio_%s' % k
            row('%s′ ÷ %s（%s）' % (W_, W_, lab), lambda p, rk=rk: f(p[rk], 4),
                ('%s（%s）' % (f(T[rk + '_ratio_of_means'], 4), f(T[rk + '_mean_of_ratios'], 4))) if tag == 'H' else
                f(T['%sp_%s' % (W_, k)]['value'] / T[W_]['value'], 4))
        w('')
    # ---------------- PT-1
    w('## 3. PT-1 线性投影\n')
    w('| 量 | 20261006 | 20261007 | 20261008 |')
    w('|---|---|---|---|')
    for key, lab in (('pt1_pearson', '窗内 Pearson(D, g_lin)'), ('pt1_spearman', '窗内 Spearman(D, g_lin)')):
        for q in ('mean', 'min', 'q25', 'median', 'q75', 'max', 'n'):
            w('| %s：窗口分布 %s | %s |' % (lab, q, ' | '.join(f(P[s][key]['window_distribution'][q], 4) for s in SYS)))
        w('| %s：NA 窗 | %s |' % (lab, ' | '.join(f(P[s][key]['n_na_windows']) for s in SYS)))
        w('| %s：日等权均值（有效窗） | %s |' % (lab, ' | '.join(f(P[s][key]['day_equal_mean']['value'], 4) for s in SYS)))
    for q in ('n_actions', 'pearson', 'R2_squared_pearson', 'R2_identity_D_eq_glin', 'spearman'):
        w('| 全部替换合并：%s | %s |' % (q, ' | '.join(f(P[s]['pt1_pooled'][q], 4) for s in SYS)))
    for q in ('mean', 'min', 'q25', 'median', 'q75', 'max', 'n'):
        w('| cos(δ_a, −e)（60 维）：%s | %s |' % (q, ' | '.join(f(P[s]['pt1_cos_delta_minus_e']['action_distribution'][q], 4) for s in SYS)))
    w('| cos 无定义（δ = 0）的动作数 | %s |' % ' | '.join(f(P[s]['pt1_cos_delta_minus_e']['n_undefined']) for s in SYS))
    for q in ('mean', 'min', 'q25', 'median', 'q75', 'max'):
        w('| mean_t \\|δ_a,t\\|（mm）：%s | %s |' % (q, ' | '.join(f(P[s]['pt1_mean_abs_delta_mm']['action_distribution'][q], 3) for s in SYS)))
    w('')
    # ---------------- PT-3
    w('## 4. PT-3 候选数曲线（日等权均值，零扩展，mm）\n')
    w('| m | 真值 20261006 | 供体 20261006 | 真值 20261007 | 供体 20261007 | 真值 20261008 | 供体 20261008 | 真值 三颗 | 供体 三颗 | 供体 ÷ 真值（三颗） |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for m in ('1', '2', '4', '8', '16', '32', 'all'):
        k = 'm=%s' % m
        cells = []
        for s in SYS:
            cells += [f(P[s]['pt3'][k]['true']['value'], 3), f(P[s]['pt3'][k]['donor']['value'], 3)]
        t = T['pt3'][k]
        w('| %s | %s | %s | %s | %s |' % ('全部' if m == 'all' else m, ' | '.join(cells), f(t['true'], 3), f(t['donor'], 3), f(t['donor'] / t['true'], 4)))
    w('')
    # ---------------- PT-4
    w('## 5. PT-4 跨种子迁移按误差方向分层\n')
    w('迁移比 = 迁移均值 ÷ 目标种子 H̄（同一组窗口，日等权，点值）。分层按两颗种子 e 的余弦（60 维）把可替换窗口（L_w ≥ 1）分三等份，第 1 层余弦最低。\n')
    w('| 种子对 | 窗口组 | 窗口 / 日 | cos 范围（中位数） | 方向 | 迁移均值 | 目标 H̄ | 迁移比 |')
    w('|---|---|---|---|---|---|---|---|')
    for pair, rec in S['pt4']['pairs'].items():
        for grp, lab in (('all_windows', '全部 2,915'), ('replaceable', '可替换')):
            for d, v in rec[grp].items():
                w('| %s | %s | | | %s | %s | %s | %s |' % (pair.replace('_', '/'), lab, d, f(v['transfer_mean'], 3), f(v['H_dst'], 3), f(v['ratio'], 4)))
        for t in rec['tertiles']:
            for d, v in t['directions'].items():
                w('| %s | 第 %d 层 | %s / %s | %s – %s（%s） | %s | %s | %s | %s |' % (
                    pair.replace('_', '/'), t['tertile'], f(t['n_windows']), f(t['n_days']), f(t['cos_min'], 4), f(t['cos_max'], 4),
                    f(t['cos_median'], 4), d, f(v['transfer_mean'], 3), f(v['H_dst'], 3), f(v['ratio'], 4)))
    w('')
    # ---------------- PT-5
    w('## 6. PT-5 种子间敏感度\n')
    w('| 量 | 20261006 | 20261007 | 20261008 | 三颗平均 |')
    w('|---|---|---|---|---|')
    row('mean \\|δ\\| 的日等权均值（可替换窗口，窗内对全部替换取均值）', lambda p: f(p['pt5_mean_abs_delta_day_mean']['value'], 3), f(T['pt5_mean_abs_delta_day_mean']['value'], 3))
    row('H̄', lambda p: f(p['H']['value'], 3), f(T['H']['value'], 3))
    row('W̄', lambda p: f(p['W']['value'], 3), f(T['W']['value'], 3))
    w('')
    # ---------------- AC
    w('## 7. AC 账面核对\n')
    w('### 第 1 项：U 的重算\n')
    w('| 策略 \\| 系统 | Σ ω_w g_w D_w | agg3 重算 | report_P7 U | 相对差（求和式） | 相对差（agg3） |')
    w('|---|---|---|---|---|---|')
    for k, v in A['item1'].items():
        if k.endswith('|mean'):
            w('| %s | %s | | %s | %s | |' % (k, repr(v['U_sum_alpha_g_D']), repr(v['U_P7']), '%.3g' % v['rel_diff']))
        else:
            w('| %s | %s | %s | %s | %.3g | %.3g |' % (k, repr(v['U_sum_alpha_g_D']), repr(v['U_agg3']), repr(v['U_P7']), v['rel_diff_sum_form'], v['rel_diff_agg3']))
    w('\n### 第 2 项：出手概率 × 条件收益\n')
    w('| 策略 \\| 系统 | Σω g（加权出手概率） | 加权条件收益 | 积 − U | P7 出手率（窗口数比） | P7 出手率（日等权） | P7 出手窗口实现均值（item 9） | agg3 条件均值重算（keep = 出手） | 出手窗 / recording / 日 |')
    w('|---|---|---|---|---|---|---|---|---|')
    for k, v in A['item2'].items():
        w('| %s | %s | %s | %s | %s | %s | %s | %s | %s / %s / %s |' % (
            k, f(v['weighted_action_probability_sum_alpha_g'], 6), f(v['weighted_conditional_gain'], 4), '%.3g' % v['product_minus_U'] if v['product_minus_U'] is not None else 'NA',
            f(v['P7_2_action_rate_count']['value'], 6), f(v['P7_2_action_rate_day_mean'], 6), f(v['P7_9_real_mean_acted'], 4),
            f(v['agg3_conditional_mean_acted (recomputed, keep = acted)'], 4), v['acted_windows'], v['acted_recordings'], v['acted_days']))
    w('\n### 第 3 项：按外层折与按 vehicle-day\n')
    for k, v in A['item3'].items():
        w('**%s**（有出手的天数 %d）\n' % (k, v['days_with_action']))
        w('| 折 | 窗口 / 可替换 / 日 | τ*（动作文件） | T* | 选择记录 τ / T / 网格点 / 内层 U | 出手数 | 对 U 的贡献 |')
        w('|---|---|---|---|---|---|---|')
        for fo in v['folds']:
            w('| %d | %d / %d / %d | %s | %s | %s / %s / %s / %s | %d | %s |' % (
                fo['fold'], fo['windows'], fo['replaceable'], fo['days'], ', '.join(fo['tau_in_actions_csv']), ', '.join(fo['T_in_actions_csv']),
                fo['selection_tau'], fo['selection_T'], fo['selection_grid'], f(fo['selection_inner_U'], 4), fo['acted'], f(fo['contribution_to_U'], 4)))
        w('\n| 出手最多的天 | 折 | 当天窗口 | 出手数 | 对 U 的贡献 | 占 U 的份额 |')
        w('|---|---|---|---|---|---|')
        for d in v['top5_days_by_acted']:
            w('| %s | %d | %d | %d | %s | %s |' % (d['vehicle_day'], d['fold'], d['day_windows'], d['acted'], f(d['contribution_to_U'], 4), f(d['share_of_U'], 4)))
        w('')
    w('### 第 4 项：G_direct 的 E-sel 原始分与 D 的窗内 Spearman\n')
    w('| 系统 | 对带符号 D：日等权均值（窗 / 日） | 对 \\|D\\|：日等权均值（窗 / 日） | 带符号：窗口等权均值 | \\|D\\|：窗口等权均值 | 带符号：分位数 min/q25/中位/q75/max | \\|D\\|：分位数 | 带符号 − P8 E-sel top1 spearman |')
    w('|---|---|---|---|---|---|---|---|')
    for s, v in A['item4'].items():
        sg, ab = v['signed_D'], v['abs_D']
        w('| %s | %s（%d / %d） | %s（%d / %d） | %s | %s | %s | %s | %s |' % (
            s, f(sg['day_equal_mean']['value'], 6), sg['day_equal_mean']['n_windows'], sg['day_equal_mean']['n_days'],
            f(ab['day_equal_mean']['value'], 6), ab['day_equal_mean']['n_windows'], ab['day_equal_mean']['n_days'],
            f(sg['window_equal_mean'], 6), f(ab['window_equal_mean'], 6),
            ' / '.join(f(x, 3) for x in sg['quantiles_min_q25_med_q75_max']), ' / '.join(f(x, 3) for x in ab['quantiles_min_q25_med_q75_max']),
            repr(v['signed_minus_P8'])))
    w('\n### 第 5 项：动作总数恒等式\n')
    w('| 来源 | 账本索引 Σ n_actions | Σ_w (1 + n_occ + n_occ × L_w) | 窗口数 | 逐窗不一致 | = 1,688,922 |')
    w('|---|---|---|---|---|---|')
    for s in SYS:
        v = A['item5'][s]
        w('| %s | %s | %s | %s | %d | %s |' % (s, f(v['ledger_index_sum_n_actions']), f(v['sum_1_plus_nocc_plus_nocc_Lw']), f(v['windows']), v['windows_where_n_actions_differs'], '是' if v['equals_1688922'] else '否'))
    lt = A['item5']['label_table']
    w('\n标签表：D 的行数 %s = Σ_{可替换} 14 L_w %s；Gdel 行数 %s = 14 × 可替换窗口 %s（%s）；评估窗口 %s。\n' % (
        f(lt['D_rows_n_oi']), f(lt['sum_14_Lw_replaceable']), f(lt['Gdel_rows']), f(lt['14_x_replaceable']), f(lt['replaceable']), f(lt['eval_windows'])))
    # ---------------- checks
    w('## 8. 运行核对（RUN_CHECKS.json）\n')
    w('```json\n' + json.dumps(RC, indent=1, ensure_ascii=False, sort_keys=True) + '\n```\n')
    open(os.path.join(HERE, 'results', 'TABLES_CL240.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(o))


if __name__ == '__main__':
    sys.exit(main())
