"""Parse every given Python file.  usage: syntax.py FILE..."""
import ast
import sys
for f in sys.argv[1:]:
    ast.parse(open(f, encoding='utf-8').read())
    print('ok', f)
