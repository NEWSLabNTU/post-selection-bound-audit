"""Write the table-2 section and its claims from the 241 output of t2_01.py (research 11, 2026-12-25).
Reads only l241/t2_01_call01.txt.  Writes deliv/t2_section_01.md, deliv/t2_claims_01.txt and prints derived shares.
Every printed number is copied from an output line, whose line number goes into a claim.  Arm names keep their text in
the output file; in Markdown the '|' of an arm name is written as '(F0)' so that it does not split a table cell, and
claims quote the part of the line after the last '|'.  New files only.  usage: python -I -B t2_md_01.py <first claim no>"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / 'l241' / 't2_01_call01.txt'
REL = r'T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt'
CELLS = (('NDP', 'NDPNet'), ('AB', 'AutoBot'), ('WF', 'Wayformer'))
SEEDS = ('20261006', '20261007', '20261008')
QTY = ('B', 'W3', 'W4', 'N6_S0', 'W2', 'W1', 'S_S0', 'B_minus_W3', 'C|F0', 'CG|F0', 'Sdonor|F0', 'N1|F0', 'N2|F0',
       'N3|F0', 'N4|F0', 'N5|F0', 'N6-1se', 'M1', 'M2', 'H')
lines = SRC.read_text(encoding='utf-8').splitlines()
cid = [int(sys.argv[1])]
claims = []


def claim_line(i):
    txt = lines[i].split('|')[-1] if '|' in lines[i] else lines[i]
    assert '"' not in txt and txt.strip()
    c = 'C%d' % cid[0]
    cid[0] += 1
    claims.append('%s | line | %s | %d | contains "%s"' % (c, REL, i + 1, txt))
    return c


def claim_output(rx, n):
    assert '|' not in rx
    c = 'C%d' % cid[0]
    cid[0] += 1
    claims.append('%s | output | %s | regex %s | exactly %d' % (c, REL, rx, n))
    return c


def find(prefix):
    hits = [i for i, x in enumerate(lines) if x.startswith(prefix)]
    assert len(hits) == 1, (prefix, len(hits))
    return hits[0]


def f4(x):
    return 'NA' if x == 'NA' else '%.4f' % float(x)


def name(q):
    return q.replace('|F0', '(F0)')


out = []
facts = []
# ------------------------------------------------------------------ supports
out.append('**支持。** 每格三颗都过门，三颗的可替换窗是同一组：')
out.append('')
out.append('| 格 | 每颗窗数 | 可替换窗 | 不可替换窗 | 三颗通过 | 三颗可替换窗相同 | 出处 |')
out.append('|---|---|---|---|---|---|---|')
share = {}
for k, nm in CELLS:
    cs = [claim_line(find('CELL %s SEED %s ' % (k, s))) for s in SEEDS]
    v = lines[find('CELL %s SEED %s ' % (k, SEEDS[0]))].split()
    n, r = int(v[7]), int(v[9])
    share[k] = (n, r)
    p = claim_line(find('PASSING %s ' % k))
    j = claim_line(find('JOINT_SUPPORT %s ' % k))
    out.append('| %s | %d | %d | %d | 是 | 是 | [%s][%s] |' % (nm, n, r, n - r, ']['.join(cs + [p]), j))
    facts.append('SHARE %s repl %d n %d ratio %.6f' % (k, r, n, r / n))
out.append('')
# ------------------------------------------------------------------ group 1
out.append('**第 1 组：不可替换窗上相对校准的增量不为零的窗数。**')
out.append('')
out.append('| 格 | 查了哪些 | 行数 | 不为零的行 | 注入一个非零后 | 出处 |')
out.append('|---|---|---|---|---|---|')
what = {'NDP': '三颗 × 两个视图（F0-29、F0-36-weight6）× 13 条臂，加事后上界',
        'AB': '三颗 × 13 条臂，用总量减校准算一遍、用存档的增量列再查一遍，加事后上界',
        'WF': '三颗 × 13 条臂（记录里一套臂，本程序把视图记作 F0），加事后上界'}
for k, nm in CELLS:
    rows = [x for x in lines if x.startswith('G1 %s ' % k)]
    a = claim_output('^G1 %s ' % k, len(rows))
    b = claim_output('^G1 %s .* [1-9][0-9]*$' % k, 0)
    m = claim_line(find('MUTANT1 %s ' % k))
    out.append('| %s | %s | %d | 0 | 报出 1（DETECTED） | [%s][%s][%s] |' % (nm, what[k], len(rows), a, b, m))
    facts.append('G1 %s rows %d' % (k, len(rows)))
out.append('')
# ------------------------------------------------------------------ group 2
out.append('**第 2 组：三颗合并（每窗先对三颗取平均，再对窗取平均），全部窗均值与可替换窗条件均值并列，单位 mm，事后描述。**'
           '主表八行是相对原生的量；十一条臂是“臂减校准”；事后上界相对原生、不经校准。')
out.append('')
out.append('| 量 | NDPNet 全部窗 | NDPNet 可替换窗 | AutoBot 全部窗 | AutoBot 可替换窗 | Wayformer 全部窗 | Wayformer 可替换窗 | 出处 |')
out.append('|---|---|---|---|---|---|---|---|')
for q in QTY:
    key = q if q in ('B', 'W3', 'W4', 'N6_S0', 'W2', 'W1', 'S_S0', 'B_minus_W3', 'H') else q + ' minus C_eval'
    cells, cs = [], []
    for k, _ in CELLS:
        i = find('G2 %s joint %s all ' % (k, key))
        v = lines[i].split()
        cells += [f4(v[-3]), f4(v[-1])]
        cs.append(claim_line(i))
    lab = name(q) if q in QTY[:8] or q == 'H' else name(q) + ' − 校准'
    lab = {'H': '事后上界 H'}.get(q, lab)
    out.append('| %s | %s | [%s] |' % (lab, ' | '.join(cells), ']['.join(cs)))
out.append('')
# ------------------------------------------------------------------ group 3
out.append('**第 3 组：出手率，三种分母。** “全部窗”分母是 5,858；“可替换窗”分母是上表的可替换窗数；'
           '“决策分数有限的窗”分母见末两栏。')
out.append('')
out.append('| 格 | 颗 | 臂 | 出手数的性质 | 出手数 | 全部窗 | 可替换窗 | 决策分数有限的窗 | 有限窗数 | 可替换窗外出手 | 出处 |')
out.append('|---|---|---|---|---|---|---|---|---|---|---|')
kind_cn = {'exact': '逐窗精确', 'aggregate': '汇总计数', 'lower_bound': '下界'}
for k, nm in CELLS:
    for s in SEEDS + ('joint',):
        for arm in ('S', 'N6'):
            i = find('G3 %s %s %s ' % (k, s, arm))
            v = lines[i].split()
            d = dict(zip(v[4::2], v[5::2]))
            out.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | [%s] |' % (
                nm, s[-2:] if s != 'joint' else '合并', arm, kind_cn[v[5]], d.get('acted', '—'),
                f4(d['all']), f4(d['repl']), f4(d['finite']), d.get('nfinite', '—'),
                d.get('acted_outside_repl', '—'), claim_line(i)))
out.append('')
ms = [claim_line(find('MUTANT2 %s ' % k)) for k, _ in CELLS]
out.append('把可替换窗分母换成全部窗，三格的两个数都不同（DIFF）[%s]。' % ']['.join(ms))
(HERE / 'deliv').mkdir(exist_ok=True)
with open(HERE / 'deliv' / 't2_section_01.md', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
with open(HERE / 'deliv' / 't2_claims_01.txt', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(claims) + '\n')
for x in facts:
    print(x)
print('CLAIMS %d next C%d' % (len(claims), cid[0]))
