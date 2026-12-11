import ast
import hashlib
import json
from pathlib import Path


NEW = Path(__file__).resolve().parent
OLD = NEW.with_name('exec')
MODULES = ('bands', 'displacement', 'postlabel', 'prelabel')


def index(directory):
    modules = {}
    for module in MODULES:
        data = (directory / f'{module}.py').read_bytes()
        tree = ast.parse(data)
        names = {}
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                names[node.name] = (node, None)
            elif isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        names[target.id] = (node, None)
            elif isinstance(node, (ast.ImportFrom, ast.Import)):
                for alias in node.names:
                    external = (node.module, alias.name) if isinstance(node, ast.ImportFrom) and node.module in MODULES else None
                    names[alias.asname or alias.name.split('.')[0]] = (node, external)
        modules[module] = (names, data.splitlines(keepends=True))
    return modules


def closure(modules, seed):
    pending = list(seed)
    lines = {}
    while pending:
        module, name = pending.pop()
        if (module, name) in lines:
            continue
        names, data = modules[module]
        node, external = names[name]
        first = min([node.lineno] + [d.lineno for d in getattr(node, 'decorator_list', [])])
        lines[module, name] = b''.join(data[first - 1:node.end_lineno])
        if external:
            pending.append(external)
        if isinstance(node, (ast.FunctionDef, ast.ClassDef, ast.Assign)):
            loaded = {n.id for n in ast.walk(node) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
            pending.extend((module, n) for n in loaded if n in names)
    return lines


def main():
    old_r1 = (OLD / 'run_r1.py').read_bytes()
    new_r1 = (NEW / 'run_r1.py').read_bytes()
    roots = {(node.module, a.name) for node in ast.parse(old_r1).body if isinstance(node, ast.ImportFrom)
             and node.module in MODULES for a in node.names}
    before, after = closure(index(OLD), roots), closure(index(NEW), roots)
    report = [{'binding': 'run_r1.py', 'equal': old_r1 == new_r1,
               'old_sha256': hashlib.sha256(old_r1).hexdigest(), 'new_sha256': hashlib.sha256(new_r1).hexdigest()}]
    for key in sorted(before.keys() | after.keys()):
        old, new = before.get(key), after.get(key)
        report.append({'binding': '.'.join(key), 'equal': old == new,
                       'old_sha256': hashlib.sha256(old).hexdigest() if old is not None else None,
                       'new_sha256': hashlib.sha256(new).hexdigest() if new is not None else None})
    print(json.dumps({'direct_bindings': ['.'.join(k) for k in sorted(roots)], 'comparison': report,
                      'all_equal': all(r['equal'] for r in report)}, indent=2))


if __name__ == '__main__':
    main()
