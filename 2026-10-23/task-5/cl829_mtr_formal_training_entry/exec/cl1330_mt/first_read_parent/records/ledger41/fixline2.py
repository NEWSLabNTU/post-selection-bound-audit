from pathlib import Path
p = Path(__file__).with_name('check_ledger41.py')
t = p.read_text('utf-8')
for a, b in (("rows=lambda z: z.pop())", "rows=lambda z: z.__delitem__(-1))"), ("(r[0][:2] if False else r[:2] for r in", "(r[:2] for r in")):
    assert t.count(a) == 1, (a, t.count(a))
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
print('two places changed')
