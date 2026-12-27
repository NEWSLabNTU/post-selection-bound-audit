"""Every place in ALL program files (packaged ones too) where the text itself can end something, and every finding of the two acceptance programs.
Supersedes list_stops.py: that one left out primary_local/ and projection_sign/ and the findings that are appended to a list instead of raised.
One row: file, line, function, kind, text. Kinds: raise, assert, name of a function that raises on a false condition, exit(), finding.
Usage: list_stops2.py <code folder> <out.tsv>"""
import ast
import sys
from pathlib import Path
C = Path(sys.argv[1])
rows, helpers = [], {}
files = sorted(p for p in C.rglob('*.py'))
LISTS = ('bad', 'fails', 'faults', 'missing')


def raises_on_false(f):
    body = [n for n in f.body if not (isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant))]
    return len(body) <= 3 and any(isinstance(n, ast.If) and any(isinstance(k, ast.Raise) for k in n.body) for n in body)


trees = {}
for p in files:
    trees[p] = ast.parse(p.read_text('utf-8'))
    for n in ast.walk(trees[p]):
        if isinstance(n, ast.FunctionDef) and raises_on_false(n):
            helpers.setdefault(n.name, []).append(p.relative_to(C).as_posix() + ':%d' % n.lineno)
helpers.pop('read', None)                                # a method of one class; its name is also that of every file
for p in files:
    text, rel = p.read_text('utf-8').split('\n'), p.relative_to(C).as_posix()

    def walk(n, inside):
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            inside = (inside + '.' if inside else '') + n.name
        kind = None
        if isinstance(n, ast.Raise):
            kind = 'raise'
        elif isinstance(n, ast.Assert):
            kind = 'assert'
        elif isinstance(n, ast.Call):
            f = n.func
            name = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ''
            if name in helpers:
                kind = name
            elif name in ('exit', '_exit', 'finite', 'vector', 'pin', 'compare_indices', 'check_call', 'number', 'same', 'length'):
                kind = name + '()'
            elif name in ('append', 'extend') and isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id in LISTS:
                kind = 'finding'
        elif isinstance(n, ast.AugAssign) and isinstance(n.target, ast.Name) and n.target.id in LISTS:
            kind = 'finding'
        if kind:
            rows.append((rel, n.lineno, inside or '-', kind, ' '.join(x.strip() for x in text[n.lineno - 1:min(n.end_lineno, n.lineno + 5)])[:420]))
        for k in ast.iter_child_nodes(n):
            walk(k, inside)
    walk(trees[p], '')
rows = sorted(set(rows))
Path(sys.argv[2]).write_text('\n'.join('\t'.join(map(str, r)) for r in rows) + '\n', 'utf-8', newline='\n')
print('files', len(files), 'rows', len(rows), 'different lines', len({r[:2] for r in rows}))
print('functions that raise on a false condition:')
for k, v in sorted(helpers.items()):
    print('  ', k, v)
count = {}
for r in rows:
    count[r[0]] = count.get(r[0], 0) + 1
print(sorted(count.items(), key=lambda x: -x[1]))
print('files without any', [p.relative_to(C).as_posix() for p in files if p.relative_to(C).as_posix() not in count])
