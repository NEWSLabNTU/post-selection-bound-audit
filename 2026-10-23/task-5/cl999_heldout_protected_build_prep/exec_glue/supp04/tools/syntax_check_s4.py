"""Parse each named Python file with ast (no execution, no bytecode written); print OK or the error per file.
usage: python -I -B syntax_check_s4.py FILE [FILE ...]
"""
import ast
import hashlib
import sys

bad = 0
for name in sys.argv[1:]:
    data = open(name, 'rb').read()
    try:
        ast.parse(data, filename=name)
        print('OK', hashlib.sha256(data).hexdigest(), name)
    except SyntaxError as exc:
        bad += 1
        print('SYNTAX ERROR', name, exc)
raise SystemExit(1 if bad else 0)
