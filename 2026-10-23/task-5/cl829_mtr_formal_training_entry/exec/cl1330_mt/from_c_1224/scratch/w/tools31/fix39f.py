from pathlib import Path
p = Path(__file__).parent / 'make39e.py'
t = p.read_text('utf-8')
a = "s = 'run_refuse39.py'\n"
assert t.count(a) == 1
t = t.replace(a, '''M.sub('check_records39.py', "    if passed and abs(c['E_FDE']", "    if passed and native and abs(c['E_FDE']")
''' + a)
p.write_text(t, 'utf-8')
