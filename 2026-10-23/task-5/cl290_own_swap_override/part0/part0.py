"""CL290 part 0 (DESIGN_CL290_v0_1.md section 1, SHA-256 f05eb8a5...): concentration of
A = N6 - C-med  (total|N6|F0 - total|baseline) and B = S - N6  (total|S|F0 - total|N6|F0)
over vehicle-days and ego-speed deciles.

Inputs: the three CL259 per-window files (SHA-256 checked against SHA256SUMS_CL259.txt) and the label-free
CL135 window table EGO_V0_BY_WINDOW.csv (window_id, vehicle_day, recording_id, ego_speed_t0_mps).
No truth, no server.  Depends on numpy and the standard library only.

Usage:
    python part0.py run     # real data -> PART0_SUMMARY.json, REPORT_CL290_PART0.md (stops on self-check failure)
    python part0.py test    # synthetic test (3 seeds x 30 windows x 4 days) against exact Fraction arithmetic
"""
import csv
import hashlib
import json
import math
import os
import sys
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TASK5 = os.path.normpath(os.path.join(HERE, '..', '..'))
CL259 = os.path.join(TASK5, 'cl259_direction_prior_selection_controls')
SEEDS = (20261006, 20261007, 20261008)
PER_WINDOW_REL = 'results/real/out/PER_WINDOW_s%d.csv'
CL259_SUMS = os.path.join(CL259, 'SHA256SUMS_CL259.txt')
WIN_TABLE_REL = 'cl135_seed2_formal_labelfree/EGO_V0_BY_WINDOW.csv'
WIN_TABLE = os.path.join(TASK5, WIN_TABLE_REL)
WIN_TABLE_SHA = '334c7ccc8b9a73347eed7129903323f880e1b795c4852778228caf07b61f68cd'
DESIGN_SHA = 'f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665'

N_DAYS = 40
N_WINDOWS = 2915
SELF_CHECK = {'A': 5.118, 'B': 2.501}
SELF_TOL = 5e-4
IDENTITY_TOL = 1e-9
DECILE_Q = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
TRIM_FRAC = 0.03

# trigger lines, design section 1 table
TRIGGERS = {
    'A': {'pos_days_lt': 26, 'drop2_ratio_lt': 0.60, 'max_day_share_gt': 0.20, 'n_pos_deciles_lt': 7,
          'max_ck_share_gt': 0.35, 'top2_ck_share_gt': 0.55, 'trim3_total_le': 0.0},
    'B': {'pos_days_lt': 24, 'drop2_ratio_lt': 0.50, 'max_day_share_gt': 0.25, 'n_pos_deciles_lt': 6,
          'max_ck_share_gt': 0.40, 'top2_ck_share_gt': 0.60},
}
OBJECTS = {'A': ('total|N6|F0', 'total|baseline'), 'B': ('total|S|F0', 'total|N6|F0')}


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------- structure and aggregation

class Structure:
    """Three-level nesting: window -> recording -> vehicle-day; days in byte order, recordings in byte order
    within a day, windows in input order within a recording."""

    def __init__(self, vehicle_day, recording):
        vehicle_day = list(vehicle_day)
        recording = list(recording)
        n = len(vehicle_day)
        rec_day = {}
        for i in range(n):
            if rec_day.setdefault(recording[i], vehicle_day[i]) != vehicle_day[i]:
                raise RuntimeError('recording %r spans more than one vehicle-day' % recording[i])
        self.days = sorted(set(vehicle_day), key=lambda s: s.encode('utf-8'))
        self.groups = []                                  # per day: list of index lists, one per recording
        for d in self.days:
            recs = sorted({recording[i] for i in range(n) if vehicle_day[i] == d}, key=lambda s: s.encode('utf-8'))
            self.groups.append([[i for i in range(n) if recording[i] == r] for r in recs])
        w = np.zeros(n, dtype=np.float64)                 # aggregation weight of each window
        for recs in self.groups:
            for idx in recs:
                for i in idx:
                    w[i] = 1.0 / (len(self.days) * len(recs) * len(idx))
        self.weight = w
        self.n = n

    def day_means(self, x):
        out = []
        for recs in self.groups:
            rec_means = [math.fsum(float(x[i]) for i in idx) / len(idx) for idx in recs]
            out.append(math.fsum(rec_means) / len(rec_means))
        return np.array(out, dtype=np.float64)

    def total(self, x):
        d = self.day_means(x)
        return math.fsum(d.tolist()) / len(d)


