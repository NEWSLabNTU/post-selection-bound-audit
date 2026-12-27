from pathlib import Path
p = Path('make_fill.py'); s = p.read_text(encoding='utf-8')
a = "'|三颗盲拟合|三颗都成功，各 %s 到 %s [C51]|' % (mins(min(fit)), mins(max(fit)))"
assert s.count(a) == 1
p.write_bytes(s.replace(a, "'|三颗盲拟合|三颗都成功，各 %d 到 %d 分钟 [C51]|' % (round(min(fit) / 60), round(max(fit) / 60))").encode('utf-8'))
