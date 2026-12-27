"""Fills the parts of body_s_donor.md that come from files. Usage: fill_sd.py <parts.md> <new body>. parts.md holds blocks that begin with a line @@NAME."""
import re
import sys
from hashlib import sha256
from pathlib import Path
N = Path(__file__).resolve().parent
M = N.parents[1]
H = lambda p: sha256(p.read_bytes()).hexdigest()
t = (N / 'body_s_donor.md').read_text('utf-8')
parts = dict(re.findall(r'^@@(\w+)\n(.*?)(?=^@@|\Z)', Path(sys.argv[1]).read_text('utf-8'), re.S | re.M))
what = {'staged_r11.py': '把这一列放进 `F_statistics`；记录头加一句说明它怎么数', 'check_records42.py': '验收多认这一列：在不在、长度、数值、和 S_donor 的作用标记一不一致；缺了或坏了点名',
        'SHAPES42.txt': '登记的形状里，`F_statistics` 的数组从 15 个变 16 个，说明文字同上'}
rows = []
for f, w in what.items():
    a, b = H(M / 'first_read_final/code' / f), H(M / 'first_read_s_donor/code' / f)
    assert a != b
    rows.append('|`%s`|`%s` {{S first_read_final/code/%s}}|`%s` {{S first_read_s_donor/code/%s}}|%s|' % (f, a, f, b, f, w))
parts['FILES'] = '\n'.join(rows)
for k, v in parts.items():
    assert t.count('@@' + k + '@@') == 1, k
    t = t.replace('@@' + k + '@@', v.strip('\n'))
left = re.findall('@@\w+@@', t)
print('open', left)
Path(sys.argv[2]).write_text(t, 'utf-8', newline='\n')