def seed_mean(per_seed):
    """per_seed: list of 1-D arrays (one per seed) -> element-wise arithmetic mean, summed in seed order."""
    acc = np.zeros_like(per_seed[0], dtype=np.float64)
    for a in per_seed:
        acc = acc + a
    return acc / len(per_seed)


def decile_bins(v0, replaceable):
    cuts = np.quantile(np.asarray(v0, dtype=np.float64)[np.asarray(replaceable, dtype=bool)], DECILE_Q)
    # left-closed right-open; last bin contains its right end (and everything above the 9th cut point)
    bins = np.searchsorted(cuts, np.asarray(v0, dtype=np.float64), side='right')
    return cuts, bins


def day_stats(st, x):
    d = st.day_means(x)
    total = math.fsum(d.tolist()) / len(d)
    order = np.argsort(-d, kind='stable')
    keep = np.ones(len(d), dtype=bool)
    keep[order[:2]] = False
    mean38 = math.fsum(d[keep].tolist()) / int(keep.sum())
    sum_d = math.fsum(d.tolist())
    return {
        'total_mean': total,
        'd_i': d.tolist(),
        'n_positive_days': int((d > 0).sum()),
        'drop_top2_days_mean': mean38,
        'drop_top2_days_ratio': mean38 / total,
        'max_day_share': float(d.max()) / sum_d,
    }


def decile_stats(st, x, bins):
    ck = []
    for k in range(10):
        xk = np.where(bins == k, x, 0.0)
        ck.append(st.total(xk))
    ck = np.array(ck, dtype=np.float64)
    sum_ck = math.fsum(ck.tolist())
    srt = np.sort(ck)[::-1]
    return {
        'C_k': ck.tolist(),
        'sum_C_k': sum_ck,
        'n_positive_deciles': int((ck > 0).sum()),
        'max_ck_share': float(srt[0]) / sum_ck,
        'top2_ck_share': float(srt[0] + srt[1]) / sum_ck,
    }


def trim_top_contrib(st, x, frac=TRIM_FRAC):
    contrib = st.weight * x
    nz = np.flatnonzero(x != 0)
    n_drop = int(math.ceil(frac * len(nz)))
    order = nz[np.argsort(-contrib[nz], kind='stable')]   # ties: input order
    dropped = order[:n_drop]
    tie_at_cut = bool(n_drop < len(order) and contrib[order[n_drop - 1]] == contrib[order[n_drop]])
    x2 = x.copy()
    x2[dropped] = 0.0
    return {
        'n_nonzero_windows': int(len(nz)),
        'n_dropped': n_drop,
        'trim3_total_mean': st.total(x2),
        'tie_at_cut': tie_at_cut,
        'dropped_contribution_sum': math.fsum(contrib[dropped].tolist()),
    }


def triggers(name, s):
    t = TRIGGERS[name]
    out = {
        'pos_days': s['n_positive_days'] < t['pos_days_lt'],
        'drop2_ratio': s['drop_top2_days_ratio'] < t['drop2_ratio_lt'],
        'max_day_share': s['max_day_share'] > t['max_day_share_gt'],
        'n_pos_deciles': s['n_positive_deciles'] < t['n_pos_deciles_lt'],
        'max_ck_share': s['max_ck_share'] > t['max_ck_share_gt'],
        'top2_ck_share': s['top2_ck_share'] > t['top2_ck_share_gt'],
    }
    if 'trim3_total_le' in t:
        out['trim3_total'] = s['trim3_total_mean'] <= t['trim3_total_le']
    return out


def analyse(st, x, bins, with_trim):
    s = day_stats(st, x)
    s.update(decile_stats(st, x, bins))
    if with_trim:
        s.update(trim_top_contrib(st, x))
    return s


# ---------------------------------------------------------------- real data

