"""Parse each named Python file with ast (no execution); print OK or the error per file."""
import ast, sys
bad = 0
for p in sys.argv[1:]:
    try:
        ast.parse(open(p, 'rb').read(), p)
        print('OK', p)
    except SyntaxError as e:
        bad += 1
        print('SYNTAX', p, e.lineno, e.msg)
sys.exit(1 if bad else 0)
