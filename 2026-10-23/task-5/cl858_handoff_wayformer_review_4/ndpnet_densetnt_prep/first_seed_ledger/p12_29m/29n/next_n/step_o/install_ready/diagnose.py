from pathlib import Path,PurePosixPath
import ast
D=Path(__file__).resolve().parent
for p,start in [(D/'verify_wire.py','params='),(D/'remote.py.in','need(uid=='),(D.parent/'preflight/software.py','HOME=')]:
    for line in p.read_text(encoding='utf8').splitlines():
        if line.strip().startswith(start):
            print(line)
            if start=='HOME=':
                name=ast.literal_eval(ast.parse(line).body[0].value.args[0])
                print('native',type(Path(name)),repr(str(Path(name))))
                print('target',type(PurePosixPath(name)),repr(str(PurePosixPath(name))))
