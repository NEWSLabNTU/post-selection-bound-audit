# -*- coding: utf-8 -*-
"""PC, research 11. Round draft, third version: fills section one (HP07-a05 closure and the joint summary's bounds). The second draft stays as it is.
usage: python -I -B fill6_01.py <T5>"""
import hashlib, sys
from pathlib import Path

T5 = Path(sys.argv[1]); S = T5 / 'cl1329_keyan11/status'
a = (S / 'DRAFT_ROUND_20261220_02.md').read_bytes()
assert hashlib.sha256(a).hexdigest() == 'be30543fb815fabe32a70ed0ad3306e97caa3f25354ea029e4d22c84799143e2'
t = a.decode('utf-8')
tab = (T5 / 'cl1329_keyan11/hp07/a05/BOUNDS_HP07_A05_20261220.md').read_text(encoding='utf-8').splitlines()
keep = [x for x in tab if x.startswith(('| H 到 U', '| Fo 到 Fu', '| Fu 到 U'))]
assert len(keep) == 18
zero = [x for x in tab if x.startswith(('| H 到 O', '| H 到 Fo'))]
assert len(zero) == 12 and all(x.endswith('| 0 | 0 | 0 | 0 |') for x in zero)
assert [x.split('|', 2)[2] for x in tab if x.startswith('| H 到 U')] == [x.split('|', 2)[2] for x in tab if x.startswith('| O 到 U')]
table = '\n'.join(['| 比较 | 基准 | k | 06 | 07 | 08 | 三颗平均 |', '|---|---|---:|---:|---:|---:|---:|'] + [x.rstrip() + ' [C64]' for x in keep])
one = f'''**三颗都算完，对账通过，状态 `CLOSED_OK`。** 12 月 19 日 15:49 开始，20 日 10:02 结束，共 18 小时 13 分。三颗分别是 3,149,877、3,146,892、3,149,664 条，正常退出，没有停止记号。没有评分，没有动 Q6，没有读标签。[C56][C57][C58]

### 联合汇总：无标签的同真值点值上界

你批准打开一次父端收口时写的联合汇总，取全部六组。10:40 只读打开了一次，取了 144 个数，原件没有动，访问账已记。[C60][C61][C63][C65]

**这些数是什么。** 读数指多目标选择 S_k（k 为 2、3、5）减去基准（N6 或 S）的点值。上界说的是：真值相同，把预测从一个版本换成另一个版本，这个读数最多能差多少。算它只用两个版本的预测轨迹，不用标签。[C62]

- H 是历史留存的结果，O 是按原摆放重算并重选，U 是统一摆放、全菜单重选；Fo、Fu 是固定历史选择、分别用 O、U 的数值。[C62]
- **H 到 O、H 到 Fo 的上界全部是 0。** 同一真值下，按原摆放重算，这些读数与历史结果一点都不会差。O 到 U 因此与 H 到 U 逐个相同，下表不重列。[C64]
- **总变动（H 到 U）的上界，三颗里最大是 0.02197 毫米**，在 08、k 为 5、基准 S。三颗平均最大 0.01418 毫米。[C64]

单位毫米，向上取到小数第五位：

{table}

**不能怎么用：** [C61]

- 这是上界，不是实际差。
- 分段的上界不能相加当作总数。
- 它们不能证明收益、区间或判读不变。
- 它管的是存下来的坐标算出的精确距离，不含别的评分程序自己的舍入。[C62]

**没有取到的：** 各类计数、最大差、张量布局和索引摘要。它们只写在三份逐颗私有汇总里，照你的条件没有打开。我先前说它们也在联合汇总里，说错了；上界的个数也说少了，是六组各 24 个。[C60][C62]

### 为什么有 a05，怎么做的
'''
assert t.count('{{A05}}\n\n') == 1
t = t.replace('{{A05}}\n\n', one + '\n')
CL = [('C56', 'cl131_post_seed2_tools/phase_b/ssh_log/10053_10.4.42.241/stdout.txt'), ('C57', 'cl131_post_seed2_tools/phase_b/ssh_log/10054_10.4.42.241/stdout.txt'),
      ('C58', 'cl131_post_seed2_tools/phase_b/ssh_log/9907_10.4.42.241/stdout.txt'), ('C60', 'cl1329_keyan11/OWNER_RULING_HP07_A05_SUMMARY_20261220.txt'),
      ('C61', 'cl1329_keyan11/OWNER_RULING_HP07_A05_SUMMARY_20261220_02.txt'), ('C62', 'cl1329_keyan11/hp07/a05/FIELDS_HP07_A05_JOINT_SUMMARY_20261220.txt'),
      ('C63', 'cl1329_keyan11/hp07/a05/ACCESS_LEDGER_HP07_A05_JOINT_SUMMARY.txt'), ('C64', 'cl1329_keyan11/hp07/a05/BOUNDS_HP07_A05_20261220.md'),
      ('C65', 'cl131_post_seed2_tools/phase_b/ssh_log/10072_10.4.42.241/stdout.txt')]
assert not any(f'\n{c} |' in t for c, _ in CL) and t.endswith('```\n')
t = t[:-4] + '\n'.join(f"{c} | sha | T5\\{p.replace('/', chr(92))} | {hashlib.sha256((T5 / p).read_bytes()).hexdigest()}" for c, p in CL) + '\n```\n'
out = S / 'DRAFT_ROUND_20261220_03.md'
out.open('x', encoding='utf-8', newline='\n').write(t)
print('WROTE', out.name, hashlib.sha256(out.read_bytes()).hexdigest())
print(t[t.index('## 一、'):t.index('## 二、')])
