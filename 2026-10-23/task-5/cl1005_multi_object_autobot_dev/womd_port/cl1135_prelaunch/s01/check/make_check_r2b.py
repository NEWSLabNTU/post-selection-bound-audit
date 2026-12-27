t = open('check/check_s02.py', encoding='utf-8').read()
a = "eq('P-1..3 %s: check groups' % c, names, sorted(b['checks']))"
assert t.count(a) == 1
open('check/check_s02_b.py', 'x', encoding='utf-8', newline='\n').write(t.replace(a, "eq('P-1..3 %s: check groups' % c, sorted(names), sorted(b['checks']))"))
