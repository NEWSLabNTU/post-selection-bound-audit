#!/usr/bin/env python3
"""CL447 CL556: parse each named Python file with ast (nothing imported, nothing executed, no bytecode written).
argv: <file>...   exit 0 all parse, 1 not"""
import ast
import hashlib
import sys

sys.dont_write_bytecode = True
bad = 0
for p in sys.argv[1:]:
    raw = open(p, 'rb').read()
    try:
        ast.parse(raw.decode('utf-8'), filename=p)
        r = 'PARSES'
    except SyntaxError as e:
        r, bad = 'SYNTAX_ERROR %s' % e, bad + 1
    print('%s %s %s' % (hashlib.sha256(raw).hexdigest(), p, r))
print('SYNTAX_CHECK', 'STOP' if bad else 'ALL_PARSE')
sys.exit(1 if bad else 0)
