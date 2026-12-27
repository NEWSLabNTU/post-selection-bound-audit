import re
from pathlib import Path
S = Path(__file__).resolve().parents[2] / 'first_read_s_donor/records/site241'
got = {k: dict(re.findall(r'^(\w+) rc (\d+) \|', (S / f).read_text('utf-8', 'replace'), re.M)) for k, f in (('b13', 'x04_look_b13_4.txt'), ('b14', 'x04_look_b14_1.txt'))}
print({k: len(v) for k, v in got.items()}, 'only in b13', sorted(set(got['b13']) - set(got['b14'])), 'only in b14', sorted(set(got['b14']) - set(got['b13'])))
print({k: sorted(n for n, c in v.items() if c != '0') for k, v in got.items()})