def load_real():
    sums = {}
    with open(CL259_SUMS, encoding='utf-8') as f:
        for line in f:
            p = line.split()
            if len(p) == 2:
                sums[p[1].lstrip('*')] = p[0]
    inputs = {}
    per_seed_rows = {}
    for s in SEEDS:
        rel = PER_WINDOW_REL % s
        if rel not in sums:
            raise RuntimeError('%s not listed in SHA256SUMS_CL259.txt' % rel)
        path = os.path.join(CL259, rel)
        h = sha256(path)
        if h != sums[rel]:
            raise RuntimeError('SHA-256 mismatch for %s: %s vs manifest %s' % (rel, h, sums[rel]))
        inputs['cl259_direction_prior_selection_controls/' + rel] = h
        with open(path, newline='', encoding='utf-8') as f:
            per_seed_rows[s] = list(csv.DictReader(f))
    h = sha256(WIN_TABLE)
    if h != WIN_TABLE_SHA:
        raise RuntimeError('SHA-256 mismatch for window table: %s' % h)
    inputs[WIN_TABLE_REL] = h
    with open(WIN_TABLE, newline='', encoding='utf-8') as f:
        tab = {r['window_id']: r for r in csv.DictReader(f)}

    wids = [r['window_id'] for r in per_seed_rows[SEEDS[0]]]
    for s in SEEDS[1:]:
        if [r['window_id'] for r in per_seed_rows[s]] != wids:
            raise RuntimeError('window order differs between seeds')
    if len(wids) != N_WINDOWS or len(set(wids)) != N_WINDOWS or set(tab) != set(wids):
        raise RuntimeError('window set mismatch (%d windows, table %d)' % (len(wids), len(tab)))
    rep = [r['replaceable'] for r in per_seed_rows[SEEDS[0]]]
    for s in SEEDS[1:]:
        if [r['replaceable'] for r in per_seed_rows[s]] != rep:
            raise RuntimeError('replaceable flags differ between seeds')
    replaceable = np.array([x == '1' for x in rep], dtype=bool)
    vehicle_day = [tab[w]['vehicle_day'] for w in wids]
    recording = [tab[w]['recording_id'] for w in wids]
    v0 = np.array([float(tab[w]['ego_speed_t0_mps']) for w in wids], dtype=np.float64)

    objects = {}
    for name, (hi, lo) in OBJECTS.items():
        per = [np.array([float(r[hi]) - float(r[lo]) for r in per_seed_rows[s]], dtype=np.float64) for s in SEEDS]
        objects[name] = seed_mean(per)
    return inputs, wids, replaceable, vehicle_day, recording, v0, objects


