"""Render CL247 SUMMARY.json / PROFILES.json / RUN_CHECKS.json into markdown tables (numbers only, no reading).
usage: python make_report_cl247.py OUT_DIR TABLES.md"""
import json
import math
import os
import sys

D = sys.argv[1]
S = json.load(open(os.path.join(D, 'SUMMARY.json'), encoding='utf-8'))
PR = json.load(open(os.path.join(D, 'PROFILES.json'), encoding='utf-8'))
CK = json.load(open(os.path.join(D, 'RUN_CHECKS.json'), encoding='utf-8'))
R = S['results']
SYS = ['20261006', '20261007', '20261008']
COLS = ['average'] + SYS
L = []


def f(x, d=3):
    if x is None:
        return '—'
    if isinstance(x, str):
        return x
    if isinstance(x, float) and not math.isfinite(x):
        return 'nan'
    return ('%.' + str(d) + 'f') % x


def fb(q, d=3):
    """value [low, high]"""
    if not isinstance(q, dict) or 'value' not in q:
        return '—'
    b = q.get('band') or {}
    if b.get('usable') and 'low' in b:
        return '%s [%s, %s]' % (f(q['value'], d), f(b['low'], d), f(b['high'], d))
    return f(q['value'], d)


def block(sysk):
    return R['average'] if sysk == 'average' else R['systems'][sysk]


def get(d, *ks):
    for k in ks:
        if not isinstance(d, dict) or k not in d:
            return None
        d = d[k]
    return d


VERS = ['S-PI-med', 'S-PI-mean', 'S-PI(G-med)', 'S-PI(NC-1)', 'S-PI(NC-2)',
        'R-native(med)', 'R-native(mean)', 'R-native(med)-all', 'R-native(mean)-all',
        'C-med(P10)', 'C-G-med', 'C-NC-1', 'C-NC-2']


def h(t):
    L.append('\n' + t + '\n')


def table(head, rows):
    L.append('| ' + ' | '.join(head) + ' |')
    L.append('|' + '---|' * len(head))
    for r in rows:
        L.append('| ' + ' | '.join(str(x) for x in r) + ' |')


# ---------------------------------------------------------------- paired
h('### 表 A1 第 4 节配对差（mm，名义 98.75% 日级带）')
pairs = list(R['paired']['average'])
table(['配对差'] + ['三系统平均' if c == 'average' else c for c in COLS],
      [[p] + [fb(get(R['paired'], 'average' if c == 'average' else 'systems', *([] if c == 'average' else [c]), p, '1_U')) for c in COLS]
       for p in pairs])

# ---------------------------------------------------------------- versions
h('### 表 A2 各版本的 U（mm，带）与出手率')
table(['版本'] + ['%s U' % ('平均' if c == 'average' else c) for c in COLS] + ['出手率（平均）'],
      [[v] + [fb(get(block(c), v, '1_U')) for c in COLS] + [f(get(block('average'), v, '2_action_rate_count', 'value'), 4)]
       for v in VERS])

h('### 表 A3 各版本：出手中 D < 0 / < −Δ / > Δ 的比例，出手窗口上预测对实现（mm），每窗前向数（三系统平均）')
rows = []
for v in VERS:
    b = block('average')[v]
    rows.append([v, f(get(b, '5_share_of_acted_D<0', 'value'), 4), f(get(b, '5_share_of_acted_D<-Delta', 'value'), 4),
                 f(get(b, '5_share_of_acted_D>Delta', 'value'), 4), f(get(b, '9_pred_mean_acted', 'value')),
                 f(get(b, '9_real_mean_acted', 'value')), f(get(b, '9_pred_minus_real_acted', 'value')),
                 f(get(b, 'forwards_per_window', 'mean'), 2), f(get(b, 'forwards_per_window', 'median'), 1)])
table(['版本', 'D<0', 'D<−Δ', 'D>Δ', '预测均值', '实现均值', '预测−实现', '前向数均值', '前向数中位数'], rows)

