"""dryrun_dense.py after trial 02 on 118: window db3c0d561501dfd7 has no N1 key, so no stored 12-11 N1 row; the second start-check window (186 keys) is used."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'code/dryrun_dense.py'; s = p.read_bytes().decode()
assert s.count("'db3c0d561501dfd7'") == 1; s = s.replace("'db3c0d561501dfd7'", "'84100db1b19f7ad0'")
a = 'one window, one\nzero N1 forward and S0, in memory;'; assert s.count(a) == 1; s = s.replace(a, 'one native\nforward of one window, in memory;'); p.write_bytes(s.encode()); print('ok')
