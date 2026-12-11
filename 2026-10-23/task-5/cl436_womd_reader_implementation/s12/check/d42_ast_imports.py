"""CL436, CL567 ruling point 4: list imports with the syntax tree, not with a pattern on module names. Print-only; no
judgement is printed. Static: the files are parsed, never imported or run.

usage: d42_ast_imports.py REL [REL ...]       (paths relative to s12/stage/dev33)

Part 1, for every named file: its digest, then every Import and ImportFrom node (ast.walk over the whole tree, so imports
inside functions, try blocks and conditionals are included), with first and last line, the enclosing function chain
('<module>' at top level), level, module and names.
Part 2: the static closure of in-package imports starting from womdr/joint_main.py and womdr/common.py, followed through
ImportFrom nodes of level >= 1 and through absolute imports of 'womdr' or 'womdr.<name>'; for each module in it, the
line numbers where the text 'sys.path' occurs and where an attribute node 'sys.path' occurs.
"""
import ast
import hashlib
import pathlib
import sys

D = pathlib.Path(__file__).resolve().parents[1] / 'stage/dev33'
PKG = D / 'womdr'


def tree(p):
    return ast.parse(p.read_bytes().decode('utf-8'), filename=str(p))


def imports(t):
    chain = {}

    def visit(node, names):
        for ch in ast.iter_child_nodes(node):
            if isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                visit(ch, names + [ch.name])
            else:
                if isinstance(ch, (ast.Import, ast.ImportFrom)):
                    chain[id(ch)] = names
                visit(ch, names)
    visit(t, [])
    out = []
    for n in ast.walk(t):
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            out.append((n.lineno, getattr(n, 'end_lineno', n.lineno), '.'.join(chain.get(id(n), [])) or '<module>',
                        getattr(n, 'level', 0) if isinstance(n, ast.ImportFrom) else 0,
                        n.module if isinstance(n, ast.ImportFrom) else None,
                        [(a.name, a.asname) for a in n.names], type(n).__name__))
    return sorted(out)


print('## part 1: Import and ImportFrom nodes')
for rel in sys.argv[1:]:
    p = D / rel
    print('# %s sha256 %s' % (rel, hashlib.sha256(p.read_bytes()).hexdigest()))
    rows = imports(tree(p))
    for lo, hi, fn, lev, mod, names, kind in rows:
        print('%5d-%-5d %-10s in %-28s level %d module %-24s names %s' % (
            lo, hi, kind, fn, lev, mod, ', '.join(a + (' as ' + b if b else '') for a, b in names)))
    print('# %s: %d nodes, first lines %s' % (rel, len(rows), [r[0] for r in rows]))


def internal(mod):
    got = set()
    for lo, hi, fn, lev, m, names, kind in imports(tree(PKG / (mod + '.py'))):
        if kind == 'ImportFrom' and lev >= 1:
            if m:
                got.add(m.split('.')[0])
            else:
                got.update(a for a, b in names)
        elif kind == 'ImportFrom' and m and (m == 'womdr' or m.startswith('womdr.')):
            got.add(m.split('.')[1]) if '.' in m else got.update(a for a, b in names)
        elif kind == 'Import':
            got.update(a.split('.')[1] for a, b in names if a.startswith('womdr.'))
    return {x for x in got if (PKG / (x + '.py')).is_file()}


print('## part 2: in-package closure from womdr/joint_main.py and womdr/common.py')
seen, todo = set(), ['joint_main', 'common']
while todo:
    m = todo.pop()
    if m in seen:
        continue
    seen.add(m)
    todo.extend(sorted(internal(m) - seen))
print('closure (%d): %s' % (len(seen), ' '.join(sorted(seen))))
for m in sorted(seen):
    p = PKG / (m + '.py')
    text = [i + 1 for i, x in enumerate(p.read_text(encoding='utf-8').split('\n')) if 'sys.path' in x]
    attr = sorted(n.lineno for n in ast.walk(tree(p)) if isinstance(n, ast.Attribute) and n.attr == 'path'
                  and isinstance(n.value, ast.Name) and n.value.id == 'sys')
    print('%-24s text sys.path at %s | attribute sys.path at %s' % (m, text, attr))
