from pathlib import Path
p = Path(__file__).with_name('estimate.py'); t = p.read_bytes().decode()
for a, b in (("for case, r in (('fast', lo), ('slow', hi)):\n    t = s243; g = 1.5\n", "for g, case, r in ((1.5, 'fast', lo), (1.5, 'slow', hi), (1.0, 'fast', lo), (1.0, 'slow', hi)):\n    t = s243\n"), ("SHARED_BY_SPEED gain 1.5 assumed | ", "SHARED_BY_SPEED gain {g} assumed | ")):
    assert t.count(a) == 1; t = t.replace(a, b)
compile(t, 'e', 'exec'); p.write_bytes(t.encode())
