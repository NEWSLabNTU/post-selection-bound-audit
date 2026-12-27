from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/make_draft41.py')
t = p.read_text('utf-8')
for a, b in (
 ("               o08=MT / 'link08prod/order139s08_collect08_tail1.out',", "               o08=MT / 'link08prod/order139s08_collect08_tail1.out',\n               k07=MT / 'link08prod/ordercert07_collect07_c3.out', k08=MT / 'link08prod/ordercert08_collect08_c3.out',"),
 ("def closed(p):\n    x = next(x for x in p.read_text('utf-8').splitlines() if x.startswith('formal CLOSED '))\n",
  "def closed(p, role='formal'):\n    x, = [x for x in p.read_text('utf-8').splitlines() if x.startswith(role + ' CLOSED ')]\n"),
 ("for x, k in ((b, 'o07'), (c, 'o08')):\n    z = closed(SOURCES[k])\n    x['O'].update(closed=z['closed'], pins=z['pins'])\n",
  "for x, tag in ((b, '07'), (c, '08')):\n    for arm, k, role in (('O', 'o', 'formal'), ('O_CERT', 'k', 'certificate')):\n        z = closed(SOURCES[k + tag], role)\n"
  "        assert z['role'] == role and z['release'] is False\n        x[arm].update(closed=z['closed'], pins=z['pins'])\n"),
):
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
print('ok')
