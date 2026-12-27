"""Before the first run: two expected lists were incomplete when walked through by hand (a seed-07 based file also breaks the application row; a launcher
with a resume argument can also no longer be derived from)."""
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8', newline='').read()
for old, new in (("seven.replace('20261007', '20261008'), ['C1', 'C3', 'C4'])", "seven.replace('20261007', '20261008'), ['C1', 'C3', 'C4', 'C5'])"),
                 ("(resumed, ['L1', 'L2', 'L7'])", "(resumed, ['L1', 'L2', 'L6', 'L7'])")):
    assert s.count(old) == 1, old
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('fixed')
