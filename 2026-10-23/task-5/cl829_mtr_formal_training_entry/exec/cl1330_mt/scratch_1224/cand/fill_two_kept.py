"""Body of the delivery of 12-25 afternoon. Usage: fill_two_kept.py <body with marks> <folder with sec_*.md> <programs table> <out>"""
import re
import sys
from pathlib import Path
body, sec, prog, out = map(Path, sys.argv[1:5])
WHAT = {'kept43.py': '新增：拟合时留下菜单和误差的引用，主结果封存以后算 `F_gain`、`F_pick`',
        'staged_r11.py': '主结果封存以后写那两份；合并时补充表各项算不出，主表照写',
        'store41.py': '认这两份记录的名字', 'SHAPES42.txt': '加这两份记录的形状',
        'check_records42.py': '验收这两份；缺了或不对只点名，不拒',
        'joint41.py': '补充表算不成时，回执里写断在哪个文件、哪一行',
        'seed41.py': '整段重算以后，只有不进表的三份不同时照样算数（见下）'}
rows = []
for line in prog.read_text('utf-8').splitlines():
    p = [x.strip() for x in line.split('|')]
    if len(p) == 4 and p[3] == 'CHANGED':
        rows.append((p[0], p[1], p[2]))
import hashlib
new = Path('first_read_two_kept/code/kept43.py')
rows.append(('kept43.py', '无', hashlib.sha256(new.read_bytes()).hexdigest()))
assert {r[0] for r in rows} == set(WHAT), rows
table = '\n'.join('|`%s`|%s|%s {{S first_read_two_kept/code/%s}}|%s|' % (a, b[:16] + ('…' if len(b) == 64 else ''), c, a, WHAT[a]) for a, b, c in sorted(rows, key=lambda r: r[0].lower()))
t = body.read_text('utf-8')
for m in re.findall(r'@@([A-Z]+)@@', t):
    f = sec / ('sec_%s.md' % m.lower())
    if f.exists():
        t = t.replace('@@%s@@' % m, f.read_text('utf-8').strip())
t = t.replace('@@ROWS@@', table)
out.write_text(t, 'utf-8', newline='\n')
print('left open', re.findall(r'@@[A-Z]+@@', t), 'length', len(t))
