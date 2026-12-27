from pathlib import Path
s = Path('check_n6_pc_r2.py').read_text(encoding='utf-8')
a = "city=('boston', 'las_vegas', 'pittsburgh', 'singapore')[i % 24 % 4], vehicle_day='d%02d' % (i % 24), vehicle='v%d' % (i % 24 % 7), date='2021-01-%02d' % (1 + i % 24 // 2), recording='r%02d_%d' % (i % 24, i // 24 % 2)"
b = "city=day.CITIES[i % 25 % 5], vehicle_day='d%02d' % (i % 25), vehicle='v%d' % (i % 25 % 7), date='2021-01-%02d' % (1 + i % 25 // 2), recording='r%02d_%d' % (i % 25, i // 25 % 2)"
assert s.count(a) == 1
Path('check_n6_pc_r3.py').write_text(s.replace(a, b), encoding='utf-8')
