from pathlib import Path
import ast
p = Path(__file__).resolve().parent
print('scan line 29', (p/'scan_dev.py').read_text(encoding='utf-8').splitlines()[28])
print('last scan frame', (p/'records/scan.txt').read_text(encoding='utf-8').splitlines()[-1])
for n in ast.walk(ast.parse((p/'test_dev.py').read_text(encoding='utf-8'))):
    if isinstance(n,ast.Assign) and any(isinstance(x,ast.Name) and x.id=='PINS' for x in n.targets):
        print(type(n.value),type(n.value.keys),callable(n.value.keys),len(n.value.keys))
        print([ast.unparse(x) for x in n.value.keys])
