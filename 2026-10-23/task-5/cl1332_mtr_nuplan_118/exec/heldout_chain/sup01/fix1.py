from pathlib import Path
p = Path(__file__).with_name('make_sup.py')
t = p.read_text(encoding='utf-8')
a = "middle = '''packages, body = {}, {}\n"
assert t.count(a) == 1
t = t.replace(a, "handoff = next(x for x in src.splitlines(True) if x.startswith('HANDOFF = '))\nmiddle = handoff + '''packages, body = {}, {}\n")
p.write_bytes(t.encode('utf-8'))
