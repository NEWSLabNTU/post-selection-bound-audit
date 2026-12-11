"""CL520 section 2 (referenced by CL521): configuration keys read at train_entry.py:692-698, intersected with the 15 I6 keys.

Expected, written before the run: the intersection is empty.  Not empty: stop and report.  Nothing is judged harmless here.

Method, fixed before the run: static reading of the registered source, transitive into every function those lines hand `values` to.
  A key counts as read where its value is used.  A container that is only indexed, iterated or aliased counts through the sub-keys used.
  Two paths overlap if one is a prefix of the other ([i] = any element).
  A use of `values` that cannot be resolved is an error, never an empty result.
Not covered: what happens to a value afterwards, lines outside 692-698, keys read inside the YAML files.
rc 0 EMPTY; 10 NOT_EMPTY; 20 ERROR.

usage: python -I -B intersect_692_698.py"""
import ast, hashlib, json, sys

T5 = 'D:/Codex/2026-10-23/task-5/'
FIRST, LAST = 692, 698
sys.stdout.reconfigure(encoding='utf-8', newline='\n')


def bound(rel, want):
    with open(T5 + rel, 'rb') as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        raise ValueError('%s is %s' % (rel, got))
    print('input', rel, got)
    return data.decode('utf-8')


class Reader:
    def __init__(self, tree):
        self.funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
        self.reads, self.calls, self.done = {}, [], set()

    def scan(self, fn, nodes, root='values'):
        parent, constants, alias = {}, {}, {root: {()}}
        everything = [x for n in nodes for x in ast.walk(n)]
        for p in everything:
            for c in ast.iter_child_nodes(p):
                parent[c] = p

        def paths(node):
            if isinstance(node, ast.Name):
                return alias.get(node.id, set())
            if isinstance(node, ast.Subscript):
                base = paths(node.value)
                if not base:
                    return set()
                key = node.slice.value if isinstance(node.slice, ast.Index) else node.slice
                if isinstance(key, ast.Constant) and isinstance(key.value, str):
                    names = [key.value]
                elif isinstance(key, ast.Name) and key.id in constants:
                    names = constants[key.id]
                else:
                    raise ValueError('%s:%d unresolved key' % (fn, node.lineno))
                return {b + (n,) for b in base for n in names}
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == 'get':
                base = paths(node.func.value)
                if base:
                    if not node.args or not isinstance(node.args[0], ast.Constant):
                        raise ValueError('%s:%d unresolved get' % (fn, node.lineno))
                    return {b + (node.args[0].value,) for b in base}
            return set()

        # loop variables over literal tuples, then aliases and elements of containers, to a fixed point
        for n in everything:
            if isinstance(n, (ast.For, ast.comprehension)) and isinstance(n.target, ast.Name) and isinstance(n.iter, (ast.Tuple, ast.List)):
                if n.iter.elts and all(isinstance(e, ast.Constant) and isinstance(e.value, str) for e in n.iter.elts):
                    constants[n.target.id] = [e.value for e in n.iter.elts]
        while True:
            before = {k: set(v) for k, v in alias.items()}
            for n in everything:
                if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
                    got = paths(n.value)
                    if got:
                        alias[n.targets[0].id] = alias.get(n.targets[0].id, set()) | got
                elif isinstance(n, (ast.For, ast.comprehension)) and isinstance(n.target, ast.Name):
                    got = paths(n.iter)
                    if got:
                        alias[n.target.id] = alias.get(n.target.id, set()) | {g + ('[i]',) for g in got}
            if alias == before:
                break

        for n in everything:
            if isinstance(n, ast.Name) and not isinstance(n.ctx, ast.Load):
                continue
            if not isinstance(n, (ast.Name, ast.Subscript, ast.Call)):
                continue
            got = paths(n)
            if not got:
                continue
            p = parent.get(n)
            if isinstance(p, ast.Subscript) and p.value is n:
                continue
            if isinstance(p, ast.Attribute) and p.attr == 'get' and p.value is n:
                continue
            if isinstance(p, (ast.For, ast.comprehension)) and p.iter is n:
                continue
            if isinstance(p, ast.Assign) and p.value is n and len(p.targets) == 1 and isinstance(p.targets[0], ast.Name):
                continue
            if () in got:
                if not (isinstance(p, ast.Call) and n in p.args and isinstance(p.func, ast.Name) and p.func.id in self.funcs):
                    raise ValueError('%s:%d the whole config is used in a way that is not resolved' % (fn, n.lineno))
                callee = self.funcs[p.func.id]
                param = callee.args.args[p.args.index(n)].arg
                self.calls.append('%s:%d -> %s(%s) at line %d' % (fn, n.lineno, callee.name, param, callee.lineno))
                if (callee.name, param) not in self.done:
                    self.done.add((callee.name, param))
                    self.scan(callee.name, callee.body, param)
                continue
            for g in got:
                self.reads.setdefault(g, set()).add('%s:%d' % (fn, n.lineno))


