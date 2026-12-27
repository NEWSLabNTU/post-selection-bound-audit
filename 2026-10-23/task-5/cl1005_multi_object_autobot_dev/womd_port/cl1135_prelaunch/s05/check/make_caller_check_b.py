"""The captured text after the start command holds the lines that follow it too (DOTALL); only its first line is the redirection.  Expected value unchanged."""
t = open('check/check_caller_text_r3.py', encoding='utf-8').read()
a = "('2>> \"$EV/stderr.log\" &', after)"
assert t.count(a) == 1
open('check/check_caller_text_r3b.py', 'x', encoding='utf-8', newline='\n').write(t.replace(a, "('2>> \"$EV/stderr.log\" &', after.split('\\n')[0])"))
