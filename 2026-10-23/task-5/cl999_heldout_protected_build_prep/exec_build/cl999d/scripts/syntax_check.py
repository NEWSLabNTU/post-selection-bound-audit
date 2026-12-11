"""CL999D: parse every .py given (ast only, nothing executed, no bytecode written); print OK or the error per file.
usage: python -I -B syntax_check.py FILE...
"""
import ast
import hashlib
import sys

bad = 0
for p in sys.argv[1:]:
    src = open(p, 'rb').read()
    try:
        ast.parse(src, filename=p)
        print('OK   %s %s' % (hashlib.sha256(src).hexdigest()[:8], p))
    except SyntaxError as exc:
        bad += 1
        print('FAIL %s: %s' % (p, exc))
sys.exit(1 if bad else 0)
