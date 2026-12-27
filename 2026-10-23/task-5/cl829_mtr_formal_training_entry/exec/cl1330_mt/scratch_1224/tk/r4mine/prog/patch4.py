from pathlib import Path
p = Path(__file__).with_name('plan.py')
t = p.read_text(encoding='utf-8')
for a, b in (("len(grid) * .5", "len(grid) * .3"), ("n(12000)", "n(8000)"), ("n(5000)", "n(4000)")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, encoding='utf-8', newline='\n')