def check():
    man = {}
    for ln in bound('cl117_port_entry/DELIVERY_MANIFEST_CL117.sha256', 'aa431b9fb3e9ef9fb5d74d17d84798c40cc6aa3400bacce162802656798d7464').splitlines():
        if ln.strip():
            h, n = ln.split(None, 1)
            man[n.lstrip('*').strip()] = h
    src = bound('cl117_port_entry/rev11/src/train_entry.py', man['rev11/src/train_entry.py'])
    verify = json.loads(bound('cl417_exposure_retraining/checks/20261122_supp09_s3/records/v31/verify.json',
                              '894be92a34335be0ba43a3ec4160e2d11752e31b553c9a63daf9883f5f1cf681'))
    i6 = next(r['data'] for r in verify['results'] if r['id'] == 'I6')
    if len(i6) != 15:
        raise ValueError('I6 has %d keys' % len(i6))
    diff = {}
    for key in i6:
        if not key.startswith('.fields.'):
            raise ValueError('I6 key %s' % key)
        path = []
        for part in key[len('.fields.'):].split('.'):
            name, _, _ = part.partition('[')
            path.append(name)
            if part.endswith('[i]'):
                path.append('[i]')
        if path[1] != 'value':
            raise ValueError('I6 key %s' % key)
        diff[tuple([path[0]] + path[2:])] = key

    tree = ast.parse(src)
    reader = Reader(tree)
    inner = reader.funcs['run_inner']
    stmts = [s for s in inner.body if FIRST <= s.lineno <= LAST]
    lines = src.split('\n')
    for n in range(FIRST, LAST + 1):
        print('source train_entry.py:%d | %s' % (n, lines[n - 1].rstrip()))
    body = [s.test if isinstance(s, ast.If) else s for s in stmts]
    reader.scan('run_inner', body)
    if not reader.calls or not reader.reads:
        raise ValueError('nothing was read: the method found no work')
    for c in sorted(set(reader.calls)):
        print('call', c)
    for p, at in sorted(reader.reads.items()):
        print('read %-48s at %s' % ('.'.join(p), ','.join(sorted(at))))
    for key in sorted(diff.values()):
        print('differs', key)
    hits = [(r, d) for r in reader.reads for d in diff if r[:len(d)] == d or d[:len(r)] == r]
    for r, d in sorted(hits):
        print('INTERSECTION %s (read at %s) x %s' % ('.'.join(r), ','.join(sorted(reader.reads[r])), diff[d]))
    print('RESULT %s keys_read=%d differing_keys=%d intersection=%d' % ('NOT_EMPTY' if hits else 'EMPTY', len(reader.reads), len(diff), len(hits)))
    return 10 if hits else 0


if __name__ == '__main__':
    try:
        code = check()
    except Exception as e:
        print('RESULT ERROR %r' % (e,))
        code = 20
    sys.exit(code)