def run():
    synth_checks = test()
    inputs, wids, replaceable, vehicle_day, recording, v0, objects = load_real()
    st = Structure(vehicle_day, recording)
    if len(st.days) != N_DAYS:
        raise RuntimeError('expected %d vehicle-days, got %d' % (N_DAYS, len(st.days)))

    totals = {k: st.total(x) for k, x in objects.items()}
    ok = {k: abs(totals[k] - SELF_CHECK[k]) <= SELF_TOL for k in totals}
    print('self-check: A total %.10f (target %.3f) %s; B total %.10f (target %.3f) %s'
          % (totals['A'], SELF_CHECK['A'], ok['A'], totals['B'], SELF_CHECK['B'], ok['B']))
    if not all(ok.values()):
        print('SELF-CHECK FAILED: no statistics written.')
        sys.exit(2)

    cuts, bins = decile_bins(v0, replaceable)
    counts_all = [int((bins == k).sum()) for k in range(10)]
    counts_rep = [int(((bins == k) & replaceable).sum()) for k in range(10)]

    res = {}
    identity = {}
    for name, x in objects.items():
        s = analyse(st, x, bins, with_trim=(name == 'A'))
        s['triggers'] = triggers(name, s)
        s['discount'] = any(s['triggers'].values())
        res[name] = s
        weighted = math.fsum((st.weight * x).tolist())
        identity[name] = {
            'weighted_sum_total': weighted,
            'abs_diff_sum_d_over_40': abs(math.fsum(s['d_i']) / N_DAYS - weighted),
            'abs_diff_sum_C_k': abs(s['sum_C_k'] - weighted),
        }
        identity[name]['pass'] = (identity[name]['abs_diff_sum_d_over_40'] <= IDENTITY_TOL
                                  and identity[name]['abs_diff_sum_C_k'] <= IDENTITY_TOL)
    print('identity test (real data):', json.dumps(identity))
    if not all(v['pass'] for v in identity.values()):
        print('IDENTITY TEST FAILED')
        sys.exit(3)

    summary = {
        'design': 'DESIGN_CL290_v0_1.md section 1, SHA-256 ' + DESIGN_SHA,
        'inputs_sha256': inputs,
        'seeds': list(SEEDS),
        'n_windows': len(wids),
        'n_replaceable_windows': int(replaceable.sum()),
        'n_recordings': int(sum(len(g) for g in st.groups)),
        'vehicle_days_byte_order': st.days,
        'self_check': {k: {'total_mean': totals[k], 'target': SELF_CHECK[k], 'tol': SELF_TOL, 'pass': ok[k]}
                       for k in totals},
        'decile_cut_points_v0_mps': cuts.tolist(),
        'decile_window_counts_all': counts_all,
        'decile_window_counts_replaceable': counts_rep,
        'trigger_lines': TRIGGERS,
        'objects': {
            'A': dict(definition='mean over seeds of total|N6|F0 - total|baseline', **res['A']),
            'B': dict(definition='mean over seeds of total|S|F0 - total|N6|F0', **res['B']),
        },
    }
    with open(os.path.join(HERE, 'PART0_SUMMARY.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
        f.write('\n')
    write_report(summary, identity, synth_checks)
    print('wrote PART0_SUMMARY.json and REPORT_CL290_PART0.md')


def f6(x):
    return '%+.6f' % x


def write_report(S, identity, synth_checks):
    A, B = S['objects']['A'], S['objects']['B']
    L = []
    L.append('# CL290 第 0 部分报告：N6 与 S − N6 的集中度')
    L.append('')
    L.append('由 `part0.py run` 生成。设计：`DESIGN_CL290_v0_1.md` 第 1 节（SHA-256 `%s`）。不读真值，不连服务器。' % DESIGN_SHA)
    L.append('')
    L.append('## 输入')
    L.append('')
    for k, v in S['inputs_sha256'].items():
        L.append('- `%s` — `%s`' % (k, v))
    L.append('')
    L.append('窗口表取 window_id、vehicle_day、recording_id、ego_speed_t0_mps（作 v0，m/s）。三份逐窗文件的 SHA-256 与 '
             '`SHA256SUMS_CL259.txt` 的记录一致；窗口表的 window_id 集合与次序与逐窗文件相同。'
             '%d 个窗口，%d 个可替换，%d 个 recording，%d 个 vehicle-day。' %
             (S['n_windows'], S['n_replaceable_windows'], S['n_recordings'], len(S['vehicle_days_byte_order'])))
    L.append('')
    L.append('## 定义')
    L.append('')
    L.append('- A = `total|N6|F0` − `total|baseline`，B = `total|S|F0` − `total|N6|F0`；逐窗、逐种子相减后对三颗种子逐窗取算术平均。')
    L.append('- 聚合：窗口在 recording 内平均 → recording 在 vehicle-day 内平均 → 40 天等权；全部 2,915 个窗口参加。总均值 = 40 个 d_i 的平均。')
    L.append('- 去两天比值 = 去掉 d_i 最大的两天后 38 天的均值 ÷ 40 天的均值；最大一天占比 = max d_i ÷ Σ d_i。')
    L.append('- 十分位切点：可替换窗口 v0 的 `numpy.quantile`（线性插值）于 0.1,…,0.9；格为左闭右开，最后一格含右端'
             '（`numpy.searchsorted(cuts, v0, side="right")`）。C_k = 第 k 格以外窗口置 0 后的总均值。')
    L.append('- 去掉贡献最大的 3%%（只对 A）：贡献 = 三级聚合权重 × 值；在值不为 0 的窗口中按贡献从大到小取前 ceil(0.03 × 个数) 个，置 0 后重算总均值；排序并列时按输入次序（切点处并列：%s）。'
             % ('有' if A['tie_at_cut'] else '无'))
    L.append('')
    L.append('## 自检')
    L.append('')
    L.append('| 对象 | 总均值 | 目标 | 差 | 通过 |')
    L.append('|---|---|---|---|---|')
    for k in ('A', 'B'):
        c = S['self_check'][k]
        L.append('| %s | %.10f | %.3f ± 5e-4 | %.2e | %s |' % (k, c['total_mean'], c['target'],
                                                             abs(c['total_mean'] - c['target']), '是' if c['pass'] else '否'))
    L.append('')
    L.append('## 测试')
    L.append('')
    L.append('- 合成数据（3 颗种子 × 30 个窗口 × 4 天，`part0.py test`，`run` 时先执行）：脚本的 d_i、总均值、去两天比值、10 个 C_k 与 '
             'Fraction 精确手算逐位相同：%s。' % ('，'.join('%s %s' % (k, '相同' if v else '不同') for k, v in synth_checks.items())))
    for k in ('A', 'B'):
        i = identity[k]
        L.append('- 真实数据 %s：|Σ d_i ÷ 40 − Σ 权重×值| = %.3e，|Σ C_k − Σ 权重×值| = %.3e（阈 1e-9）：%s'
                 % (k, i['abs_diff_sum_d_over_40'], i['abs_diff_sum_C_k'], '通过' if i['pass'] else '不通过'))
    L.append('')
    L.append('## 统计量与触发线')
    L.append('')
    tA, tB = A['triggers'], B['triggers']
    yn = lambda b: '成立' if b else '不成立'
    L.append('| 统计量 | A 值 | A 触发线 | A | B 值 | B 触发线 | B |')
    L.append('|---|---|---|---|---|---|---|')
    L.append('| 正的天数 | %d | < 26 | %s | %d | < 24 | %s |' % (A['n_positive_days'], yn(tA['pos_days']), B['n_positive_days'], yn(tB['pos_days'])))
    L.append('| 去掉最大两天后的均值 ÷ 全部均值 | %.4f | < 0.60 | %s | %.4f | < 0.50 | %s |'
             % (A['drop_top2_days_ratio'], yn(tA['drop2_ratio']), B['drop_top2_days_ratio'], yn(tB['drop2_ratio'])))
    L.append('| 最大一天 ÷ Σ d_i | %.4f | > 0.20 | %s | %.4f | > 0.25 | %s |'
             % (A['max_day_share'], yn(tA['max_day_share']), B['max_day_share'], yn(tB['max_day_share'])))
    L.append('| C_k > 0 的十分位数 | %d | < 7 | %s | %d | < 6 | %s |'
             % (A['n_positive_deciles'], yn(tA['n_pos_deciles']), B['n_positive_deciles'], yn(tB['n_pos_deciles'])))
    L.append('| 最大 C_k ÷ Σ C_k | %.4f | > 0.35 | %s | %.4f | > 0.40 | %s |'
             % (A['max_ck_share'], yn(tA['max_ck_share']), B['max_ck_share'], yn(tB['max_ck_share'])))
    L.append('| 最大两个 C_k 之和 ÷ Σ C_k | %.4f | > 0.55 | %s | %.4f | > 0.60 | %s |'
             % (A['top2_ck_share'], yn(tA['top2_ck_share']), B['top2_ck_share'], yn(tB['top2_ck_share'])))
    L.append('| 去掉贡献最大的 3%% 窗口后的总均值 | %s | ≤ 0 | %s | — | 不适用 | — |'
             % (f6(A['trim3_total_mean']), yn(tA['trim3_total'])))
    L.append('')
    L.append('| | A：N6 − C-med | B：S − N6 |')
    L.append('|---|---|---|')
    L.append('| 总均值（mm） | %s | %s |' % (f6(A['total_mean']), f6(B['total_mean'])))
    L.append('| 去掉最大两天后 38 天的均值（mm） | %s | %s |' % (f6(A['drop_top2_days_mean']), f6(B['drop_top2_days_mean'])))
    L.append('| 判定 | %s | %s |' % ('折扣' if A['discount'] else '不折扣', '折扣' if B['discount'] else '不折扣'))
    L.append('')
    L.append('A 的去 3%%：值不为 0 的窗口 %d 个，去掉 %d 个。' % (A['n_nonzero_windows'], A['n_dropped']))
    L.append('')
    L.append('## 40 个 d_i（mm，按 vehicle-day 字节序）')
    L.append('')
    L.append('| # | vehicle-day | A | B |')
    L.append('|---|---|---|---|')
    for i, d in enumerate(S['vehicle_days_byte_order']):
        L.append('| %d | %s | %s | %s |' % (i + 1, d, f6(A['d_i'][i]), f6(B['d_i'][i])))
    L.append('')
    L.append('## 速度十分位')
    L.append('')
    L.append('切点（m/s）：' + ', '.join('%.6f' % c for c in S['decile_cut_points_v0_mps']))
    L.append('')
    L.append('| 格 k | 窗口数（全部） | 窗口数（可替换） | C_k，A（mm） | C_k，B（mm） |')
    L.append('|---|---|---|---|---|')
    for k in range(10):
        L.append('| %d | %d | %d | %s | %s |' % (k + 1, S['decile_window_counts_all'][k], S['decile_window_counts_replaceable'][k],
                                             f6(A['C_k'][k]), f6(B['C_k'][k])))
    L.append('| Σ | %d | %d | %s | %s |' % (sum(S['decile_window_counts_all']), sum(S['decile_window_counts_replaceable']),
                                            f6(A['sum_C_k']), f6(B['sum_C_k'])))
    L.append('')
    with open(os.path.join(HERE, 'REPORT_CL290_PART0.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(L) + '\n')


# ---------------------------------------------------------------- synthetic test

def synth():
    """3 seeds x 30 windows x 4 days.  Layout chosen so every mean is a dyadic rational (exact in float):
    day0: 2 recordings x 4 windows; day1: 4 x 2; day2: 1 x 8; day3: recordings of 4 and 2 windows.
    Seed values are x-1, x, x+1 (hi - lo per seed), so the seed mean is the integer x exactly."""
    layout = [('d0', [4, 4]), ('d1', [2, 2, 2, 2]), ('d2', [8]), ('d3', [4, 2])]
    vd, rec = [], []
    for d, sizes in layout:
        for j, n in enumerate(sizes):
            vd += [d] * n
            rec += ['%s_r%d' % (d, j)] * n
    n = len(vd)
    assert n == 30
    x = [((7 * i) % 11) - 3 for i in range(n)]               # integers in [-3, 7]
    x[5] = 40                                                # one large window (day0)
    v0 = [float((13 * i) % 30) for i in range(n)]           # a permutation of 0..29
    hi = [[float(10 + x[i] + (s - 1)) for i in range(n)] for s in range(3)]
    lo = [[10.0] * n for _ in range(3)]
    return vd, rec, x, v0, hi, lo


def hand(vd, rec, xv, bins_of):
    """Exact Fraction computation of d_i, the drop-two-days ratio and C_k, written independently."""
    days = sorted(set(vd))
    def dmeans(vals):
        out = []
        for d in days:
            recs = sorted({rec[i] for i in range(len(vd)) if vd[i] == d})
            rm = []
            for r in recs:
                ws = [vals[i] for i in range(len(vd)) if rec[i] == r]
                rm.append(sum(ws, Fraction(0)) / len(ws))
            out.append(sum(rm, Fraction(0)) / len(rm))
        return out
    d = dmeans(xv)
    tot = sum(d, Fraction(0)) / len(d)
    srt = sorted(d, reverse=True)
    rest = srt[2:]
    ratio = (sum(rest, Fraction(0)) / len(rest)) / tot
    ck = []
    for k in range(10):
        vk = [xv[i] if bins_of[i] == k else Fraction(0) for i in range(len(vd))]
        dk = dmeans(vk)
        ck.append(sum(dk, Fraction(0)) / len(dk))
    return d, tot, ratio, ck


def test():
    vd, rec, x, v0, hi, lo = synth()
    per = [np.array(hi[s], dtype=np.float64) - np.array(lo[s], dtype=np.float64) for s in range(3)]
    xs = seed_mean(per)
    assert xs.tolist() == [float(v) for v in x]
    st = Structure(vd, rec)
    replaceable = np.ones(len(vd), dtype=bool)
    cuts, bins = decile_bins(v0, replaceable)
    # hand bins: v0 = 0..29, cuts are 2.9, 5.8, ..., 26.1 -> bin = floor(v0 / 3)
    hand_bins = [int(v // 3) for v in v0]
    assert bins.tolist() == hand_bins, (bins.tolist(), hand_bins)
    s = analyse(st, xs, bins, with_trim=False)
    hd, htot, hratio, hck = hand(vd, rec, [Fraction(v) for v in x], hand_bins)
    checks = {
        'd_i': s['d_i'] == [float(v) for v in hd],
        'total': s['total_mean'] == float(htot),
        'drop_top2_days_ratio': s['drop_top2_days_ratio'] == float(hratio),
        'C_k': s['C_k'] == [float(v) for v in hck],
    }
    print('synthetic d_i  script', s['d_i'])
    print('synthetic d_i  hand  ', [str(v) for v in hd])
    print('synthetic ratio script %r hand %s' % (s['drop_top2_days_ratio'], hratio))
    print('synthetic C_k  script', s['C_k'])
    print('synthetic C_k  hand  ', [str(v) for v in hck])
    print('bitwise equal:', checks)
    if not all(checks.values()):
        print('SYNTHETIC TEST FAIL')
        sys.exit(1)
    print('SYNTHETIC TEST PASS')
    return checks


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'run':
        run()
    elif cmd == 'test':
        test()
    else:
        print(__doc__)
        sys.exit(1)
