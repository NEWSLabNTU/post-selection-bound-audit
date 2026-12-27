"""Fill the delivery. Usage (from cl1330_mt): fill_r5.py <programs table> <values.txt: NAME=text per line> <out>"""
import hashlib
import re
import sys
from pathlib import Path
D = Path('scratch_1224/cand/r6')
prog, vals, out = map(Path, sys.argv[1:4])
WHAT = {'kept43.py': '新增：拟合时留下菜单和误差的引用，主结果封存以后算 `F_gain`、`F_pick`',
        'staged_r11.py': '主结果封存以后写那两份；合并时补充表算不出，主表照写',
        'store41.py': '认这两份记录的名字', 'SHAPES42.txt': '加这两份记录的形状',
        'check_records42.py': '验收这两份；缺了或不对只点名，不拒',
        'joint41.py': '补充表算不成时，回执里写断在哪个文件、哪一行',
        'seed41.py': '判断时当这两份不在；停下来问人时写明放行的是哪一份 F（见下）'}
OLD24 = {'staged_r11.py': 'cc565c1d', 'check_records42.py': '1dd0ed89', 'SHAPES42.txt': 'c361bd2b'}
rows = [tuple(x.strip() for x in w.split('|')[:3]) for w in prog.read_text('utf-8').splitlines() if w.endswith('| CHANGED')]
rows.append(('kept43.py', '无', hashlib.sha256(Path('first_read_two_kept/code/kept43.py').read_bytes()).hexdigest()))
assert {r[0] for r in rows} == set(WHAT), rows
table = '\n'.join('|`%s`|%s|%s {{S first_read_two_kept/code/%s}}|%s|' % (a, b[:8] + ('…' if len(b) == 64 else ''), c, a, WHAT[a]) for a, b, c in sorted(rows, key=lambda r: r[0].lower()))
t = (D / 'body.md').read_text('utf-8')
for m in re.findall(r'@@([A-Z]+)@@', t):
    f = D / ('sec_%s.md' % m.lower())
    if f.exists():
        t = t.replace('@@%s@@' % m, f.read_text('utf-8').strip())
t = t.replace('@@ROWS@@', table)
v = dict(w.split('=', 1) for w in vals.read_text('utf-8').splitlines() if w.strip())
for k, x in v.items():
    n = t.count('@%s@' % k)
    if not n:
        sys.exit('no place for ' + k)
    t = t.replace('@%s@' % k, x.replace('\\n', '\n'))
out.write_text(t, 'utf-8', newline='\n')
print('left open', re.findall(r'@+[A-Z0-9]+@+', t), 'length', len(t))
