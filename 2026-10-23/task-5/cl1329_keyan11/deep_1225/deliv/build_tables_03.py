"""Version 03 (02 ran once, run01 kept; its k-needed table had 10 separator cells for 11 columns, fixed here; the two
check columns are labelled as over all window x seed cases).  Version 02 of build_tables_01.py (01 ran once, run01 kept): unit ratios at 6 decimals; the k-needed table names the
count at or below 256 and says its mean and quantiles are over those.  Build the tables of the deepen batch-1 delivery from one saved read of the 241 run (research 11, 2026-12-25; own tool).
Every number is taken from a line of the saved read (or, for the support counts of step 0, of the step-0 output) and the
row carries a claim tag bound to that line (Cnnn | line | path | n | contains "<the whole line>").  Points are rounded
to the stated decimals; band ends are rounded outward.  NDPNet, AutoBot and Wayformer only; DenseTNT is not on stdout.
Writes two new files: <out stem>.md (tables) and <out stem>_CLAIMS.txt.
usage: python -I -B build_tables_01.py <T5> <read file rel. to T5> <step-0 file rel. to T5> <first claim number> <out stem>"""
import decimal
import hashlib
import re
import sys
from pathlib import Path

T5 = Path(sys.argv[1])
READ, INV = sys.argv[2], sys.argv[3]
NEXT = [int(sys.argv[4])]
STEM = Path(sys.argv[5])
M3 = ('NDPNet', 'AutoBot', 'Wayformer')
KS = (1, 2, 4, 8, 16, 32, 64, 128, 256)
TEN = ('N1(F0)', 'N2(F0)', 'N3(F0)', 'N4(F0)', 'N5(F0)', 'N6(F0)', 'N6-1se', 'C(F0)', 'CG(F0)', 'M1')
CLAIMS = []


def lines_of(rel):
    return (T5 / rel).read_text(encoding='utf-8', errors='strict').replace('\r', '').split('\n')


RL, IL = lines_of(READ), lines_of(INV)


def find(pat, src='read', start=None):
    """the one line matching ^pat (regex) in the source, inside the section starting at line `start` if given."""
    L = RL if src == 'read' else IL
    rx = re.compile('^' + pat)
    lo, hi = 0, len(L)
    if start is not None:
        lo = L.index(start) + 1
        hi = next((i for i in range(lo, len(L)) if L[i].startswith('== ')), len(L))
    hits = [i for i in range(lo, hi) if rx.search(L[i])]
    assert len(hits) == 1, (pat, start, len(hits))
    i = hits[0]
    assert '"' not in L[i] and '|' not in L[i]
    return i + 1, L[i]


def tag(found, src='read'):
    n, line = found
    c = 'C%03d' % NEXT[0]
    NEXT[0] += 1
    path = 'T5\\' + (READ if src == 'read' else INV).replace('/', '\\')
    CLAIMS.append('%s | line | %s | %d | contains "%s"' % (c, path, n, line))
    return '[%s]' % c


def field(line, key):
    m = re.search(r'(?:^| )' + re.escape(key) + r'=(\S+)', line)
    assert m, (key, line)
    return m.group(1)


def r(x, d):
    if x in ('NA', 'None', 'nan'):
        return 'NA'
    q = decimal.Decimal(x).quantize(decimal.Decimal(1).scaleb(-d), rounding=decimal.ROUND_HALF_EVEN)
    return '%.*f' % (d, q) if q != 0 else '%.*f' % (d, 0)


def band(pair, d):
    lo, hi = pair.split(',')
    if 'NA' in (lo, hi) or 'None' in (lo, hi):
        return 'NA'
    e = decimal.Decimal(1).scaleb(-d)
    a = decimal.Decimal(lo).quantize(e, rounding=decimal.ROUND_FLOOR)
    b = decimal.Decimal(hi).quantize(e, rounding=decimal.ROUND_CEILING)
    return '[%.*f, %.*f]' % (d, a, d, b)


out = []
w = out.append

