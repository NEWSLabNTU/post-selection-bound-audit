from pathlib import Path
p = Path(__file__).parent / 'make39h.py'
t = p.read_text('utf-8')
a = "M.sub(s, \"ROWS = [1.] * d.n\\n\", \"\")\n"
assert t.count(a) == 1
p.write_text(t.replace(a, a + "M.sub(s, \"    f = out / name\\n\", \"    f = out / name.replace(':', '')\\n\")\n"), 'utf-8')
