from pathlib import Path
p = Path(__file__).resolve().parent / 'make_status.py'; t = p.read_bytes().decode()
a = r"out('C07', D, r'^--- python processes that name this line\nEND$')"; b = r"out('C07', D, r'^\d+ [A-Za-z/]', 0)"
assert t.count(a) == 1; p.write_bytes(t.replace(a, b).encode()); print('edited')
