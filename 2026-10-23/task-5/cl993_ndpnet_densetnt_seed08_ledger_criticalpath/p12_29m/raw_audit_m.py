"""Raw scanner diagnostic, no comparison or fixture execution."""
from pathlib import Path
import ast, hashlib
D=Path(__file__).resolve().parent
for name in ('records/audit_m.post','audit_m.py','fixture_m.py'):
    b=(D/name).read_bytes()
    print(name,hashlib.sha256(b).hexdigest())
    lines=b.decode().splitlines()
    for i,line in enumerate(lines,1):
        if ((name.endswith('.post') and 60<=i<=71)
            or (name=='audit_m.py' and 40<=i<=56)
            or (name=='fixture_m.py' and (25<=i<=27 or 197<=i<=205))):
            print(i,line)
    if name.endswith('fixture_m.py'):
        tree=ast.parse(b)
        for node in ast.walk(tree):
            if (isinstance(node,(ast.Import,ast.ImportFrom))
                or (isinstance(node,ast.FunctionDef) and node.name in ('lines','compact'))
                or (isinstance(node,ast.Assign) and node.lineno in (202,204))):
                print(node.lineno, ast.dump(node))
