"""make_delivery.py before its first run: the per-window files of 118's two passes have other names; the program of the per-window comparison (first 30 frames) is bound too."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'make_delivery.py'; a = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
for x, y in (("pairs = CP / 'cl1179_checks/data/pairs'\n", "pairs = CP / 'cl1179_checks/data/pairs'; file = lambda name, s: CP / f'cl1179_checks/data/h118_202610{s}_p1_p2.jsonl' if name == '118p1_118p2' else pairs / f'{name}_{s}.jsonl'\n"),
             ("    f = pairs / f'{name}_{s}.jsonl'; return max(json.loads(x)['xy_m'] for x in f.read_text().splitlines())", "    return max(json.loads(x)['xy_m'] for x in file(name, s).read_text().splitlines())"),
             ("map(json.loads, (pairs / f'{name}_{s}.jsonl').read_text().splitlines())", "map(json.loads, file(name, s).read_text().splitlines())"),
             ("x, y = tops(n) if (pairs / f'{n}_06.jsonl').exists() else (None, None);", "x, y = tops(n);"),
             ("sha('C53', F + 'make_delivery.py'),", "sha('C53', F + 'make_delivery.py'), sha('C54', K + r'code\\per_window.py'),")):
    assert a.count(x) == 1, x; a = a.replace(x, y)
p.write_bytes(a.encode('utf-8')); print('done')