for c in SYS:
    h('### 表 A3-%s 同上，系统 %s' % (c, c))
    rows = []
    for v in VERS:
        b = block(c)[v]
        rows.append([v, f(get(b, '2_action_rate_count', 'value'), 4), f(get(b, '5_share_of_acted_D<0', 'value'), 4),
                     f(get(b, '5_share_of_acted_D<-Delta', 'value'), 4), f(get(b, '5_share_of_acted_D>Delta', 'value'), 4),
                     fb(get(b, '9_pred_mean_acted')), fb(get(b, '9_real_mean_acted')), fb(get(b, '9_pred_minus_real_acted'))])
    table(['版本', '出手率', 'D<0', 'D<−Δ', 'D>Δ', '预测均值', '实现均值', '预测−实现'], rows)

# ---------------------------------------------------------------- section 2
h('### 表 A4 收益分解（第 2.1 节；出手窗口）')
rows = []
for v in ('S-PI-med', 'S-PI-mean'):
    for c in COLS:
        d = R['section2'][c]['decomposition|' + v]
        q = d.get('ADE_action_to_mode_m_mm') or {}
        rows.append([v, '平均' if c == 'average' else c, f(get(d, 'switch_share_of_acted', 'value'), 4),
                     fb(d['U']), fb(d['U_switch']), fb(d['U_within']),
                     f(get(d, 'switch_contribution_share_of_U', 'value'), 3), f(get(d, 'within_contribution_share_of_U', 'value'), 3),
                     '%s / %s / %s / %s / %s' % tuple(f(q.get(k), 1) for k in ('min', 'q25', 'median', 'q75', 'max'))])
table(['版本', '系统', 'm(a)≠k0 比例', 'U', 'Dsw 贡献', 'Din 贡献', 'Dsw 份额', 'Din 份额', 'ADE(ŷ_a, ŷ_0^m) min/q25/中位/q75/max（mm）'], rows)

h('### 表 A5 原生事后上界、代理事后上界与混合均值（mm，带）')
keys = [('H_nat', 'H̄_nat（全部窗口）'), ('H_nat_replaceable_only_zero_extended', 'H̄_nat（可替换窗口，零扩展）'),
        ('H_swap', 'H̄（代理替换，全部窗口零扩展）'), ('H_nat_on_replaceable_windows', 'H̄_nat（只在可替换窗口上平均）'),
        ('H_swap_on_replaceable_windows', 'H̄（只在可替换窗口上平均）'), ('U_mix', 'U_mix（全部窗口）'),
        ('U_mix_replaceable_only_zero_extended', 'U_mix（可替换窗口，零扩展）'),
        ('k0_not_best_native_share', '事后最优原生模态 ≠ k0 的窗口比例'), ('U_mix_share_of_windows_D<0', 'ŷ_mix 收益 < 0 的窗口比例')]
table(['量'] + ['平均' if c == 'average' else c for c in COLS],
      [[lab] + [fb(R['section2'][c].get(k)) for c in COLS] for k, lab in keys])

# ---------------------------------------------------------------- section 3
P3 = PR['section3']


def prof(c, key):
    return P3[c]['profiles'].get(key)


h('### 表 A6 P3 各层 x 方向偏差（加权均值，m）：t = 10、20、30（1、2、3 s）')
rows = []
for c in COLS:
    for l in range(3):
        r = ['平均' if c == 'average' else c, 'P3-%d' % l]
        for t in (9, 19, 29):
            r.append(' / '.join(f(prof(c, '%s|P3|%d' % (p, l))['mean'][t][0], 3) for p in ('top1', 'mix', 'cv')))
        r.append(prof(c, 'top1|P3|%d' % l)['windows'])
        rows.append(r)
table(['系统', '层', 't=10 Top-1 / mix / CV', 't=20 Top-1 / mix / CV', 't=30 Top-1 / mix / CV', '窗口数'], rows)

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code'))
import numpy as np  # noqa: E402
import cl247_core as Z  # noqa: E402


