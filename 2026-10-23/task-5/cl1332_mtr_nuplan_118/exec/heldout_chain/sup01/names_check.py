"""names that are read somewhere in the program but never bound anywhere in it"""
import ast, builtins, sys
t = ast.parse(open(sys.argv[1], encoding='utf-8').read())
read, bound = set(), set(dir(builtins)) | {'__file__'}
for n in ast.walk(t):
    if isinstance(n, ast.Name):
        (read if isinstance(n.ctx, ast.Load) else bound).add(n.id)
    elif isinstance(n, (ast.FunctionDef, ast.ClassDef)):
        bound.add(n.name)
    elif isinstance(n, ast.arg):
        bound.add(n.arg)
    elif isinstance(n, (ast.Import, ast.ImportFrom)):
        bound |= {(a.asname or a.name).split('.')[0] for a in n.names}
    elif isinstance(n, ast.ExceptHandler) and n.name:
        bound.add(n.name)
print('UNBOUND', sorted(read - bound))
