"""CL436 supplement 10, listing S26: where dev32 can name a real (not stand-in) file, and who calls those places.

Source only; it runs nothing and judges nothing.
A string constants that are absolute paths, with the enclosing function
B functions that use one of the REAL_* constants, or are themselves listed under A
C every call or launch of those functions and modules in standin/harness.py, with the guard lines of --standin-only
"""
import ast
import pathlib
import re

T = pathlib.Path(__file__).resolve().parents[1] / 'stage/dev32'
users = set()
print('## A absolute paths')
for p in sorted(list((T / 'standin').glob('*.py')) + list((T / 'womdr').glob('*.py'))):
    rel = p.relative_to(T).as_posix()
    src = p.read_text(encoding='utf-8')
    tree = ast.parse(src)
    funcs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]

    def owner(line):
        inside = [f for f in funcs if f.lineno <= line <= f.end_lineno]
        return max(inside, key=lambda f: f.lineno).name if inside else '<module>'
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and re.match(r'/(mnt|home|data|tmp3)\b', n.value):
            f = owner(n.lineno)
            print('%s:%d in %s | %s' % (rel, n.lineno, f, n.value[:100]))
            if f != '<module>':
                users.add((rel, f))
    for i, line in enumerate(src.splitlines(), 1):
        if re.search(r'\bREAL_[A-Z0-9_]+\b', line) and owner(i) != '<module>':
            users.add((rel, owner(i)))
print('## B functions')
for u in sorted(users):
    print(*u)
print('## C in standin/harness.py')
names = {f for _, f in users} | {'rehearse_real', 'real_preaccess', 'real_receipts_check', 'real_wave2_proposed_check',
                                 'standin_only', 'not_run'}
rx = re.compile(r'\b(%s)\b' % '|'.join(sorted(map(re.escape, names - {'main', 'run', '__init__'}))))
for i, line in enumerate((T / 'standin/harness.py').read_text(encoding='utf-8').splitlines(), 1):
    if rx.search(line):
        print('harness.py:%d | %s' % (i, line.strip()[:150]))
