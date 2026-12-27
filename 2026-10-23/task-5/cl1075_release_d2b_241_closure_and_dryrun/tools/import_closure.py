"""CL1075 (reviewer's own check): static import closure of a runtime tree plus a package of entry files.

Usage: import_closure.py RUNTIME_DIR PACKAGE_DIR ENTRY [ENTRY ...]
Every .py under RUNTIME_DIR and every ENTRY (file name inside PACKAGE_DIR) is parsed with ast; all import
statements are collected, function-level ones included.  A module is RESOLVED when a file or package for it
exists under RUNTIME_DIR or PACKAGE_DIR; STDLIB when in the known list; THIRD otherwise for absolute names.
A relative or runtime-rooted import with no file is printed as MISSING with file and line.
The second part lists what is reachable from the ENTRY files (breadth first over resolved modules).
"""
import ast
import os
import sys

STD = set('''abc argparse ast base64 bisect collections contextlib copy csv dataclasses datetime decimal enum errno
fcntl fnmatch fractions functools gc glob gzip hashlib heapq importlib inspect io itertools json logging math mmap
multiprocessing operator os pathlib pickle platform queue random re resource runpy secrets shlex shutil signal
socket sqlite3 stat string struct subprocess sys tempfile textwrap threading time traceback types typing unittest
uuid warnings weakref zipfile zlib __future__'''.split())


def mod_file(root, name):
    p = os.path.join(root, *name.split('.'))
    if os.path.isfile(p + '.py'):
        return p + '.py'
    if os.path.isfile(os.path.join(p, '__init__.py')):
        return os.path.join(p, '__init__.py')
    return None


def imports(path, modname, is_pkg):
    out = []
    tree = ast.parse(open(path, encoding='utf-8').read(), path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                out.append((node.lineno, a.name, False))
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                parts = modname.split('.')
                base = parts if is_pkg else parts[:-1]
                base = base[:len(base) - (node.level - 1)]
                full = '.'.join(base + ([node.module] if node.module else []))
                out.append((node.lineno, full, True))
                if node.module is None:
                    for a in node.names:
                        out.append((node.lineno, full + '.' + a.name, True))
            else:
                out.append((node.lineno, node.module, False))
    return out


def main():
    runtime, package = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    entries = sys.argv[3:]
    roots = [runtime, package]
    top_runtime = {n[:-3] if n.endswith('.py') else n for n in os.listdir(runtime)} | \
                  {n[:-3] for n in os.listdir(package) if n.endswith('.py')}
    files = {}
    for dp, _, fn in os.walk(runtime):
        for f in fn:
            if f.endswith('.py'):
                p = os.path.join(dp, f)
                rel = os.path.relpath(p, runtime).replace(os.sep, '/')
                name = rel[:-3].replace('/', '.')
                is_pkg = name.endswith('.__init__')
                files[name[:-9] if is_pkg else name] = (p, is_pkg, 'runtime/' + rel)
    for e in entries:
        files[e[:-3]] = (os.path.join(package, e), False, 'package/' + e)
    edges, missing, third = {}, [], set()
    for name, (p, is_pkg, shown) in sorted(files.items()):
        edges[name] = []
        for line, target, rel in imports(p, name, is_pkg):
            hit = None
            for r in roots:
                hit = hit or mod_file(r, target)
            top = target.split('.')[0]
            if hit:
                edges[name].append(target)
            elif rel or top in top_runtime:
                parent = '.'.join(target.split('.')[:-1])
                if rel and any(mod_file(r, parent) for r in roots) and target.count('.') and \
                        not any(mod_file(r, target) for r in roots) and \
                        target.split('.')[-1] in names_defined(files, parent):
                    edges[name].append(parent)
                else:
                    missing.append((shown, line, target))
            elif top in STD:
                pass
            else:
                third.add(top)
    print('FILES_PARSED', len(files))
    print('THIRD_PARTY', ' '.join(sorted(third)))
    print('MISSING_ALL', len(missing))
    for shown, line, target in missing:
        print('MISSING', shown, line, target)
    seen, queue = set(), [e[:-3] for e in entries]
    while queue:
        m = queue.pop(0)
        if m in seen or m not in edges:
            continue
        seen.add(m)
        queue.extend(edges[m])
    print('REACHABLE_FROM_ENTRIES', len(seen))
    for m in sorted(seen):
        print('REACH', files[m][2])
    reach_missing = [x for x in missing if any(files[m][2] == x[0] for m in seen)]
    print('MISSING_REACHABLE', len(reach_missing))
    for shown, line, target in reach_missing:
        print('MISSING_REACH', shown, line, target)


def names_defined(files, parent):
    if parent not in files:
        return set()
    tree = ast.parse(open(files[parent][0], encoding='utf-8').read())
    out = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            out.add(node.name)
        elif isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name):
                    out.add(t.id)
    return out


if __name__ == '__main__':
    main()
