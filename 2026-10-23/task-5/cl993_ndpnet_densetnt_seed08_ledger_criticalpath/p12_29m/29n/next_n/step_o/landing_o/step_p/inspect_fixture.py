"""Print only the preserved source values and failure. No imports of the test or target."""
from pathlib import Path
import ast
d=Path(__file__).resolve().parent
src=(d/'verify_p.py').read_text('utf-8')
print((d/'records/port_delta.post').read_text('utf-8').split('post verify_p.py')[0])
setup=next(f for f in ast.parse(src).body if isinstance(f,ast.FunctionDef) and f.name=='setup')
for line in (89,112,113,114,115,116,117,118,119,122,123,187,188,189,190):
    print(line,src.splitlines()[line-1])
print('ctx keywords',[(a.arg,ast.unparse(a.value)) for a in next(f for f in setup.body if f.lineno==89).value.keywords])
print('setup local functions',[(f.lineno,f.name) for f in setup.body if isinstance(f,ast.FunctionDef)])
print('ctx assignment targets',[(f.lineno,ast.unparse(t)) for f in ast.walk(setup) if isinstance(f,ast.Assign) for t in f.targets if ast.unparse(t).startswith('ctx')])
