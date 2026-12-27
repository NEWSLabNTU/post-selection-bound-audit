"""The start of the last trial from the start of the second: other folder and names, one more scenario. Usage: make_s12.py"""
from pathlib import Path
Q = Path(__file__).resolve().parents[1]
t = (Q / 'site241/s08_start_a02.sh').read_text('utf-8')
for a, b, n in (('trial_a02', 'trial_a03', 2), ('mtrfrA02', 'mtrfrA03', 2), ('-s a02', '-s a03', 1), ('review lasting expires;', 'review lasting judged expires;', 1)):
    assert t.count(a) == n, (a, t.count(a))
    t = t.replace(a, b)
with open(Q / 'site241/s12_start_a03.sh', 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
for old, new in (('s09_look_a02.sh', 's13_look_a03.sh'), ('s10_look_full.sh', 's14_look_full_a03.sh')):
    t = (Q / 'site241' / old).read_text('utf-8')
    t = t.replace('trial_a02', 'trial_a03').replace('a02/code', 'a03/code').replace('probe/lasting probe/expires', 'probe/lasting probe/judged probe/expires')
    with open(Q / 'site241' / new, 'x', encoding='utf-8', newline='\n') as f:
        f.write(t)
print('ok')
