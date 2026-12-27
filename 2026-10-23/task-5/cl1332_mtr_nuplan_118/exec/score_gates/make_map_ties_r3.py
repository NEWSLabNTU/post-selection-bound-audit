from pathlib import Path
H = Path(__file__).resolve().parent
s = (H / 'map_ties_r2.py').read_text(encoding='utf-8')
a = "np.hypot(*np.array([[30, 1.0], [30, 2], [5, 30], [70, 5]]).T)"
assert s.count(a) == 1
s = s.replace(a, "np.hypot(*np.array([[30, 1.0], [30, 2], [5, 0], [70, 0]]).T)")      # ascending from (30, 0), not from the origin
(H / 'map_ties_r3.py').open('x', encoding='utf-8', newline='\n').write(s)
t = (H / 'make_map_ties_start_r2.py').read_text(encoding='utf-8')
for a, b in (("text('map_ties_r2.py')", "text('map_ties_r3.py')"), ('W=$G/map_ties_r2', 'W=$G/map_ties_r3'), ('START_MAP_TIES_r2.sh', 'START_MAP_TIES_r3.sh'), ("print(d(body), 'map_ties_r2.py')", "print(d(body), 'map_ties_r3.py')")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
(H / 'make_map_ties_start_r3.py').open('x', encoding='utf-8', newline='\n').write(t)
