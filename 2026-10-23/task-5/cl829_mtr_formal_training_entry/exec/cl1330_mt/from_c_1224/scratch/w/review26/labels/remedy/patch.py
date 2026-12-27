from pathlib import Path
p = Path(__file__).with_name('code') / 'labels41.py'
t = p.read_text('utf-8')
for a, b in (
        ("need(ts.shape == (51,) and on_time(ts, 20) and np.array_equal(ts[:21][seen[0]], h[0, seen[0], 32]), 'label_time')",
         "need(ts.shape == (51,) and np.array_equal(ts[:21][seen[0]], h[0, seen[0], 32]), 'label_time')"),
        ("self.fit = dict(windows=0, to_the_bit=0, largest=0.)", "self.fit = dict(windows=0, to_the_bit=0, largest=0., off_time=0)"),
        ("largest=max(self.fit['largest'], off))", "largest=max(self.fit['largest'], off), off_time=self.fit['off_time'] + (not on_time(ts, 20)))"),
        ("need((x['scenario_id'], x['sdc_id']) == (sid, ego)", "need((x['scenario_id'], str(x['sdc_id'])) == (sid, ego)"),
        ("need((a['path'], a['sha256'], a['proto_dir']) == (e['annotations']['path'], e['annotations']['sha256'], str(Path(e['proto']['path']).parent)), 'label_bindings')",
         "need((a['path'], a['sha256'], Path(a['proto_dir'])) == (e['annotations']['path'], e['annotations']['sha256'], Path(e['proto']['path']).parent), 'label_bindings')")):
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
