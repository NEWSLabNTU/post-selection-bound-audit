# -*- coding: utf-8 -*-
"""PC, research 11. Second version of the total report's template and builder: long tables go to appendices; the first versions stay.
usage: python -I -B make_v2.py <folder status/total>"""
import sys
from pathlib import Path
D = Path(sys.argv[1])
def sub(t, pairs):
    for a, b in pairs: assert t.count(a) == 1, (t.count(a), a); t = t.replace(a, b)
    return t
t = (D / 'TEMPLATE_01.md').read_text('utf-8')
t = sub(t, [
 ('被取代的旧件列在附录庚，原文件不动。', '被取代的旧件列在附录壬，原文件不动。'),
 ('@@DRAFT3 ### 发号前的分段对照', '@@STAGES'),
 ('@@DRAFT3 ## 一、HP07-a05（AutoBot 多目标留出）', '@@A05'),
 ('前 4 个窗的明细在附录丙。', '前 4 个窗的明细在附录丁。'),
 ('### 6.1 复放：散开是自己散开\n', '### 6.1 复放：散开是自己散开\n\n逐遍的数在附录丙。\n'),
 ('@@DRAFT3_READ\n', '''- **几乎并列的分数换了先后。** N1 08 有 12 行、N2 06 有 10 行首选不同。换掉的两个候选分数最多差 2 个单位（1 个单位是 2^-24），同一模态在两边平均最多差 1.2 微米，轨迹本身没有动。[@d.C39]
- **但换掉的两条轨迹可以相距很远。** N2 06 那 10 行从不到 1 毫米到 25.5 厘米，N1 08 那 12 行是 1.95 毫米。[@d.C39]
- **300 个邻居的上限解释不了。** 第 17 片异常窗没有碰到上限；N2 06 其余 10 个窗里碰到的有 3 个。[@d.C40]
- 逐行的分数、分位数和另外几项在附录戊。
'''),
 ('全部表在附录丁。', '全部表在附录己。'),
 ('## 附录乙　243 复放明细', '## 附录乙　HP07-a05 上界明细\n\n单位毫米，向上取到小数第五位。各记号的意思见第三节。\n\n@@A05_TABLE\n\n## 附录丙　243 复放明细'),
 ('## 附录丙　243 前 4 个窗的严格鉴别明细', '## 附录丁　243 前 4 个窗的严格鉴别明细'),
 ('## 附录丁　243 读表明细', '## 附录戊　首选不同的行与分数差\n\n@@DRAFT3_READ\n\n## 附录己　243 读表明细'),
 ('## 附录戊　243 的做法与核对', '## 附录庚　243 的做法与核对'),
 ('## 附录己　MTR', '## 附录辛　MTR'),
 ('## 附录庚　被本件取代的旧件', '## 附录壬　被本件取代的旧件')])
t = t.rstrip('\n') + '\n\nSUPERSEDED-OK OWNER_RULING_HP07_A05_SUMMARY_20261220.txt 两份裁定都有效，后一份补充前一份，不取代它。\n'
(D / 'TEMPLATE_02.md').open('x', encoding='utf-8', newline='\n').write(t)
b = (D / 'build_total_01.py').read_text('utf-8')
b = sub(b, [
 ("（见 6.3 第 5 项）", "（见附录戊第 5 项）"),
 ("def replay_tables():", '''def stages():
    return sub(J(trim(section('d', '### 发号前的分段对照'))), [('**先更正上一件两处错误。**', '**先更正 12 月 19 日 14:43 那件的两处错误。**'), ('二，上一件说', '二，那件说')])
HA = '## 一、HP07-a05（AutoBot 多目标留出）'
def a05():
    a = section('d', HA); i = next(i for i, x in enumerate(a) if x.startswith('单位毫米，向上取到')); j = next(i for i, x in enumerate(a) if x.startswith('**不能怎么用'))
    return sub(J(trim(a[:i] + ['18 行明细在附录乙。', ''] + a[j:])), [('O 到 U 因此与 H 到 U 逐个相同，下表不重列。', 'O 到 U 因此与 H 到 U 逐个相同，不另列。')])
def a05_table():
    a = section('d', HA); t = [x for x in a if x.startswith('|')]; assert len(t) == 20; return J(t)
def replay_tables():'''),
 ("MACRO = {", "MACRO = {'STAGES': stages, 'A05': a05, 'A05_TABLE': a05_table, ")])
(D / 'build_total_02.py').open('x', encoding='utf-8', newline='\n').write(b)
print('OK')
