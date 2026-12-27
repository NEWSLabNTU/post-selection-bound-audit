"""check_caller_text_r3.py from the r2 check: folder, the start line's first word, and two more items."""
t = open('../s01/check/check_caller_text_r2.py', encoding='utf-8').read()
def r(a, b, n=1):
    global t
    assert t.count(a) == n, (a, t.count(a)); t = t.replace(a, b)
r('stage_r2/', 'stage/', 3)
r("^(ionice .*?) > \"\\$EV/stdout\\.log\" (.*)$", "^setsid (ionice .*?) < /dev/null > \"\\$EV/stdout\\.log\" (.*)$")
r("x.startswith('ionice ')", "x.startswith('setsid ionice ')")
r("       'must fail: one token changed is seen'", "       'both outputs of the process go to files, none through another program': ('2>> \"$EV/stderr.log\" &', after),\n       'no tee left': (0, t.count('tee ') + common.count('tee ')), 'WMO_EV is read nowhere but in the refusal': (2, (t + common).count('WMO_EV')),\n       'must fail: one token changed is seen'")
open('check/check_caller_text_r3.py', 'x', encoding='utf-8', newline='\n').write(t)
