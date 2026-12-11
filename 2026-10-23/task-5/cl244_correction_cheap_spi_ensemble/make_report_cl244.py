"""Render CL244 tables from a SUMMARY.json / RUN_CHECKS.json directory (argv[1]) into argv[2] (Markdown)."""
import json
import math
import os
import sys

SYS = ('20261006', '20261007', '20261008')
CORR = [('C-mean|P3', 'C-mean（P3）'), ('C-mean|P10', 'C-mean（P10）'), ('C-med|P3', 'C-med（P3）'), ('C-med|P10', 'C-med（P10）'),
        ('C-shrink|P3', 'C-shrink（P3）'), ('C-shrink|P10', 'C-shrink（P10）'), ('C-learn-all', 'C-learn-all（丁）'),
        ('C-learn-rep', 'C-learn-rep（甲）')]
SPI = [('S-PI-full|P10', 'S-PI（P10，全量，CL243 复算）'), ('S-PI-full|P3', 'S-PI（P3，全量，CL243 复算）'),
       ('S-PI-full|Lrep', 'S-PI-L（rep 先验）'), ('S-PI-full|Lall', 'S-PI-L（all 先验）'),
       ('S-PI-cheap|P10', 'S-PI-cheap（P10 先验）'), ('S-PI-cheap|Lrep', 'S-PI-cheap（L-rep 先验）'),
       ('S-PI-cheap|Lall', 'S-PI-cheap（L-all 先验）')]
FWD = {'S-PI-full': 'S-PI-full', 'S-PI-cheap': 'S-PI-cheap', 'C-': 'correction', 'ensemble': 'ensemble'}


