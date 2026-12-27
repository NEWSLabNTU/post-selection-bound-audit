import sys
from pathlib import Path
def sub(p, pairs):
    t = Path(p).read_text('utf-8')
    for a, b in pairs:
        n = t.count(a); print('observed', n, 'expected 1 |', a[:60])
        if n != 1: sys.exit(1)
        t = t.replace(a, b)
    Path(p).write_text(t, 'utf-8', newline='\n')
sub('walk_body_1.md', [("| 拟合结果 | 两套对不上；**打开后** | **等于丢 06**：", "| 拟合结果 | 两套对不上；拟合时进程内存超过 12 GB 会自己停 {{L fit29/cl298_core.py | if g is not None and g > RSS_LIMIT_GB:}}（实测最多 5.8 GB）；**打开后** | 两套对不上**等于丢 06**：")])
sub('walk_body_2.md', [("一套实测 5.3 到 5.8 GB，两套没有量过 | 内存不够被系统结束：F_product 没封就花掉 |", "一套实测 5.3 到 5.8 GB，两套没有量过，而拟合自己有 12 GB 的上限 | 超过上限：再停一次，F 若已封存，可以不带 C 放行；被系统结束而 `F_product` 没封：花掉 |")])
