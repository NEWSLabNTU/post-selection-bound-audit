"""Digest tables of the registered join entry -> code/v1/ho_tables.json (no digest typed by hand).  usage: make_tables.py ENTRY OUT"""
import ast, hashlib, json, sys
b = open(sys.argv[1], 'rb').read()
assert hashlib.sha256(b).hexdigest() == '41673659348855d8de38ca2d8163356d43a6151aca23df337224f87b753bec70'
t = {n.targets[0].id: ast.literal_eval(n.value) for n in ast.parse(b).body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') in ('CODE_R3', 'BOUND', 'INPUTS')}
open(sys.argv[2], 'x', encoding='utf-8', newline='\n').write(json.dumps(t, indent=1, sort_keys=True) + '\n')
print({k: len(v) for k, v in t.items()})