# ---------------------------------------------------------------- 甲 2 support
w('#### 甲 2　可替换窗与交集（窗数）')
w('')
w('| 模型 | 全部窗 | 本模型可替换窗 | 出处 |')
w('|---|---|---|---|')
for m, key in (('NDPNet', 'NDP'), ('DenseTNT', 'DT'), ('AutoBot', 'AB'), ('Wayformer', 'WF')):
    col = {'NDP': 'id', 'DT': 'id', 'AB': 'window_id', 'WF': 'b7_0'}[key]
    t = ''.join(tag(find(r'REPL %s_k%s\.%s n=' % (key, s, col), 'inv'), 'inv') for s in ('06', '07', '08'))
    f = find(r'REPL %s_k06\.%s n=' % (key, col), 'inv')[1]
    ids = tag(find(r'IDSRC %s_k06 rows=' % key, 'inv'), 'inv')
    w('| %s | 5858 | %s（三颗同一组） | %s%s |' % (m, field(f, 'n'), ids, t))
w('')
pairs = []
for a, b in (('NDPNet', 'DenseTNT'), ('NDPNet', 'AutoBot'), ('NDPNet', 'Wayformer'), ('DenseTNT', 'AutoBot'),
             ('DenseTNT', 'Wayformer'), ('AutoBot', 'Wayformer')):
    f = find(r'A_PAIR %s %s both=' % (a, b))
    pairs.append('%s 与 %s %s %s' % (a, b, field(f[1], 'both'), tag(f)))
f = find(r'A_COMMON n=')
w('两两交集：' + '；'.join(pairs) + '。四模型交集 %s %s。' % (field(f[1], 'n'), tag(f)))
w('')

# ---------------------------------------------------------------- 甲 4
w('#### 甲 4　三种支持上的点值（mm，三颗通过的种子先平均）')
w('')
w('| 模型 | 量 | 全部窗 | 本模型可替换窗 | 四模型共同可替换窗 | 共同支持场景配对带 A95 | 出处 |')
w('|---|---|---|---|---|---|---|')
for m in M3:
    for qn in ('H', 'W4', 'W2', 'W1'):
        f = find(r'A_MEAN %s %s all=' % (m, qn))
        L = f[1]
        w('| %s | %s | %s | %s | %s | %s | %s |' % (m, qn, r(field(L, 'all'), 3), r(field(L, 'own'), 3),
                                                  r(field(L, 'common'), 3), band(field(L, 'common_A95'), 3), tag(f)))
w('')

# ---------------------------------------------------------------- 乙
w('#### 乙　有效菜单大小：覆盖半径（mm，三颗合并，逐窗分布）')
w('')
for m in M3:
    sec = '== merge %s' % m
    fu = find(r'B_UB %s repl pooled k=1 ' % m, start=sec)
    fa = find(r'B_UB %s all pooled k=1 ' % m, start=sec)
    w('**%s。** 可替换窗上全菜单事后上界均值 %s mm，只用替换动作的上界均值 %s mm %s；全部窗上全菜单事后上界均值 %s mm %s。' % (
        m, r(field(fu[1], 'ub_full_mean'), 3), r(field(fu[1], 'ub_R_mean'), 3), tag(fu), r(field(fa[1], 'ub_full_mean'), 3),
        tag(fa)))
    w('')
    w('| 代表数 k | 可替换窗 n | 均值 | q50 | q90 | 全部窗 均值 | q50 | q90 | 代表集上界 ÷ 全菜单上界（可替换窗） | 出处 |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for k in KS:
        a = find(r'B_RAD %s repl pooled k=%d ' % (m, k), start=sec)
        b = find(r'B_RAD %s all pooled k=%d ' % (m, k), start=sec)
        u = find(r'B_UB %s repl pooled k=%d ' % (m, k), start=sec)
        w('| %d | %s | %s | %s | %s | %s | %s | %s | %s | %s%s%s |' % (
            k, field(a[1], 'n'), r(field(a[1], 'mean'), 1), r(field(a[1], 'q50'), 1), r(field(a[1], 'q90'), 1),
            r(field(b[1], 'mean'), 1), r(field(b[1], 'q50'), 1), r(field(b[1], 'q90'), 1), r(field(u[1], 'ratio'), 3),
            tag(a), tag(b), tag(u)))
    w('')
w('**到 1、5、10 mm 所需代表数（可替换窗，三颗合并）。均值与分位只在不超过 256 的窗×颗上算；超过 256 的另列个数。**')
w('')
w('| 模型 | 门槛 mm | 窗×颗 | 不超过 256 | 超过 256 | 均值 | q25 | q50 | q75 | q90 | 出处 |')
w('|---|---|---|---|---|---|---|---|---|---|---|')
for m in M3:
    for t in ('1', '5', '10'):
        f = find(r'B_KNEED %s repl pooled thr=%s ' % (m, t), start='== merge %s' % m)
        L = f[1]
        nn = int(field(L, 'n')) + int(field(L, 'over256'))
        w('| %s | %s | %d | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            m, t, nn, field(L, 'n'), field(L, 'over256'), r(field(L, 'mean'), 1), r(field(L, 'q25'), 1), r(field(L, 'q50'), 1),
            r(field(L, 'q75'), 1), r(field(L, 'q90'), 1), tag(f)))
