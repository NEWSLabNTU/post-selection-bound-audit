from pathlib import Path
p = Path('check_n6_pc.py')
s = p.read_text(encoding='utf-8')
a = "broken = {s: list(v)"
assert s.count(a) == 1
s = s.replace(a, "check('N9 the bands compared are real ones', all(full[k]['day']['usable'] and full[k]['cluster']['usable'] and full[k]['day']['low'] < full[k]['point'] < full[k]['day']['high'] for k in full), str({str(k): (round(full[k]['point'], 3), full[k]['day'].get('low'), full[k]['cluster'].get('low'), full[k]['day']['reasons']) for k in full}))\n" + a)
Path('check_n6_pc_r2.py').write_text(s, encoding='utf-8')
