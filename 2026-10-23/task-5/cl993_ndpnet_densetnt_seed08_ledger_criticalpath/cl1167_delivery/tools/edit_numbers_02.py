from pathlib import Path
p = Path(__file__).resolve().parent / 'numbers.py'; t = p.read_text(encoding='utf-8')
a = "seconds_118 {(T(re.findall(r'^(2026-12-14T11:2\\S+)$', txt(R / 'cl1148_dry_02'), re.M)[1]) - T(re.findall(r'^(2026-12-14T11:2\\S+)$', txt(R / 'cl1148_dry_02'), re.M)[0])).total_seconds():.0f} "
assert t.count(a) == 1; t = t.replace(a, 'seconds_118 {secs} ')
b = "s = lambda k: sum(x[k] for x in d)\n"; assert t.count(b) == 1
t = t.replace(b, b + "two = re.findall(r'^(2026-12-14T11:2\\S+)$', txt(R / 'cl1148_dry_02'), re.M); assert len(two) == 2; secs = f'{(T(two[1]) - T(two[0])).total_seconds():.0f}'\n")
p.write_bytes(t.encode())
