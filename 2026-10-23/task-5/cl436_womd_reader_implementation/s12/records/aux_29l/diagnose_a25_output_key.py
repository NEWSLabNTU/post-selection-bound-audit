"""Inspect only the original A25 output literal."""
import ast
import hashlib
from pathlib import Path

root = Path(__file__).resolve().parent.parents[3]
source = root / 'cl1329_keyan11/aux_28i_key/aux_i_key.py'
raw = source.read_bytes()
print('source_sha256', hashlib.sha256(raw).hexdigest())
module = ast.parse(raw)
a25 = next(f for f in module.body if isinstance(f, ast.FunctionDef) and f.name == 'a25')
for assignment in a25.body:
    if isinstance(assignment, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'labels'
                                               for t in assignment.targets):
        print('original_a25_labels', ast.literal_eval(assignment.value))
        break
else:
    raise ValueError('A25 labels')