def f(x, d=3):
    if x is None or (isinstance(x, str) and x in ('nan', 'inf', '-inf')):
        return {'inf': '+inf', '-inf': '−inf'}.get(x, 'NA') if isinstance(x, str) else 'NA'
    if isinstance(x, str):
        return x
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
    R, A, PR, PF = S['results']['systems'], S['results']['average'], S['results']['paired'], S['results']['per_fold']
    o = []
    w = o.append
    hdr = '| 量 | 三系统平均 | ' + ' | '.join(SYS) + ' |'
    sep = '|---|---|' + '---|' * len(SYS)

    def ucell(name, key='1_U', d=3, bd=True):
        q = A[name].get(key, {})
        cells = ['%s %s' % (f(v(q), d), band(q, d) if bd else '')]
        for s in SYS:
            q = R[s][name].get(key, {})
            cells.append('%s %s' % (f(v(q), d), band(q, d) if bd else ''))
        return ' | '.join(c.strip() for c in cells)

    def fw(name):
        k = 'S-PI-full' if name.startswith('S-PI-full') else 'S-PI-cheap' if name.startswith('S-PI-cheap') else \
            'ensemble' if name == 'ensemble' else 'correction'
        x = R[SYS[0]]['forwards'][k]
        return '%s / %s' % (f(x['median_all'], 0), f(x['mean_all'], 1))
    # ---------------- summary
    w('## 摘要表\n')
    w('U：全部 2,915 个窗口零扩展、日等权（mm），名义 98.75%% 带；三系统平均的带用逐日三系统平均序列。每窗前向数：全部 2,915 个窗口的中位数 / 均值（三个系统相同）。C-best = %s（三系统平均嵌套 U 最大）。\n' % S['results']['C_best']['chosen'])
    w(hdr + ' 每窗前向数 |')
    w(sep + '---|')
    for nm, lab in CORR:
        w('| %s | %s | %s |' % (lab, ucell(nm), fw(nm)))
    w('| **C-best = %s** | %s | %s |' % (S['results']['C_best']['chosen'], ucell(S['results']['C_best']['chosen']), fw('C-')))
    for nm, lab in SPI:
        w('| %s | %s | %s |' % (lab, ucell(nm), fw(nm)))
    w('| 三种子集成 | %s | %s |' % (ucell('ensemble'), fw('ensemble')))
    w('')
    w('出手率（S-PI 各版本，窗口数之比；修正与集成恒为 1）：\n')
    w('| 版本 | ' + ' | '.join(SYS) + ' | 三系统平均 |')
    w('|---|' + '---|' * (len(SYS) + 1))
    for nm, lab in SPI:
        w('| %s | %s | %s |' % (lab, ' | '.join(f(R[s][nm]['2_action_rate_count']['value'], 4) for s in SYS), f(v(A[nm]['2_action_rate_count']), 4)))
    w('\n配对差（第 5 节；先逐日平均再重抽）：\n')
    w(hdr); w(sep)
    for lab in sorted(PR['average']):
        cells = ['%s %s' % (f(v(PR['average'][lab]['1_U'])), band(PR['average'][lab]['1_U']))]
        cells += ['%s %s' % (f(v(PR['systems'][s][lab]['1_U'])), band(PR['systems'][s][lab]['1_U'])) for s in SYS]
        w('| %s | %s |' % (lab, ' | '.join(cells)))
    w('\nS-PI-cheap（P10）÷ S-PI（P10）的三系统平均点值之比：%s。\n' % f(v(A['S-PI-cheap|P10']['1_U']) / v(A['S-PI-full|P10']['1_U']), 4))
    # ---------------- corrections full
    w('## 5. 修正的完整表\n')
    for nm, lab in CORR + [('ensemble', '三种子集成')]:
        w('### %s\n' % lab)
        w(hdr); w(sep)
        w('| U（全部窗口） | %s |' % ucell(nm))
        if '1_U_replaceable_only_zero_extended' in R[SYS[0]][nm]:
            w('| U（只计可替换窗口，其余记 0） | %s |' % ucell(nm, '1_U_replaceable_only_zero_extended'))
        for k, kl in (('5_share_of_acted_D<0', '收益 < 0 的窗口比例'), ('5_share_of_acted_D<-Delta', '收益 < −Δ 的窗口比例'),
                      ('5_share_of_acted_D>Delta', '收益 > Δ 的窗口比例')):
            w('| %s | %s |' % (kl, ucell(nm, k, 4, False)))
        w('')
    w('### C-best 的候选（三系统平均嵌套 U）\n')
    w('| 候选 | U |'); w('|---|---|')
    for k, x in S['results']['C_best']['candidates_three_system_U'].items():
        w('| %s | %s |' % (k, f(x)))
    w('')
    # ---------------- per-fold lambda / alpha
    w('## 6. 每折选出的 λ 与 α（内层留出 U 最大；并列取较小 λ、再取较大 α）\n')
    for m in ('C-shrink|P3', 'C-shrink|P10', 'C-learn-all', 'C-learn-rep'):
        w('### %s\n' % m)
        w('| 系统 | 折 0 | 折 1 | 折 2 | 折 3 | 折 4 |'); w('|---|---|---|---|---|---|')
        for s in SYS:
            cells = []
            for x in sorted(PF[s][m], key=lambda z: z['outer_fold']):
                cells.append('λ=%s%s，内层 U=%s' % (f(x['lam'], 1), ('，α=%s' % f(x['alpha'], 1)) if x.get('alpha') is not None else '', f(x['inner_U'])))
            w('| %s | %s |' % (s, ' | '.join(cells)))
        w('')
    # ---------------- S-PI full
    w('## 7. 插值选择各版本的完整表\n')
    keys = [('1_U', 'U', True, 3), ('8_repl_U', 'U（可替换窗口）', True, 3), ('3_realization_ratio', 'U ÷ H̄', False, 4),
            ('2_action_rate_day_mean', '出手率（日等权）', False, 4), ('5_share_of_acted_D<0', '出手中 D < 0 的比例', False, 4),
            ('5_share_of_acted_D<-Delta', '出手中 D < −Δ 的比例', False, 4), ('5_share_of_acted_D>Delta', '出手中 D > Δ 的比例', False, 4),
            ('9_pred_mean_acted', '出手窗口 D̂ 均值', True, 3), ('9_real_mean_acted', '出手窗口实现均值', True, 3),
            ('4_Del', '删除分量 Del', False, 3), ('4_F', '补入分量 F', False, 3)]
    for nm, lab in SPI:
        w('### %s\n' % lab)
        w(hdr); w(sep)
        for k, kl, bd, d in keys:
            w('| %s | %s |' % (kl, ucell(nm, k, d, bd)))
        w('| 出手窗口数 | | %s |' % ' | '.join(f(R[s][nm]['2_action_rate_count']['acted']) for s in SYS))
        if nm.startswith('S-PI-cheap'):
            for k, kl in (('x_same_argmax_as_full_share_of_replaceable', '可替换窗口中 argmax 与全量相同的比例'),
                          ('x_same_action_as_full_share_of_both_acted', '两者都出手的窗口中所选动作相同的比例')):
                w('| %s | | %s |' % (kl, ' | '.join(f(v(R[s][nm][k]), 4) for s in SYS)))
        w('\n逐折阈值（τ*、网格点、训练日 U、出手率）：\n')
        w('| 系统 | 折 0 | 折 1 | 折 2 | 折 3 | 折 4 |'); w('|---|---|---|---|---|---|')
        for s in SYS:
            cells = ['τ=%s，g%s，U=%s，率=%s' % (f(x['chosen']['tau']), x['chosen']['grid'], f(x['chosen']['U']), f(x['chosen']['rate'], 4))
                     for x in sorted(R[s][nm]['x_selections'], key=lambda z: z['outer_fold'])]
            w('| %s | %s |' % (s, ' | '.join(cells)))
        w('')
    # ---------------- cheap accuracy
    w('## 8. 偏移可加近似的精度\n')
    w('每窗 R² = 1 − Σ‖δ̃ − δ‖² ÷ Σ‖δ − δ̄‖²（全部替换，60 维展平；δ̄ 为该窗替换偏移的均值向量）。\n')
    w('| 量 | ' + ' | '.join(SYS) + ' |'); w('|---|' + '---|' * len(SYS))
    for q in ('mean', 'min', 'q25', 'median', 'q75', 'max', 'n'):
        w('| 窗口分布 %s | %s |' % (q, ' | '.join(f(R[s]['cheap_R2']['window_distribution'][q], 4) for s in SYS)))
    w('| 日等权均值 | %s |' % ' | '.join(f(v(R[s]['cheap_R2']['day_equal_mean']), 4) for s in SYS))
    w('| R² 无定义的可替换窗口 | %s |' % ' | '.join(f(R[s]['cheap_R2']['n_undefined']) for s in SYS))
    w('')
    w('每窗前向数（中位数 / 均值；全部窗口与可替换窗口）：\n')
    w('| 版本 | 全部窗口 | 可替换窗口 |'); w('|---|---|---|')
    for k, x in R[SYS[0]]['forwards'].items():
        w('| %s | %s / %s | %s / %s |' % (k, f(x['median_all'], 0), f(x['mean_all'], 2), f(x['median_replaceable'], 0), f(x['mean_replaceable'], 2)))
    w('')
    # ---------------- decomposition
    w('## 9. S-PI 的分解（P3、P10 嵌套版，本次复算；与 CL243 逐值相同，见第 2 节）\n')
    for nm, lab in SPI[:2]:
        w('### %s\n' % lab)
        w(hdr); w(sep)
        for st in ('v0<0.5', '0.5<=v0<5', 'v0>=5'):
            w('| B5 层 %s：U（窗口 %s） | %s | %s |' % (st, f(R[SYS[0]][nm]['10_strata'][st]['windows']), f(A[nm]['10_strata'][st]['U']),
                                                    ' | '.join(f(R[s][nm]['10_strata'][st]['U']) for s in SYS)))
        for k, kl in (('4_Del', '删除分量 Del'), ('4_F', '补入分量 F')):
            w('| %s | %s |' % (kl, ucell(nm, k, 3, False)))
        for q in ('top0.01', 'top0.05', 'top0.1'):
            w('| 集中度：前 %s 窗口的正贡献份额 | %s | %s |' % (q[3:], f(A[nm]['6_concentration'].get(q), 4),
                                                          ' | '.join(f(R[s][nm]['6_concentration'][q], 4) for s in SYS)))
        w('| 去掉任一天后 U 的范围 | [%s, %s] | %s |' % (f(A[nm]['6_leave_one_day_out']['min']), f(A[nm]['6_leave_one_day_out']['max']),
                                                   ' | '.join('[%s, %s]' % (f(R[s][nm]['6_leave_one_day_out']['min']), f(R[s][nm]['6_leave_one_day_out']['max'])) for s in SYS)))
        for k, kl in (('5_share_of_acted_D<-Delta', '所选动作 D < −Δ'), ('5_share_of_acted_D>Delta', '所选动作 D > Δ')):
            w('| %s | %s |' % (kl, ucell(nm, k, 4, False)))
        num = lambda x: float(x) if not isinstance(x, str) else float('nan')  # noqa: E731
        mid = [1 - num(R[s][nm]['5_share_of_acted_D<-Delta']['value']) - num(R[s][nm]['5_share_of_acted_D>Delta']['value']) for s in SYS]
        w('| 所选动作 \\|D\\| ≤ Δ（1 减两者；平均列为三系统算术平均） | %s | %s |' % (f(sum(mid) / 3, 4), ' | '.join(f(x, 4) for x in mid)))
        w('')
    w('## 10. 运行核对（RUN_CHECKS.json）\n')
    w('```json\n' + json.dumps({k: x for k, x in RC.items() if k != 'inputs'}, indent=1, ensure_ascii=False, sort_keys=True) + '\n```\n')
    open(dst, 'w', encoding='utf-8', newline='\n').write('\n'.join(o))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