def r2u(curve, fz):
    """Uncentered R^2 = 1 - SS_res / sum y^2 of each model, recomputed from the delivered curve; coefficients are
    re-fitted and must equal the delivered ones."""
    y = np.asarray(curve, dtype=np.float64)
    re = Z.shape_fit(y)
    cols = {'c': np.ones(30), 'b': Z.T_SEC, 'a': Z.T_SEC ** 2}
    out = {}
    for m, terms in Z.MODELS.items():
        for k in terms:
            assert abs(re[m]['coef'][k] - fz[m]['coef'][k]) <= 1e-12 * max(1.0, abs(fz[m]['coef'][k])), (m, k)
        pred = sum(fz[m]['coef'][k] * cols[k] for k in terms)
        out[m] = 1.0 - float(((y - pred) ** 2).sum()) / float((y ** 2).sum())
    return out


h('### 表 A7 形状拟合（P3 各层 Top-1 x 分量曲线，t 以秒计）')
L.append('括号内为两种 R²：中心化 R²（= 1 − SS_res ÷ Σ(y − ȳ)²，实现细节第 21 条，运行内计算）/ 非中心化 R²（= 1 − SS_res ÷ Σy²，报告生成时由交付的聚合曲线补算，系数逐个复核相同）。中心化定义下 M1（常数）的 R² 恒为 0；M1–M3 都不含截距，非中心化 R² 可在四个模型之间比较。')
for c in COLS:
    rows = []
    for l in range(3):
        for stat in ('mean', 'median'):
            fz = P3[c]['shape_fits']['P3_%d|%s' % (l, stat)]
            im = fz['implied']
            ru = r2u(np.asarray(prof(c, 'top1|P3|%d' % l)[stat])[:, 0], fz)
            rows.append(['P3-%d' % l, '均值' if stat == 'mean' else '中位数',
                         '%s (%s / %s)' % (f(fz['M1_c']['coef']['c'], 4), f(fz['M1_c']['R2'], 3), f(ru['M1_c'], 3)),
                         '%s (%s / %s)' % (f(fz['M2_bt']['coef']['b'], 4), f(fz['M2_bt']['R2'], 3), f(ru['M2_bt'], 3)),
                         '%s (%s / %s)' % (f(fz['M3_at2']['coef']['a'], 4), f(fz['M3_at2']['R2'], 3), f(ru['M3_at2'], 3)),
                         '%s / %s / %s (%s)' % (f(fz['M4_c_bt_at2']['coef']['c'], 4), f(fz['M4_c_bt_at2']['coef']['b'], 4),
                                                f(fz['M4_c_bt_at2']['coef']['a'], 4), '%s / %s' % (f(fz['M4_c_bt_at2']['R2'], 3), f(ru['M4_c_bt_at2'], 3))),
                         f(im['v_bar_mps'], 3), f(im['M1_time_shift_s=c/v_bar'], 4), f(im['M2_velocity_bias_mps=b'], 4),
                         f(im['M3_accel_bias_mps2=2a'], 4)])
    h('#### %s' % ('三系统平均' if c == 'average' else '系统 ' + c))
    table(['层', '曲线', 'M1 c (R²)', 'M2 b (R²)', 'M3 a (R²)', 'M4 c / b / a (R²)', 'v̄ (m/s)', 'c/v̄ (s)', 'b (m/s)', '2a (m/s²)'], rows)

