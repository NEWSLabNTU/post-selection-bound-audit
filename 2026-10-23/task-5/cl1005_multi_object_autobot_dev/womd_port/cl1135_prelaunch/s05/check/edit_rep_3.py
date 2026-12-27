p = 'check/make_report.py'
t = open(p, encoding='utf-8').read()
for a, b in (("'records/CALLER_TEXT_2.txt'", "'records/CALLER_TEXT_2_utf8.txt'"), ("{sh(S + 'records/TO_UTF8.txt')}", "{sh(S + 'records/TO_UTF8.txt')}{sh(S + 'records/TO_UTF8_2.txt')}")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
