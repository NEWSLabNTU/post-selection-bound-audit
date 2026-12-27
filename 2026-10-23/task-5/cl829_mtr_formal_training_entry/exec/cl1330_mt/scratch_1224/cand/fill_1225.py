"""Fills body_1225.md. Usage: fill_1225.py <parts.md> <new body>. parts.md holds blocks that begin with a line @@NAME; SEC2, FILES, TIELINES, NB and TABLE come from files."""
import re
import sys
from hashlib import sha256
from pathlib import Path
N = Path(__file__).resolve().parent
M = N.parents[1]
V = M / 'first_read_s_donor'
H = lambda p: sha256(p.read_bytes()).hexdigest()
t = (N / 'body_1225.md').read_text('utf-8')
parts = dict(re.findall(r'^@@(\w+)\n(.*?)(?=^@@|\Z)', Path(sys.argv[1]).read_text('utf-8'), re.S | re.M))
what = {'staged_r11.py': '把这一列放进 `F_statistics`；记录头加一句说明它怎么数', 'check_records42.py': '验收多认这一列：在不在、长度、数值、和 S_donor 的作用标记一不一致；缺了或坏了点名。原有的检查动了两处：S_donor 从“收益与 C-eval 逐位相同却说出了手”那一条里拿出来，新的逐窗比对已经盖住它；数组不合时，拒绝的话里多写出是哪几个',
        'SHAPES42.txt': '登记的形状里，`F_statistics` 的数组从 15 个变 16 个，说明文字同上'}
rows = []
for f, w in what.items():
    a, b = H(M / 'first_read_final/code' / f), H(V / 'code' / f)
    assert a != b
    rows.append('|`%s`|`%s` {{S first_read_final/code/%s}}|`%s` {{S first_read_s_donor/code/%s}}|%s|' % (f, a, f, b, f, w))
parts['FILES'] = '\n'.join(rows)
table = (N.parent / 'stops/short_page.md').read_text('utf-8').strip()
parts['SEC2'] = (N / 'sec2_r2.md').read_text('utf-8').strip()
parts['TABLE'] = parts['LEGEND'].strip() + '\n\n' + table
del parts['LEGEND']
need = [x for x in table.splitlines() if '**不依赖' in x]
joint = [x for x in need if '主表没写' in x]
parts['NB'] = str(len(need) - len(joint))
assert len(joint) == 3 and table.count('只有 W3 和 B_minus_W3 两列靠它') == 2
ties = re.search(r'^lines (\d+)', (V / 'records/stops47/TIE_WORDS.txt').read_text('utf-8'), re.M)
parts['TIELINES'] = ties[1]
for k in ('SEC2', *[k for k in parts if k != 'SEC2']):
    n = t.count('@@' + k + '@@')
    assert n == (2 if k in ('RAN', 'NB') else 1), (k, n)
    t = t.replace('@@' + k + '@@', parts[k].strip('\n'))
print('open', re.findall(r'@@\w+@@', t), '| not needed, per seed', parts['NB'])
Path(sys.argv[2]).write_text(t, 'utf-8', newline='\n')