h('### 表 A8 按初始加速度再分层：P3 × a0 三档的 x 分量（加权均值 / 加权中位数，m），t = 10、20、30')
for c in COLS:
    rows = []
    for l in range(3):
        for tr in (0, 1, 2, -1):
            r = ['P3-%d' % l, {0: 'a0<−0.5', 1: '−0.5≤a0≤0.5', 2: 'a0>0.5', -1: '不可估'}[tr]]
            for p in ('top1', 'cv'):
                e = prof(c, '%s|P3xA0|%d|%d' % (p, l, tr))
                if not e or 'mean' not in e:
                    r += ['—'] * 3
                else:
                    r += ['%s / %s' % (f(e['mean'][t], 3), f(e['median'][t], 3)) for t in (9, 19, 29)]
            e = prof(c, 'top1|P3xA0|%d|%d' % (l, tr))
            r += [e['windows'] if e else 0, e['days'] if e else 0]
            rows.append(r)
    h('#### %s' % ('三系统平均' if c == 'average' else '系统 ' + c))
    table(['层', 'a0 档', 'Top-1 t=10', 'Top-1 t=20', 'Top-1 t=30', 'CV t=10', 'CV t=20', 'CV t=30', '窗口', '天'], rows)

h('### 表 A9 异质性：P3 第 0、2 层 t = 30 的 Top-1 x 分量均值（m）')
for c in COLS:
    rows = []
    for l in (0, 2):
        hz = P3[c]['heterogeneity']['P3_%d' % l]
        q = hz['day_distribution'] or {}
        rows.append(['P3-%d' % l, f(hz['overall_mean_x_t30_m'], 4), q.get('n'),
                     '%s / %s / %s / %s / %s' % tuple(f(q.get(k), 3) for k in ('min', 'q25', 'median', 'q75', 'max')),
                     f(hz['same_sign_day_share'], 3),
                     '; '.join('%s: %s (%d 窗, %d 天)' % (cty, f(v['mean'], 3), v['windows'], v['days']) for cty, v in hz['city'].items())])
    h('#### %s' % ('三系统平均' if c == 'average' else '系统 ' + c))
    table(['层', '三级均值', '天数', '逐天值 min / q25 / 中位 / q75 / max', '同号天比例', '按城市：均值（窗口数、天数）'], rows)

# full profiles
h('### 表 A10 第 3.1 节完整剖面（x、y 分量的加权均值与加权中位数，m；行为 t = 1…30 帧，列为层）')
for c in COLS:
    for p, pn in (('top1', 'Top-1（e）'), ('mix', 'ŷ_mix'), ('cv', 'CV')):
        if p == 'cv' and c != 'average' and c != SYS[0]:
            continue
        for sname, nl in (('P3', 3), ('P10', 10)):
            for stat in ('mean', 'median'):
                for comp, cn in ((0, 'x'), (1, 'y')):
                    h('#### %s · %s · %s · %s · %s 分量' % ('三系统平均' if c == 'average' else '系统 ' + c, pn, sname,
                                                          '加权均值' if stat == 'mean' else '加权中位数', cn))
                    head = ['t'] + ['%s-%d' % (sname, l) for l in range(nl)]
                    rows = [[t + 1] + [f(prof(c, '%s|%s|%d' % (p, sname, l))[stat][t][comp], 3) for l in range(nl)] for t in range(30)]
                    rows.append(['窗口数'] + [prof(c, '%s|%s|%d' % (p, sname, l))['windows'] for l in range(nl)])
                    table(head, rows)

h('### 表 A11 每折选出的 τ*（R-native 与 S-PI 各版本）')
rows = []
for c in SYS:
    for v, sels in sorted(R['per_fold'][c].items()):
        rows.append([c, v] + ['%s (grid %s)' % (f(s['chosen']['tau'], 3) if isinstance(s['chosen']['tau'], float) else s['chosen']['tau'],
                                               s['chosen']['grid']) for s in sels])
table(['系统', '版本'] + ['折 %d' % a for a in range(5)], rows)

h('### 运行内核对（RUN_CHECKS.json）')
L.append('```json\n' + json.dumps({k: v for k, v in CK.items() if k != 'inputs'}, indent=1, ensure_ascii=False) + '\n```')
open(sys.argv[2], 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
print('written', sys.argv[2], len(L), 'lines')