w('')
w('**零距离步（重复位移）与两项检查。**')
w('')
w('| 模型 | 支持 | 含零距离步的窗×颗 | 零距离步数 | 窗×颗 | 上界不等式违反（全部窗×颗） | 单位比值最大 / 中位（全部窗×颗） | 出处 |')
w('|---|---|---|---|---|---|---|---|')
for m in M3:
    sec = '== merge %s' % m
    c = find(r'B_CHECK %s ' % m, start=sec)
    for sup in ('repl', 'all'):
        f = find(r'B_ZERO %s %s pooled ' % (m, sup), start=sec)
        w('| %s | %s | %s | %s | %s | %s | %s / %s | %s%s |' % (
            m, '可替换窗' if sup == 'repl' else '全部窗', field(f[1], 'windows_with_zero_step'), field(f[1], 'zero_steps'),
            field(f[1], 'of'), field(c[1], 'bound_violations'), r(field(c[1], 'unit_ratio_max'), 6),
            r(field(c[1], 'unit_ratio_q50'), 6), tag(f), tag(c)))
w('')

# ---------------------------------------------------------------- 丙
w('#### 丙　三颗共同最优与分开最优；跨颗搬运（mm）')
w('')
w('| 模型 | 有效窗（其中可替换） | 共同最优均值 | 分开最优均值 | 共同 ÷ 分开 | 共同大于分开的窗 | 照搬比（六对平均） | 位移搬运比 | 路径搬运比 | 出处 |')
w('|---|---|---|---|---|---|---|---|---|---|')
for m in M3:
    sec = '== merge %s' % m
    a = find(r'C_WINDOWS %s ' % m, start=sec)
    b = find(r'C_COMMON %s ' % m, start=sec)
    c = find(r'C_AVG %s ' % m, start=sec)
    w('| %s | %s（%s） | %s | %s | %s | %s | %s | %s | %s | %s%s%s |' % (
        m, field(a[1], 'valid'), field(a[1], 'valid_repl'), r(field(b[1], 'common_mean'), 3),
        r(field(b[1], 'separate_mean'), 3), r(field(b[1], 'ratio'), 3), field(b[1], 'common_gt_separate'),
        r(field(c[1], 'id_ratio_mean'), 3), r(field(c[1], 'dp_ratio_mean'), 3), r(field(c[1], 'pa_ratio_mean'), 3),
        tag(a), tag(b), tag(c)))
