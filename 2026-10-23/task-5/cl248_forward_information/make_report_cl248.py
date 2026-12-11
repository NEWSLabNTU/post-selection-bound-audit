"""Render CL248 tables (SPEC v1.1 + AMENDMENT_01) from a SUMMARY.json / RUN_CHECKS.json directory (argv[1]) into argv[2]."""
import json
import math
import os
import sys

SYS = ('20261006', '20261007', '20261008')
FS = ('F0', 'F1', 'F2', 'F3')
ARMS = ('C', 'CG', 'S')
NL = '\n'


def f(x, d=3):
    if x is None:
        return 'NA'
    if isinstance(x, str):
        return {'nan': 'NA', 'inf': '+inf', '-inf': '−inf', 'Infinity': '+inf', '-Infinity': '−inf'}.get(x, x)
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
    R, A, PR, PF = S['results']['systems'], S['results']['average'], S['results']['pairs'], S['results']['per_fold']
    o = []
    w = o.append
    hdr = '| 量 | 三系统平均 | ' + ' | '.join(SYS) + ' |'
    sep = '|---|---|' + '---|' * len(SYS)

    def qc(q, d=3, bd=True):
        return ('%s %s' % (f(v(q), d), band(q, d) if bd else '')).strip()

    def prow(lab):
        w('| %s | %s | %s |' % (lab, qc(PR['average'][lab]['1_U']), ' | '.join(qc(PR['systems'][s][lab]['1_U']) for s in SYS)))

    def arow(label, name, key, d=3, bd=True):
        w('| %s | %s | %s |' % (label, qc(A[name].get(key, {}), d, bd), ' | '.join(qc(R[s][name].get(key, {}), d, bd) for s in SYS)))
    # ---------------- summary
    w('## 摘要表' + NL)
    w('全部为解耦调参（规格 v1.1）。总收益 U：全部 2,915 个窗口零扩展、日等权（mm），名义 98.75% 带；配对差先逐日平均再重抽；三系统平均的带用逐日三系统平均序列。' + NL)
    w('### 两个主终点' + NL)
    w(hdr); w(sep)
    prow('1: S(F3) - S(F0)')
    prow('1: CG(F3) - CG(F0)')
    w(NL + '### 配对差 1（信息：u(Fj) − u(F0)）' + NL)
    w(hdr); w(sep)
    for u in ARMS:
        for j in ('F1', 'F2', 'F3'):
            prow('1: %s(%s) - %s(F0)' % (u, j, u))
    w(NL + '### 配对差 2（执行器与门槛）' + NL)
    w(hdr); w(sep)
    for j in FS:
        prow('2: CG(%s) - C(%s)' % (j, j))
    for j in FS:
        prow('2: S(%s) - CG(%s)' % (j, j))
    w(NL + '### 12 个臂的总收益 U、出手率与每窗前向数' + NL)
    w('| 臂 | U 三系统平均 | ' + ' | '.join('U ' + s for s in SYS) + ' | 出手率（窗口数之比，三系统平均） | 每窗前向数（全部窗口中位数 / 均值） |')
    w('|---|---|' + '---|' * len(SYS) + '---|---|')
    w('| C-med（P10）基线 | %s | %s | 1 | 1 / 1.0 |' % (qc(A['C-med|P10 (baseline)']['1_U_total']),
                                                    ' | '.join(qc(R[s]['C-med|P10 (baseline)']['1_U_total']) for s in SYS)))
    for u in ARMS:
        for j in FS:
            nm = '%s|%s' % (u, j)
            fw = R[SYS[0]]['forwards'][nm]
            w('| %s(%s) | %s | %s | %s | %s / %s |' % (u, j, qc(A[nm]['1_U_total']), ' | '.join(qc(R[s][nm]['1_U_total']) for s in SYS),
                                                     f(v(A[nm]['2_action_rate_count']), 4), f(fw['median_all'], 0), f(fw['mean_all'], 1)))
    w('')
    # ---------------- full tables
    w('## 5. 各臂完整表' + NL)
    keys = [('1_U_total', '总收益 U', True, 3), ('1_U_increment_over_Cmed', '相对 C-med 的增量（= 配对差 3）', True, 3),
            ('2_action_rate_day_mean', '出手率（日等权）', False, 4), ('5_share_of_acted_D<0', '出手中 D < 0 的比例', False, 4),
            ('5_share_of_acted_D<-Delta', '出手中 D < −Δ 的比例', False, 4), ('5_share_of_acted_D>Delta', '出手中 D > Δ 的比例', False, 4),
            ('9_pred_mean_acted', '出手窗口预测均值', True, 3), ('9_real_mean_acted', '出手窗口实现均值', True, 3),
            ('9_pred_minus_real_acted', '预测 − 实现', True, 3)]
    for u in ARMS:
        for j in FS:
            nm = '%s|%s' % (u, j)
            w('### %s(%s)' % (u, j) + NL)
            w(hdr); w(sep)
            for k, kl, bd, d in keys:
                if k in R[SYS[0]][nm]:
                    arow(kl, nm, k, d, bd)
            w('| 出手窗口数 | | %s |' % ' | '.join(f(R[s][nm]['2_action_rate_count']['acted']) for s in SYS))
            fw = R[SYS[0]]['forwards'][nm]
            w('| 每窗前向数：全部窗口 中位数 / 均值；可替换窗口 中位数 / 均值 | %s / %s；%s / %s | |' % (
                f(fw['median_all'], 0), f(fw['mean_all'], 2), f(fw['median_replaceable'], 0), f(fw['mean_replaceable'], 2)))
            w('')
    w('### 配对差 3（各臂对 C-med（P10）基线的总增量）' + NL)
    w(hdr); w(sep)
    for u in ARMS:
        for j in FS:
            prow('3: %s(%s) - C-med(P10)' % (u, j))
    w('')
    # ---------------- coupled arms and CL245 comparison
    w('### 附报：F0 在 CL245 耦合调参下的三种用法（α、λ 按 C-c 的 U 联合选，CG / S 借用 C 的 λ*、α*；CL245 的 α 网格）' + NL)
    w(hdr); w(sep)
    for u in ARMS:
        arow('%sc(F0) 总收益 U' % u, '%sc|F0' % u, '1_U_total')
    for u in ARMS:
        prow('coupled: %sc(F0) - C-med(P10)' % u)
    for u in ARMS:
        prow('coupling: %s(F0) - %sc(F0)' % (u, u))
    c245 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cl245_selection_after_correction', 'results', 'real', 'out', 'SUMMARY.json')
    if os.path.exists(c245):
        P5 = json.load(open(c245, encoding='utf-8'))['results']['pairs']
        lab5 = '1: S-PI-c(full,Rrep) - C-med(P10)'
        w('| CL245：S-PI-c（R-learn-rep，全量）− C-med（P10） | %s | %s |' % (
            qc(P5['average'][lab5]['1_U']), ' | '.join(qc(P5['systems'][s][lab5]['1_U']) for s in SYS)))
        w('| 本次解耦：S(F0) − C-med（P10） | %s | %s |' % (
            qc(PR['average']['3: S(F0) - C-med(P10)']['1_U']), ' | '.join(qc(PR['systems'][s]['3: S(F0) - C-med(P10)']['1_U']) for s in SYS)))
    w('')
    # ---------------- per fold
    w('## 6. 每折选出的 λ、α、τ' + NL)
    for j in FS:
        w('### %s（解耦调参）' % j + NL)
        w('| 系统 | 量 | 折 0 | 折 1 | 折 2 | 折 3 | 折 4 |')
        w('|---|---|---|---|---|---|---|')
        for s in SYS:
            d = sorted(PF[s]['decoupled|' + j], key=lambda z: z['outer_fold'])
            w('| %s | α*（内层留出预测误差最小；三种用法共用） | %s |' % (s, ' | '.join(f(x['alpha'], 2) for x in d)))
            w('| %s | C 的 λ*（内层 U） | %s |' % (s, ' | '.join('%s（U=%s）' % (f(x['C_lam'], 1), f(x['C_inner_U'])) for x in d)))
            w('| %s | CG 的 (λ*, τ*)；网格点；训练日 U；出手率 | %s |' % (s, ' | '.join(
                '%s, %s；g%s；%s；%s' % (f(x['CG_chosen']['lam'], 1), f(x['CG_chosen']['tau']), x['CG_chosen']['grid'],
                                       f(x['CG_chosen']['U']), f(x['CG_chosen']['rate'], 4)) for x in d)))
            ts = sorted(PF[s]['decoupled|S|' + j], key=lambda z: z['outer_fold'])
            w('| %s | S 的 (λ*, τ*)；网格点；训练日 U；出手率 | %s |' % (s, ' | '.join(
                '%s, %s；g%s；%s；%s' % (f(x['chosen']['lam'], 1), f(x['chosen']['tau']), x['chosen']['grid'],
                                       f(x['chosen']['U']), f(x['chosen']['rate'], 4)) for x in ts)))
        w('')
    w('### F0 耦合调参（附报）' + NL)
    w('| 系统 | 量 | 折 0 | 折 1 | 折 2 | 折 3 | 折 4 |')
    w('|---|---|---|---|---|---|---|')
    for s in SYS:
        la = sorted(PF[s]['coupled|lam_alpha|F0'], key=lambda z: z['outer_fold'])
        w('| %s | (λ*, α*)（C-c 内层 U） | %s |' % (s, ' | '.join('%s, %s' % (f(x['lam'], 1), f(x['alpha'], 2)) for x in la)))
        for arm in ('CG', 'S'):
            ts = sorted(PF[s]['coupled|tau|%s|F0' % arm], key=lambda z: z['outer_fold'])
            w('| %s | %s 的 τ*；网格点；训练日 U；出手率 | %s |' % (s, arm, ' | '.join(
                '%s；g%s；%s；%s' % (f(x['chosen']['tau']), x['chosen']['grid'], f(x['chosen']['U']), f(x['chosen']['rate'], 4)) for x in ts)))
    w('')
    w('## 7. 运行核对（RUN_CHECKS.json）' + NL)
    w('```json' + NL + json.dumps({k: x for k, x in RC.items() if k != 'inputs'}, indent=1, ensure_ascii=False, sort_keys=True) + NL + '```' + NL)
    open(dst, 'w', encoding='utf-8', newline='\n').write(NL.join(o))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
