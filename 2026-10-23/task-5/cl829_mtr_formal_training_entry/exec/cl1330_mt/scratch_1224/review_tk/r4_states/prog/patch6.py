from pathlib import Path
p = Path(__file__).with_name('live.py')
t = p.read_text(encoding='utf-8')
a = "            f = h.get('fault') or {}\n"
assert t.count(a) == 1
p.write_text(t.replace(a, "            f = h.get('fault') or {}\n            f = f if isinstance(f, dict) else dict(kind=f)\n"), encoding='utf-8', newline='\n')
