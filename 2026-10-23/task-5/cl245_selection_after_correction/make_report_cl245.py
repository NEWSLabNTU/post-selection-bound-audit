"""Render CL245 tables from a SUMMARY.json / RUN_CHECKS.json directory (argv[1]) into argv[2] (Markdown)."""
import json
import math
import os
import sys

SYS = ('20261006', '20261007', '20261008')
PRI = (('Rmean', 'R-mean'), ('Rrep', 'R-learn-rep'), ('Rall', 'R-learn-all'))
PL = (('donor', '供体'), ('sign', '符号翻转'), ('rot', '旋转（90° 与 270° 平均）'))


def f(x, d=3):
    if x is None:
        return 'NA'
    if isinstance(x, str):
        return {'nan': 'NA', 'inf': '+inf', '-inf': '−inf'}.get(x, x)
    if isinstance(x, bool):
        return str(x)
    if isinstance(x, int):
        return '{:,}'.format(x)
    if not math.isfinite(x):
        return 'NA'
    return ('%.' + str(d) + 'f') % x


def band(q, d=3):
    b = (q or {}).get('band')
    if not b:
        return ''
    if not b.get('usable'):
        return '不可用'
    return '[%s, %s]' % (f(b['low'], d), f(b['high'], d))


def v(q):
    return q.get('value') if isinstance(q, dict) else q


