"""Takes out the discarded alternatives ('X if False else Y' keeps Y) from make_delivery.py and refers to the 243 plan in the template."""
import re
from pathlib import Path
H = Path(__file__).resolve().parents[1]; p = H / 'make_delivery.py'; t = p.read_text(encoding='utf-8'); o = []
for x in t.split('\n'):
    while ' if False else ' in x:
        i = x.index(' if False else '); j = x.rindex("out('C", 0, i); x = x[:j] + x[i + len(' if False else '):]
    o.append(x)
p.write_bytes('\n'.join(o).encode()); q = H / 'template.md'; b = q.read_text(encoding='utf-8'); a = '- **06、07 的权重**从 118 经电脑传到 243'; assert b.count(a) == 1
q.write_bytes(b.replace(a, '- 验收计划和全部摘要在起跑前记下 [C63][C64]。\n' + a).encode())
