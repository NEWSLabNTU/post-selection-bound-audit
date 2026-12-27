"""Turn the list of cases of my own test_scripts.py into functions that run six at a time (the first version runs them one after another)."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'test_scripts.py'; s = p.read_bytes().decode()
head, rest = s.split("C, e = make('good');", 1); body, end = ("C, e = make('good');" + rest).split("print('RESULT'", 1)
groups, cur = [], []
for line in body.splitlines():
    start = line.startswith('C, e = make(') or line.startswith('for noise')
    if start and cur:
        groups.append(cur); cur = []
    cur.append(line)
groups.append(cur); out = []
for i, g in enumerate(groups):
    out.append(f'def t{i}():'); out += ['    ' + x for x in g]; out.append('')
s = head + '\n'.join(out) + f"""
make('first_prints_the_changed_lines')
with ThreadPoolExecutor(6) as ex:
    for i, f in [(i, ex.submit(globals()[f't{{i}}'])) for i in range({len(groups)})]:
        try:
            f.result()
        except Exception as err:
            print('FAIL test function', i, repr(err)[:300]); fails.append(i)
print('RESULT'""" + end
s = s.replace('from pathlib import Path\n', 'from concurrent.futures import ThreadPoolExecutor\nfrom pathlib import Path\n', 1)
p.write_bytes(s.encode()); print('groups', len(groups))
