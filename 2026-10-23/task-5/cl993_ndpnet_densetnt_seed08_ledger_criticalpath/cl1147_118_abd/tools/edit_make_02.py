"""Edit of my own draft make_lists_expected.py: the 12-11 window lists have CR LF line ends; the lists here are the same window ids with LF."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'make_lists_expected.py'; s = p.read_bytes().decode()
a = "    put(H / f'lists/{n}.txt', b)\n"; b = "    put(H / f'lists/{n}.txt', b.replace(b'\\r\\n', b'\\n'))  # same window ids, LF line ends\n"
assert s.count(a) == 1; p.write_bytes(s.replace(a, b).encode())
for n in ('first_hour_windows', 'smoke_windows'):
    f = p.parents[1] / f'lists/{n}.txt'; x = f.read_bytes(); y = x.replace(b'\r\n', b'\n'); assert x.split() == y.split(); f.write_bytes(y); print(n, len(x), len(y), len(y.split()))