w('')
w('| 模型 | 源→目标 | 目标上界均值 | 照搬：增益均值 / 比 | 位移搬运：增益均值 / 比 | 路径搬运：增益均值 / 比 | 出处 |')
w('|---|---|---|---|---|---|---|')
for m in M3:
    for p in ('06->07', '06->08', '07->06', '07->08', '08->06', '08->07'):
        f = find(r'C_PAIR %s %s ' % (m, p), start='== merge %s' % m)
        L = f[1]
        w('| %s | %s | %s | %s / %s | %s / %s | %s / %s | %s |' % (
            m, p.replace('->', '→'), r(field(L, 'H_t_mean'), 3), r(field(L, 'id_mean'), 3), r(field(L, 'id_ratio'), 3),
            r(field(L, 'dp_mean'), 3), r(field(L, 'dp_ratio'), 3), r(field(L, 'pa_mean'), 3), r(field(L, 'pa_ratio'), 3),
            tag(f)))
w('')

# ---------------------------------------------------------------- 丁
w('#### 丁　S 减十条直接校正（mm，全部窗，逐场景先对通过的种子平均；同时 95% 带，最大统计量）')
w('')
w('| 校正 | NDPNet 点值 [带] | AutoBot 点值 [带] | Wayformer 点值 [带] | 出处 |')
w('|---|---|---|---|---|')
for arm in TEN:
    cells, tags = [], ''
    for m in M3:
        f = find(r'D_COL %s S-%s point=' % (m, re.escape(arm)))
        cells.append('%s %s' % (r(field(f[1], 'point'), 3), band(field(f[1], 'sim95'), 3)))
        tags += tag(f)
    w('| S − %s | %s | %s | %s | %s |' % (arm, cells[0], cells[1], cells[2], tags))
cells, tags = [], ''
for m in M3:
    f = find(r'D_MIN %s arm=' % m)
    cells.append('%s（%s）%s' % (r(field(f[1], 'point'), 3), field(f[1], 'arm'), band(field(f[1], 'A95_of_min'), 3)))
    tags += tag(f)
w('| 十列中最小的差 [A95] | %s | %s | %s | %s |' % (cells[0], cells[1], cells[2], tags))
w('')

# ---------------------------------------------------------------- 戊
w('#### 戊　NDPNet：按 |N6 有符号投影| 五等分（有值窗，三颗平均，点值）')
w('')
w('| 档 | 每颗窗数 | W2 档内均值 mm | 对 W2 全部窗均值的加权贡献 mm | N6 出手率 | S 出手率 | 出处 |')
w('|---|---|---|---|---|---|---|')
for q in range(1, 6):
    f = find(r'E_MEAN NDPNet q%d ' % q)
    L = f[1]
    w('| q%d | %s | %s | %s | %s | %s | %s |' % (q, r(field(L, 'n'), 0), r(field(L, 'W2_mean'), 3),
                                               r(field(L, 'W2_contrib'), 3), r(field(L, 'N6_rate'), 3),
                                               r(field(L, 'S_rate'), 3), tag(f)))
w('')
chk = []
for s in ('20261006', '20261007', '20261008'):
    f = find(r'E_CHECK NDPNet %s ' % s)
    chk.append('%s 有值窗 %s、支持外 %s、五档加支持外等于 W2 均值 %s %s' % (
        s[-2:], field(f[1], 'valued'), field(f[1], 'off_support'), field(f[1], 'contributions_sum_to_W2_mean'), tag(f)))
w('逐颗核对：' + '；'.join(chk) + '。')
w('')

md = '\n'.join(out) + '\n'
cl = '\n'.join(CLAIMS) + '\n'
assert '\r' not in md
for p, b in ((STEM.with_name(STEM.name + '.md'), md), (STEM.with_name(STEM.name + '_CLAIMS.txt'), cl)):
    with open(p, 'xb') as f:
        f.write(b.encode('utf-8'))
    print('WROTE', p.name, len(b.encode('utf-8')), hashlib.sha256(p.read_bytes()).hexdigest())
print('CLAIMS', len(CLAIMS), 'from C%03d to C%03d' % (int(sys.argv[4]), NEXT[0] - 1))
