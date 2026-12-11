"""CL739 own tooling: parse every .py under a directory with ast (no import, no bytecode); print OK / the error."""
import ast, pathlib, sys
root = pathlib.Path(sys.argv[1])
bad = 0
for p in sorted(root.rglob('*.py')):
    try:
        ast.parse(p.read_bytes(), filename=str(p))
        print('OK', p.relative_to(root))
    except SyntaxError as e:
        bad += 1
        print('SYNTAX', p.relative_to(root), e)
print('files_with_syntax_errors=%d' % bad)
sys.exit(1 if bad else 0)
