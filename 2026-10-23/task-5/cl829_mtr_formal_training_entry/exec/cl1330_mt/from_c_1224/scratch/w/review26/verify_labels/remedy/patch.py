from pathlib import Path
p = Path(__file__).with_name('code') / 'labels41.py'
t = p.read_text('utf-8')
for a, b in (
        ("need(ts.shape == (51,) and on_time(ts, 20) and np.array_equal(", "need(ts.shape == (51,) and np.array_equal("),
        ("self.fit = dict(windows=0, to_the_bit=0, largest=0.)", "self.fit = dict(windows=0, to_the_bit=0, largest=0., off_time=0)"),
        ("largest=max(self.fit['largest'], off))", "largest=max(self.fit['largest'], off), off_time=self.fit['off_time'] + (not on_time(ts, 20)))"),
        ("== (sid, ego) and digest(x['sha256'])", "== (sid, ego) and all(s in count for s in r['slots'] if s is not None) and digest(x['sha256'])"),
        ("return dict if (module, name)", "return Plain if (module, name)"),
        ("class Scene(pickle.Unpickler):", "class Plain(dict):\n    pass\n\n\nclass Scene(pickle.Unpickler):")):
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
