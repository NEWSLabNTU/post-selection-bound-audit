"""Compile (no execution, no cache) each file given.  usage: compile_check_01.py <file>..."""
import sys
bad = 0
for p in sys.argv[1:]:
    try:
        compile(open(p, 'rb').read(), p, 'exec')
        print('COMPILES', p)
    except SyntaxError as e:
        bad += 1
        print('SYNTAX', p, e.lineno, e.msg)
sys.exit(1 if bad else 0)
