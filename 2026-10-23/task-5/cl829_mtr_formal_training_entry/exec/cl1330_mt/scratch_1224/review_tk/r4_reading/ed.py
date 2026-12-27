from pathlib import Path
p = Path(__file__).with_name('probe.py')
t = p.read_text('utf-8')
a = "    print('-- 07 died (stage_02 counts"
assert t.count(a) == 1
t = t.replace(a, """    print('     what the STATEs say:', [(q.name[-7:-5], R.H(q.read_bytes())[:8], R.J(q).get('changed'), R.J(q)['open']) for q in sorted(a.glob('STATE_20261006_*.json'))])
    s = sorted(a.glob('STATE_20261006_*.json'))[-1]
    (root / 'orders/ORDER_20261006_close.json').write_bytes(R.wire(dict(seed=20261006, hold=R.H(s.read_bytes()), action='accept', by='rehearsal')))
    print('-- 06: a second order, for the newest state'); line(); handed('20261006')
""" + a)
p.write_text(t, 'utf-8')
