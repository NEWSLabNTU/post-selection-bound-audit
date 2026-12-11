"""Render CL243 tables from a SUMMARY.json / RUN_CHECKS.json directory (argv[1]) into argv[2] (Markdown)."""
import json
import math
import os
import sys

SYS = ('20261006', '20261007', '20261008')
VERS = (('always', '恒出手'), ('positive', 'D̂ > 0'), ('nested', '嵌套阈值'))


def f(x, d=3):
    if x is None:
        return 'NA'
    if isinstance(x, str):
        return x
    if isinstance(x, bool):
        return str(x)
    if isinstance(x, int):
        return '{:,}'.format(x)
    if isinstance(x, float) and not math.isfinite(x):
        return 'NA'
    return ('%.' + str(d) + 'f') % x


def band(q, d=3):
    b = (q or {}).get('band')
    if not b:
        return '—'
    if not b.get('usable'):
        return '不可用'
    return '[%s, %s]' % (f(b['low'], d), f(b['high'], d))


def val(q):
    if isinstance(q, dict):
        v = q.get('value')
        return float('nan') if v in (None, 'nan') else v
    return q


def main(src, dst):
    S = json.load(open(os.path.join(src, 'SUMMARY.json'), encoding='utf-8'))
    RC = json.load(open(os.path.join(src, 'RUN_CHECKS.json'), encoding='utf-8'))
    R, A = S['results']['systems'], S['results']['average']
    o = []
    w = o.append
    cols = [s for s in SYS if s in R]

    def cells(name, key, d=3, with_band=True):
        out = []
        for s in cols:
            q = R[s][name][key]
            out.append('%s %s' % (f(val(q), d), band(q, d)) if with_band else f(val(q), d))
        q = A[name].get(key, {})
        out.append('%s %s' % (f(val(q), d), band(q, d)) if with_band else f(val(q), d))
        return out
    hdr = '| 量 | ' + ' | '.join(cols) + ' | 三系统平均 |'
    sep = '|---|' + '---|' * (len(cols) + 1)
    # ---------------- summary
    w('## 摘要表\n')
    w('U：全部 2,915 个窗口零扩展、日等权（mm），后附名义 98.75% 带；三系统平均的带用逐日三系统平均序列。出手率：窗口数之比 / 日等权。\n')
    for st in ('P3', 'P10'):
        w('### 先验 %s\n' % st)
        w(hdr); w(sep)
        for pol in ('S', 'D'):
            for v, lab in VERS:
                nm = '%s-PI|%s|%s' % (pol, st, v)
                w('| %s-PI %s：U | %s |' % (pol, lab, ' | '.join(cells(nm, '1_U'))))
                rc = [f(R[s][nm]['2_action_rate_count']['value'], 4) + ' / ' + f(val(R[s][nm]['2_action_rate_day_mean']), 4) for s in cols]
                ra = f(val(A[nm]['2_action_rate_count']), 4) + ' / ' + f(val(A[nm]['2_action_rate_day_mean']), 4)
                w('| %s-PI %s：出手率 | %s | %s |' % (pol, lab, ' | '.join(rc), ra))
        for v, lab in (('full', '完整修正'), ('x', '只修 x 分量')):
            w('| C-PI %s：U | %s |' % (lab, ' | '.join(cells('C-PI|%s|%s' % (st, v), '1_U'))))
        for v, lab in (('full', '完整修正'), ('x', '只修 x 分量')):
            w('| S-PI 嵌套 − C-PI %s：配对差 | %s |' % (lab, ' | '.join(cells('diff|S-PI|%s|nested - C-PI|%s' % (st, v), '1_U'))))
        w('')
    # ---------------- full tables per policy
    w('## 1. S-PI 与 D-PI 完整表\n')
    keys = [('1_U', 'U', True, 3), ('8_repl_U', 'U（可替换窗口）', True, 3), ('3_oracle_mean', 'oracle 均值（H̄ 或 H̄^del）', False, 3),
            ('3_realization_ratio', '所选动作实现收益 ÷ oracle（均值之比）', False, 4), ('2_action_rate_day_mean', '出手率（日等权）', False, 4),
            ('5_share_of_acted_D<0', '出手中 D < 0 的比例', False, 4), ('5_share_of_acted_D<-Delta', '出手中 D < −Δ 的比例', False, 4),
            ('5_share_of_acted_D>Delta', '出手中 D > Δ 的比例', False, 4), ('9_pred_mean_acted', '出手窗口 D̂ 均值（条件日等权）', True, 3),
            ('9_real_mean_acted', '出手窗口实现均值（条件日等权）', True, 3), ('9_pred_minus_real_acted', 'D̂ − 实现', True, 3),
            ('4_Del', '删除分量 Del', False, 3), ('4_F', '填入分量 F', False, 3)]
    for st in ('P3', 'P10'):
        for pol in ('S', 'D'):
            for v, lab in VERS:
                nm = '%s-PI|%s|%s' % (pol, st, v)
                w('### %s-PI，先验 %s，%s\n' % (pol, st, lab))
                w(hdr); w(sep)
                for k, kl, bd, d in keys:
                    if k not in R[cols[0]][nm]:
                        continue
                    w('| %s | %s |' % (kl, ' | '.join(cells(nm, k, d, bd))))
                w('| 出手窗口数 | %s | |' % ' | '.join(f(R[s][nm]['2_action_rate_count']['acted']) for s in cols))
                if pol == 'S':
                    w('| 出手中所选动作 = oracle 最优替换 的占比 | %s | |' % ' | '.join(
                        '%s（%s / %s）' % (f(val(R[s][nm]['x_same_as_oracle_share_of_acted']), 4), R[s][nm]['x_same_as_oracle_share_of_acted']['same'],
                                         R[s][nm]['x_same_as_oracle_share_of_acted']['acted']) for s in cols))
                    if v == 'always':
                        w('| 可替换窗口中 argmax D̂ = oracle 的占比 | %s | |' % ' | '.join(
                            '%s（%s / %s）' % (f(val(R[s][nm]['x_argmax_same_as_oracle_share_of_replaceable']), 4),
                                             R[s][nm]['x_argmax_same_as_oracle_share_of_replaceable']['same'],
                                             R[s][nm]['x_argmax_same_as_oracle_share_of_replaceable']['windows']) for s in cols))
                if v == 'nested':
                    w('\n逐折选择（τ*、网格点、训练日上的 U 与出手率）：\n')
                    w('| 系统 | 折 0 | 折 1 | 折 2 | 折 3 | 折 4 |')
                    w('|---|---|---|---|---|---|')
                    for s in cols:
                        c = ['τ=%s，g%s，U=%s，率=%s' % (f(x['chosen']['tau'], 3) if not isinstance(x['chosen']['tau'], str) else x['chosen']['tau'],
                                                       x['chosen']['grid'], f(x['chosen']['U'], 3), f(x['chosen']['rate'], 4))
                             for x in sorted(R[s][nm]['x_selections'], key=lambda z: z['outer_fold'])]
                        w('| %s | %s |' % (s, ' | '.join(c)))
                w('')
    # ---------------- C-PI
    w('## 2. C-PI 完整表\n')
    for st in ('P3', 'P10'):
        for v, lab in (('full', '完整修正'), ('x', '只修 x 分量')):
            nm = 'C-PI|%s|%s' % (st, v)
            w('### C-PI，先验 %s，%s\n' % (st, lab))
            w(hdr); w(sep)
            w('| U（全部窗口） | %s |' % ' | '.join(cells(nm, '1_U')))
            w('| U（只计可替换窗口，其余记 0） | %s |' % ' | '.join(cells(nm, '1_U_replaceable_only_zero_extended')))
            w('| 出手率 | %s | 1 |' % ' | '.join('1' for _ in cols))
            for k, kl in (('5_share_of_acted_D<0', '收益 < 0 的窗口比例'), ('5_share_of_acted_D<-Delta', '收益 < −Δ 的窗口比例'),
                          ('5_share_of_acted_D>Delta', '收益 > Δ 的窗口比例')):
                w('| %s | %s |' % (kl, ' | '.join(cells(nm, k, 4, False))))
            w('| 先验预测收益均值（日等权） | %s |' % ' | '.join(cells(nm, '9_pred_mean_acted')))
            w('| 实现收益均值（日等权） | %s |' % ' | '.join(cells(nm, '9_real_mean_acted', 3, False)))
            w('')
    # ---------------- diffs
    w('## 3. 配对差（选择 − 直接修正；先逐日平均再重抽）\n')
    w(hdr); w(sep)
    for st in ('P3', 'P10'):
        for pol in ('S', 'D'):
            for v, lab in VERS:
                for c, cl in (('full', '完整'), ('x', '只修 x')):
                    nm = 'diff|%s-PI|%s|%s - C-PI|%s' % (pol, st, v, c)
                    w('| %s %s-PI %s − C-PI %s | %s |' % (st, pol, lab, cl, ' | '.join(cells(nm, '1_U'))))
    w('')
    # ---------------- priors
    w('## 4. 先验本身\n')
    w('全部天、全部可替换窗口上按三级权重平均的误差场 ē（mm；x = 沿行驶方向，y = 横向）。运行中实际使用的是逐折先验（只用训练日），见 `SUMMARY.json` 的 `prior_curves_outer_folds` 与 RUN_CHECKS 的逐折窗口数和十分位切点。\n')
    pc = S['results']['prior_curves_all_days']
    for s in cols:
        p = pc[s]['P3']
        strata = sorted(p['curve_x_mm'], key=int)
        w('### %s，P3（窗口数：%s）\n' % (s, '，'.join('层 %s %s' % (k, p['count'][k]) for k in strata)))
        w('| t（×0.1 s） | ' + ' | '.join('层%s x | 层%s y' % (k, k) for k in strata) + ' |')
        w('|---|' + '---|---|' * len(strata))
        for t in range(30):
            w('| %d | %s |' % (t + 1, ' | '.join('%s | %s' % (f(p['curve_x_mm'][k][t], 1), f(p['curve_y_mm'][k][t], 1)) for k in strata)))
        w('')
    for s in cols:
        p = pc[s]['P10']
        strata = sorted(p['curve_x_mm'], key=int)
        w('### %s，P10（全部天切点 %s）\n' % (s, ', '.join(f(c, 3) for c in p['cuts'])))
        w('| 层 | 窗口数 | x 均值（30 时刻平均） | y 均值（30 时刻平均） | x @3.0 s | y @3.0 s |')
        w('|---|---|---|---|---|---|')
        for k in strata:
            xs, ys = p['curve_x_mm'][k], p['curve_y_mm'][k]
            w('| %s | %s | %s | %s | %s | %s |' % (k, p['count'][k], f(sum(xs) / 30, 1), f(sum(ys) / 30, 1), f(xs[-1], 1), f(ys[-1], 1)))
        w('')
    w('## 5. 运行核对（RUN_CHECKS.json，逐折先验窗口数与切点从略，见文件）\n')
    rc = {k: v for k, v in RC.items()}
    rc['systems'] = {s: {k: v for k, v in d.items() if k != 'priors'} for s, d in RC['systems'].items()}
    w('```json\n' + json.dumps(rc, indent=1, ensure_ascii=False, sort_keys=True) + '\n```\n')
    open(dst, 'w', encoding='utf-8', newline='\n').write('\n'.join(o))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