def main(src, dst):
    S = json.load(open(os.path.join(src, 'SUMMARY.json'), encoding='utf-8'))
    RC = json.load(open(os.path.join(src, 'RUN_CHECKS.json'), encoding='utf-8'))
    Rr = S['results']
    R, A, PRS, PF = Rr['systems'], Rr['average'], Rr['pairs'], Rr['per_fold']
    AP, AT = Rr['A']['per_seed'], Rr['A']['three_seed']
    OP, OT = Rr['A_etilde0']['per_seed'], Rr['A_etilde0']['three_seed']
    o = []
    w = o.append
    hdr = '| 量 | 三系统平均 | ' + ' | '.join(SYS) + ' |'
    sep = '|---|---|' + '---|' * len(SYS)

    def qc(q, d=3, bd=True):
        return ('%s %s' % (f(v(q), d), band(q, d) if bd else '')).strip()

    def arow(label, key, d=3, bd=True, src_p=AP, src_t=AT):
        w('| %s | %s | %s |' % (label, qc(src_t[key], d, bd) if isinstance(src_t.get(key), dict) else f(src_t.get(key), d),
                               ' | '.join(qc(src_p[s][key], d, bd) if isinstance(src_p[s][key], dict) else f(src_p[s][key], d) for s in SYS)))

    def brow(label, name, key, d=3, bd=True):
        w('| %s | %s | %s |' % (label, qc(A[name].get(key, {}), d, bd), ' | '.join(qc(R[s][name].get(key, {}), d, bd) for s in SYS)))
    # ---------------- summary
    w('## 摘要表\n')
    w('A 节：修正基线 ŷ_c = ŷ_0 − ẽ（C-med P10）上的事后空间，与原始量（ẽ = 0，即 CL240）并列。B 节：总收益 U（全部 2,915 个窗口零扩展、日等权，mm，名义 98.75% 带）。三系统平均的带用逐日三系统平均序列。比值的三系统平均取"平均量之比"，括号内为"比值的平均"。\n')
    w(hdr); w(sep)
    for key, lab in (('H', 'H̄_c'), ('Hdel', 'Hdel̄_c'), ('W', 'W̄_c')):
        arow(lab, key)
        arow('　原始 %s（ẽ = 0）' % lab.replace('_c', ''), key, src_p=OP, src_t=OT)
    w('| H̄_c ÷ H̄ | %s | %s |' % (f(AT['H']['value'] / OT['H']['value'], 4), ' | '.join(f(AP[s]['H']['value'] / OP[s]['H']['value'], 4) for s in SYS)))
    for p, lab in PL:
        w('| ρ_c（%s） | %s（%s） | %s |' % (lab, f(AT['rho_H_%s_ratio_of_means' % p], 4), f(AT['rho_H_%s_mean_of_ratios' % p], 4),
                                          ' | '.join(f(AP[s]['rho_H_%s' % p], 4) for s in SYS)))
        w('| 　原始 ρ（%s） | %s（%s） | %s |' % (lab, f(OT['rho_H_%s_ratio_of_means' % p], 4), f(OT['rho_H_%s_mean_of_ratios' % p], 4),
                                             ' | '.join(f(OP[s]['rho_H_%s' % p], 4) for s in SYS)))
    brow('C-med（P10）基线', 'C-med|P10 (baseline)', '1_U_total')
    for m, ml in (('full', 'S-PI-c'), ('cheap', 'S-PI-cheap-c')):
        for p, pl in PRI:
            brow('%s（%s）' % (ml, pl), 'S-PI-c|%s|%s' % (m, p), '1_U_total')
    for p, pl in PRI:
        brow('C-c（%s）' % pl, 'C-c|' + p, '1_U_total')
    w('\n出手率（窗口数之比；C-c 与基线恒为 1）：\n')
    w('| 版本 | 三系统平均 | ' + ' | '.join(SYS) + ' |'); w(sep)
    for m, ml in (('full', 'S-PI-c'), ('cheap', 'S-PI-cheap-c')):
        for p, pl in PRI:
            nm = 'S-PI-c|%s|%s' % (m, p)
            w('| %s（%s） | %s | %s |' % (ml, pl, f(v(A[nm]['2_action_rate_count']), 4), ' | '.join(f(R[s][nm]['2_action_rate_count']['value'], 4) for s in SYS)))
    w('\n配对差（第 3 节主量；先逐日平均再重抽）：\n')
    w(hdr); w(sep)
    for lab in sorted(PRS['average']):
        w('| %s | %s | %s |' % (lab, qc(PRS['average'][lab]['1_U']), ' | '.join(qc(PRS['systems'][s][lab]['1_U']) for s in SYS)))
    w('')
    # ---------------- A full
    w('## 5. A 节完整表：修正之后的事后空间\n')
    for tag, P_, T_, title in (('c', AP, AT, '修正基线（残差 r）'), ('0', OP, OT, '原始（ẽ = 0；与 CL240 对照，见第 2 节）')):
        w('### %s\n' % title)
        w(hdr); w(sep)
        for key, lab, bd in (('H', 'H̄', True), ('Hdel', 'Hdel̄', True), ('W', 'W̄', True), ('Wdel', 'Wdel̄', False), ('J0', 'mean|r|（ẽ = 0 时为 J(S0)）', False)):
            w('| %s | %s | %s |' % (lab, qc(T_[key], 3, bd), ' | '.join(qc(P_[s][key], 3, bd) for s in SYS)))
        for p, lab in PL:
            for key, kl in (('Hp_%s' % p, 'H̄′'), ('Hdelp_%s' % p, 'Hdel̄′'), ('Wp_%s' % p, 'W̄′')):
                w('| %s（%s） | %s | %s |' % (kl, lab, qc(T_[key], 3, False), ' | '.join(qc(P_[s][key], 3, False) for s in SYS)))
            w('| ρ（%s） | %s（%s） | %s |' % (lab, f(T_['rho_H_%s_ratio_of_means' % p], 4), f(T_['rho_H_%s_mean_of_ratios' % p], 4),
                                             ' | '.join(f(P_[s]['rho_H_%s' % p], 4) for s in SYS)))
            w('| H̄ − H̄′（%s） | %s | %s |' % (lab, qc(T_['diff_H_%s' % p]), ' | '.join(qc(P_[s]['diff_H_%s' % p]) for s in SYS)))
            w('| W̄′ ÷ W̄（%s） | %s（%s） | %s |' % (lab, f(T_['Wratio_%s_ratio_of_means' % p], 4), f(T_['Wratio_%s_mean_of_ratios' % p], 4),
                                                ' | '.join(f(P_[s]['Wratio_%s' % p], 4) for s in SYS)))
        for q in ('mean', 'q25', 'median', 'q75'):
            w('| 窗内 Spearman(D, 线性投影)：窗口分布 %s | | %s |' % (q, ' | '.join(f(P_[s]['pt1_spearman']['window_distribution'][q], 4) for s in SYS)))
        w('| 窗内 Spearman：日等权均值 | | %s |' % ' | '.join(f(P_[s]['pt1_spearman']['day_equal_mean']['value'], 4) for s in SYS))
        w('| 全部替换合并 Pearson² | %s | %s |' % (f(T_['pt1_pooled_R2_mean'], 4), ' | '.join(f(P_[s]['pt1_pooled']['R2_squared_pearson'], 4) for s in SYS)))
        w('')
    # ---------------- B full
    w('## 6. B 节完整表：修正基线上的选择与再修正\n')
    keys = [('1_U_total', '总收益 U', True, 3), ('1_U_increment_over_Cmed', '相对 C-med 的增量（= 配对差 1 / 3）', True, 3),
            ('2_action_rate_day_mean', '出手率（日等权）', False, 4), ('5_share_of_acted_D<0', '出手中 D_c < 0 的比例', False, 4),
            ('5_share_of_acted_D<-Delta', '出手中 D_c < −Δ 的比例', False, 4), ('5_share_of_acted_D>Delta', '出手中 D_c > Δ 的比例', False, 4),
            ('9_pred_mean_acted', '出手窗口 D̂_c 均值', True, 3), ('9_real_mean_acted', '出手窗口实现 D_c 均值', True, 3),
            ('9_pred_minus_real_acted', 'D̂_c − D_c', True, 3)]
    fw = R[SYS[0]]['forwards']
    for m, ml in (('full', 'S-PI-c'), ('cheap', 'S-PI-cheap-c')):
        for p, pl in PRI:
            nm = 'S-PI-c|%s|%s' % (m, p)
            w('### %s（%s 先验）\n' % (ml, pl))
            w(hdr); w(sep)
            for k, kl, bd, d in keys:
                if k in R[SYS[0]][nm]:
                    brow(kl, nm, k, d, bd)
            w('| 出手窗口数 | | %s |' % ' | '.join(f(R[s][nm]['2_action_rate_count']['acted']) for s in SYS))
            if m == 'cheap':
                w('| 两者都出手的窗口中所选动作与全量相同的比例 | | %s |' % ' | '.join(f(v(R[s][nm]['x_same_action_as_full_share_of_both_acted']), 4) for s in SYS))
            x = fw['S-PI-c %s' % m]
            w('| 每窗前向数（全部窗口中位数 / 均值） | %s / %s | |' % (f(x['median_all'], 0), f(x['mean_all'], 1)))
            w('\n逐折阈值（τ*、网格点、训练日增量 U、出手率）：\n')
            w('| 系统 | 折 0 | 折 1 | 折 2 | 折 3 | 折 4 |'); w('|---|---|---|---|---|---|')
            for s in SYS:
                c = ['τ=%s，g%s，U=%s，率=%s' % (f(x_['chosen']['tau']), x_['chosen']['grid'], f(x_['chosen']['U']), f(x_['chosen']['rate'], 4))
                     for x_ in sorted(R[s][nm]['x_selections'], key=lambda z: z['outer_fold'])]
                w('| %s | %s |' % (s, ' | '.join(c)))
            w('')
    for p, pl in PRI:
        nm = 'C-c|' + p
        w('### C-c（%s 先验）\n' % pl)
        w(hdr); w(sep)
        for k, kl, bd, d in keys[:2] + keys[3:6]:
            if k in R[SYS[0]][nm]:
                brow(kl.replace('出手中', '窗口中'), nm, k, d, bd)
        w('| 每窗前向数 | 1 | |')
        w('\n逐折选出的 λ、α（内层留出 U 最大；并列取较小 λ、再取较大 α）：\n')
        w('| 系统 | 折 0 | 折 1 | 折 2 | 折 3 | 折 4 |'); w('|---|---|---|---|---|---|')
        for s in SYS:
            c = ['λ=%s%s，内层 U=%s' % (f(x_['lam'], 1), ('，α=%s' % f(x_['alpha'], 1)) if x_.get('alpha') is not None else '', f(x_['inner_U']))
                 for x_ in sorted(PF[s]['C-c|' + p], key=lambda z: z['outer_fold'])]
            w('| %s | %s |' % (s, ' | '.join(c)))
        w('')
    w('### 基线与恒不出手的 S-PI-c\n')
    w(hdr); w(sep)
    brow('C-med（P10）基线', 'C-med|P10 (baseline)', '1_U_total')
    brow('恒不出手的 S-PI-c 总收益', 'S-PI-c never acts (= baseline)', '1_U_total')
    w('')
    w('## 7. 运行核对（RUN_CHECKS.json）\n')
    w('```json\n' + json.dumps({k: x for k, x in RC.items() if k != 'inputs'}, indent=1, ensure_ascii=False, sort_keys=True) + '\n```\n')
    open(dst, 'w', encoding='utf-8', newline='\n').write('\n'.join(o))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
