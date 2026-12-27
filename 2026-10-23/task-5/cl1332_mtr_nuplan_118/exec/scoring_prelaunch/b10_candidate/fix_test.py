from pathlib import Path
p = Path(__file__).with_name('test_order_gate.py')
s = p.read_text(encoding='utf-8')
a = s.index("if sys.platform == 'win32':")
b = s.index("import preconditions as P")
s = s[:a] + '''# access_io and f3_inputs import the label reader and server-only packages; the three plain functions preconditions.py takes from them are cut out of the bundle's own files
from wfledger.storage import json_verified  # noqa: E402
for name, want in (('f3_inputs', ('require',)), ('access_io', ('pinned', 'inside'))):
    m = type(sys)(name)
    m.__dict__.update(json_verified=json_verified, Path=Path)
    if name == 'access_io':
        m.require = sys.modules['f3_inputs'].require
    tree = ast.parse((B / (name + '.py')).read_text(encoding='utf-8'))
    body = [x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name in want]
    assert len(body) == len(want), name
    exec(compile(ast.Module(body=body, type_ignores=[]), name, 'exec'), m.__dict__)
    sys.modules[name] = m
''' + s[b:]
s = s.replace('import hashlib\n', 'import ast\nimport hashlib\n', 1)
p.write_bytes(s.encode('utf-8'))
