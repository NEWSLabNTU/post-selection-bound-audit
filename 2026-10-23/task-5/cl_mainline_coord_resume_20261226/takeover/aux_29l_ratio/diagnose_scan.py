from pathlib import Path
import ast
root = Path(__file__).resolve().parent
for name in ('adapter29l.py','synthetic29l.py'):
    text = (root/name).read_text('utf-8')
    for n in ast.walk(ast.parse(text)):
        if isinstance(n,ast.FunctionDef) and n.name=='save' or isinstance(n,ast.Call) and ast.unparse(n.func).split('.')[-1]=='save':
            print(name,n.lineno,ast.get_source_segment(text,n))
