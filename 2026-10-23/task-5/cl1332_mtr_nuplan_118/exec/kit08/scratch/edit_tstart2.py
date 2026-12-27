from pathlib import Path
p = Path('test_start_s08_r2.py'); s = p.read_text(encoding='utf-8')
for a, b in (("        (R / f).parent.mkdir(parents=True, exist_ok=True)\n        (R / f).write_bytes(b'x')\n", "        (R / 'prod_r1' / f).parent.mkdir(parents=True, exist_ok=True)\n        (R / 'prod_r1' / f).write_bytes(b'x')\n"),
             ("    head = head.replace(LAB, posix(R) + '/lab')", "    head = head.replace('test -f ' + RE, 'test -f ' + posix(R)).replace(LAB, posix(R) + '/lab')")):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
p.write_bytes(s.encode('utf-8'))
