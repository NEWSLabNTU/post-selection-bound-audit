"""Compile the exact parser in the candidate probe, without running its I/O."""
import ast
import json
from pathlib import Path

here = Path(__file__).resolve().parent
text = (here / 'probe_142_launch_bindings_r2.sh').read_text(encoding='utf-8')
body = text.split("<<'CL788_PY'\n", 1)[1].rsplit("\nCL788_PY", 1)[0]
parser, = [node for node in ast.parse(body).body if isinstance(node, ast.FunctionDef)]
scope = {}
exec(compile(ast.Module(body=[parser], type_ignores=[]), str(here), 'exec'), scope)
extract = scope['configuration_fields']
want = {'unitraj_root': '/synthetic/unitraj', 'seed': 20261006}
doc = {'schema': 'cl94-run-config-v2', 'fields': {k: {'value': v} for k, v in want.items()}}
got = extract(json.loads(json.dumps(doc)), tuple(want))
print('Nested config: observed=', got, '; expected=', want, sep='')
assert got == want

changed = {'schema': doc['schema'], 'fields': {**doc['fields'], 'unitraj_root': {'wrong_key': 'x'}}}
try:
    extract(changed, tuple(want))
except ValueError as exc:
    print('Malformed value rejected:', exc)
else:
    raise AssertionError('Malformed config accepted')
