"""CL v0.75 stage B-2, server side (stdin to python -B -I -S -; the runner prepends PAYLOAD_B64).  One SSH, read-only.
  1. nvidia-smi first; identity; server clock (CST).
  2. vehicle_parameters.py of the bound devkit: SHA must still be abef0f38... (else: old and new SHA, stop, exit 3);
     the full text is registered.
  3. Static resolution (ast only; no devkit import, no devkit code run): the class get_pacifica_parameters()
     instantiates, its bases along import statements to files under src/nuplan-devkit (each file: SHA, size, full
     text, or above the size limit the class and the import header), the C3 MRO, then the source of `half_length` (and
     of `length`) on that instance in Python's attribute-lookup order: data descriptor on the type > instance
     assignment in the __init__ that runs > other class attribute.  A definition that exists only in an __init__ that
     never runs is "runtime-unreachable" (exit 6).
  4. Verdict, written beforehand (PROMPT_CL_v0_75_stage_B2_B3.md B-2): PASS iff the definition is AST-equivalent to
     length / 2 | length / 2.0 | length * 0.5 | 0.5 * length (property return or assignment right side) and `length`
     resolves to `self.length = front_length + rear_length` in VehicleParameters.__init__; anything else, anything
     unresolvable -> MISMATCH (exit 5).
Writes nothing on the server; opens no product dir; no RPC."""
import ast
import base64
import decimal
import hashlib
import importlib
import json
import os
import subprocess
import sys
import time

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)
# external (non-devkit) bases whose class dicts may be inspected by importing them: standard library only
STDLIB_BASES = {'builtins', 'abc', 'typing', 'dataclasses', 'enum'}
CLASS_DECORATORS_OK = {'dataclass', 'dataclasses.dataclass'}


def emit(kind, **kw):
    sys.stdout.write(json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, sort_keys=True, default=str) + '\n')
    sys.stdout.flush()


def run(cmd, timeout=120):
    try:
        cp = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        return {'cmd': cmd, 'returncode': cp.returncode, 'stdout': cp.stdout[-20000:], 'stderr': cp.stderr[-4000:]}
    except Exception as exc:
        return {'cmd': cmd, 'error': repr(exc)}


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


class Unresolved(Exception):
    pass


def dotted(expr):
    if isinstance(expr, ast.Name):
        return expr.id
    if isinstance(expr, ast.Attribute):
        inner = dotted(expr.value)
        return inner and inner + '.' + expr.attr
    return None


class Devkit:
    def __init__(self, root, limit):
        self.root = os.path.realpath(root)
        self.limit = limit
        self.files = {}      # path -> registration record
        self.parsed = {}     # path -> (text, tree)
        self.steps = []      # resolution trail

    # ---------- files ----------
    def load(self, path, why):
        if path not in self.parsed:
            real = os.path.realpath(path)
            if real != self.root and not real.startswith(self.root + os.sep):
                raise Unresolved('%s resolves outside the devkit (%s)' % (path, real))
            raw = open(path, 'rb').read()
            text = raw.decode('utf-8')
            self.parsed[path] = (text, ast.parse(text))
            st = os.stat(path)
            rec = {'path': path, 'sha256': sha_bytes(raw), 'size': len(raw), 'mtime_ns': st.st_mtime_ns, 'why': []}
            if len(raw) <= self.limit:
                rec['text'] = text
            else:
                tree = self.parsed[path][1]
                head = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom))]
                rec['text'] = None
                rec['note'] = 'larger than %d bytes: only the import header and the classes used are registered' % self.limit
                rec['import_header'] = [{'lines': [n.lineno, n.end_lineno], 'source': ast.get_source_segment(text, n)} for n in head]
                rec['classes'] = {}
            self.files[path] = rec
        if why not in self.files[path]['why']:
            self.files[path]['why'].append(why)
        return self.parsed[path]

    def register_class(self, path, node):
        rec = self.files[path]
        if rec.get('text') is None:
            text = self.parsed[path][0]
            rec['classes'][node.name] = {'lines': [node.lineno, node.end_lineno], 'source': ast.get_source_segment(text, node)}

    def module_file(self, name):
        base = os.path.join(self.root, *name.split('.'))
        for cand in (base + '.py', os.path.join(base, '__init__.py')):
            if os.path.isfile(cand):
                return cand
        return None

    def module_name(self, path):
        rel = os.path.relpath(os.path.realpath(path), self.root)[:-3].replace(os.sep, '.')
        return (rel[:-len('.__init__')], True) if rel.endswith('.__init__') else (rel, False)

    def absolute(self, path, node):
        if not node.level:
            return node.module
        name, is_pkg = self.module_name(path)
        parts = name.split('.') if is_pkg else name.split('.')[:-1]
        if node.level - 1 > len(parts):
            raise Unresolved('relative import beyond the devkit root at %s:%d' % (path, node.lineno))
        parts = parts[:len(parts) - (node.level - 1)]
        return '.'.join(parts + ([node.module] if node.module else []))

    # ---------- names ----------
    def bindings(self, path, name):
        """Module-level bindings of `name`; any binding below module level makes the name unresolvable statically."""
        text, tree = self.parsed[path]
        top, nested = [], []
        for node in tree.body:
            for b in self._binds(node, name):
                top.append(b)
        for node in tree.body:
            for sub in ast.walk(node):
                if sub is node or isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                    continue
                if isinstance(sub, (ast.Import, ast.ImportFrom, ast.ClassDef, ast.FunctionDef, ast.Assign, ast.AnnAssign)):
                    nested += self._binds(sub, name)
        return top, nested

    @staticmethod
    def _binds(node, name):
        out = []
        if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name:
            out.append(node)
        elif isinstance(node, ast.ImportFrom):
            out += [(node, a) for a in node.names if (a.asname or a.name) == name]
        elif isinstance(node, ast.Import):
            out += [(node, a) for a in node.names if (a.asname or a.name.split('.')[0]) == name]
        elif isinstance(node, ast.Assign):
            out += [node for t in node.targets for n in ast.walk(t) if isinstance(n, ast.Name) and n.id == name]
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) and node.target.id == name and node.value:
            out.append(node)
        return out

    def resolve_name(self, path, name, depth=0):
        if depth > 20:
            raise Unresolved('import chain deeper than 20 at %s' % name)
        self.load(path, 'binding of %s' % name)
        top, nested = self.bindings(path, name)
        if nested:
            raise Unresolved('%s is also bound below module level in %s (lines %s)' % (name, path, [getattr(n[0] if isinstance(n, tuple) else n, 'lineno', None) for n in nested]))
        if len(top) != 1:
            raise Unresolved('%s has %d module-level bindings in %s' % (name, len(top), path))
        b = top[0]
        if isinstance(b, ast.ClassDef):
            self.steps.append({'name': name, 'file': path, 'found': 'class', 'lines': [b.lineno, b.end_lineno]})
            self.register_class(path, b)
            return ('class', path, b)
        if isinstance(b, tuple):
            node, alias = b
            if isinstance(node, ast.ImportFrom):
                mod = self.absolute(path, node)
                self.steps.append({'name': name, 'file': path, 'found': 'from-import', 'lines': [node.lineno, node.end_lineno],
                                   'statement': ast.get_source_segment(self.parsed[path][0], node), 'module': mod, 'imported': alias.name})
                target = self.module_file(mod)
                if target is None:
                    return ('external', mod, alias.name)
                sub = self.module_file(mod + '.' + alias.name)
                tops, _ = self.bindings(self.load(target, 'module %s' % mod) and target, alias.name)
                if not tops and sub:
                    return ('module', mod + '.' + alias.name)
                return self.resolve_name(target, alias.name, depth + 1)
            mod = alias.name if alias.asname else alias.name.split('.')[0]
            self.steps.append({'name': name, 'file': path, 'found': 'import', 'lines': [node.lineno, node.end_lineno], 'module': mod})
            return ('module', mod) if self.module_file(mod) else ('external_module', mod)
        raise Unresolved('%s is bound by %s at %s:%d' % (name, type(b).__name__, path, b.lineno))

    def resolve_expr(self, path, expr):
        if isinstance(expr, ast.Name):
            return self.resolve_name(path, expr.id)
        if isinstance(expr, ast.Attribute):
            inner = self.resolve_expr(path, expr.value)
            if inner[0] == 'module':
                target = self.module_file(inner[1])
                return self.resolve_name(self.load(target, 'module %s' % inner[1]) and target, expr.attr)
            if inner[0] == 'external_module':
                return ('external', inner[1], expr.attr)
            raise Unresolved('attribute base %s is not a module' % ast.dump(expr))
        raise Unresolved('base expression %s cannot be resolved statically' % ast.dump(expr))

    # ---------- classes ----------
    def class_info(self, key):
        path, node = key
        text = self.parsed[path][0]
        bases = []
        for b in node.bases:
            r = self.resolve_expr(path, b)
            if r[0] == 'class':
                bases.append(('class', r[1], r[2]))
            elif r[0] == 'external':
                bases.append(('external', r[1], r[2]))
            else:
                raise Unresolved('base %s of %s is a module' % (ast.get_source_segment(text, b), node.name))
        decorators = [ast.get_source_segment(text, d) for d in node.decorator_list]
        bad = [d for d in node.decorator_list if (dotted(d.func if isinstance(d, ast.Call) else d) or '') not in CLASS_DECORATORS_OK]
        if bad:
            raise Unresolved('class %s has decorators %s' % (node.name, decorators))
        return bases, decorators, [ast.get_source_segment(text, k) for k in node.keywords]

    def mro(self, ckey, seen=()):
        path, node = ckey
        ident = (path, node.name, node.lineno)
        if ident in seen:
            raise Unresolved('inheritance cycle at %s' % node.name)
        bases, _, _ = self.class_info(ckey)
        seqs = []
        for b in bases:
            if b[0] == 'class':
                seqs.append(self.mro((b[1], b[2]), seen + (ident,)))
            else:
                seqs.append(external_mro(b[1], b[2]))
        if not bases:
            seqs.append([('external', 'builtins', 'object')])
        seqs.append([self.key(b) for b in bases] or [('external', 'builtins', 'object')])
        return [('devkit', path, node.name, node.lineno)] + c3_merge(seqs)

    @staticmethod
    def key(b):
        return ('devkit', b[1], b[2].name, b[2].lineno) if b[0] == 'class' else ('external', b[1], b[2])

    def node_of(self, k):
        tree = self.parsed[k[1]][1]
        return next(n for n in ast.walk(tree) if isinstance(n, ast.ClassDef) and n.name == k[2] and n.lineno == k[3])


def external_mro(module, name):
    if module not in STDLIB_BASES:
        raise Unresolved('external base %s.%s is not a standard-library class; its body is not read' % (module, name))
    cls = getattr(importlib.import_module(module), name)
    return [('external', c.__module__, c.__qualname__) for c in cls.__mro__]


def c3_merge(seqs):
    seqs = [list(s) for s in seqs if s]
    out = []
    while seqs:
        for s in seqs:
            head = s[0]
            if not any(head in t[1:] for t in seqs):
                break
        else:
            raise Unresolved('no consistent C3 linearisation')
        out.append(head)
        seqs = [[x for x in t if x != head] for t in seqs]
        seqs = [t for t in seqs if t]
    return out


def class_body_defs(node, attr):
    top, nested = [], []
    for st in node.body:
        hit = Devkit._binds(st, attr)
        top += hit
        if not hit and not isinstance(st, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            for sub in ast.walk(st):
                if sub is not st:
                    nested += Devkit._binds(sub, attr)
    return top, nested


def describe_def(text, d):
    if isinstance(d, (ast.FunctionDef, ast.AsyncFunctionDef)):
        decs = [ast.get_source_segment(text, x) for x in d.decorator_list]
        kind = 'property' if decs == ['property'] else ('method' if not decs else 'decorated:' + ','.join(decs))
        return {'kind': kind, 'lines': [d.lineno, d.end_lineno], 'source': ast.get_source_segment(text, d), 'decorators': decs}
    if isinstance(d, (ast.Assign, ast.AnnAssign)):
        value = d.value
        kind = 'property(...) call' if isinstance(value, ast.Call) and dotted(value.func) == 'property' else 'class_attribute'
        return {'kind': kind, 'lines': [d.lineno, d.end_lineno], 'source': ast.get_source_segment(text, d)}
    return {'kind': type(d).__name__, 'lines': [getattr(d, 'lineno', None), getattr(d, 'end_lineno', None)]}


def init_assignments(text, fn):
    """`self.<attr> = ...` in one __init__: top-level statements (executed in order) and nested ones (conditional),
    plus the calls that could run further initialisers."""
    selfname = fn.args.args[0].arg if fn.args.args else None
    top, nested, calls = [], [], []
    for st in fn.body:
        targets = st.targets if isinstance(st, ast.Assign) else [st.target] if isinstance(st, (ast.AnnAssign, ast.AugAssign)) else []
        for t in targets:
            if isinstance(t, ast.Attribute) and isinstance(t.value, ast.Name) and t.value.id == selfname:
                top.append({'attr': t.attr, 'lines': [st.lineno, st.end_lineno], 'source': ast.get_source_segment(text, st),
                            'augmented': isinstance(st, ast.AugAssign), 'value': st.value})
        for sub in ast.walk(st):
            if sub is st:
                continue
            if isinstance(sub, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
                ts = sub.targets if isinstance(sub, ast.Assign) else [sub.target]
                for t in ts:
                    if isinstance(t, ast.Attribute) and isinstance(t.value, ast.Name) and t.value.id == selfname:
                        nested.append({'attr': t.attr, 'lines': [sub.lineno, sub.end_lineno], 'source': ast.get_source_segment(text, sub)})
        for sub in ast.walk(st):
            if isinstance(sub, ast.Call):
                f = sub.func
                is_super = isinstance(f, ast.Attribute) and isinstance(f.value, ast.Call) and dotted(f.value.func) == 'super'
                is_self_call = isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id == selfname
                is_init_call = isinstance(f, ast.Attribute) and f.attr == '__init__'
                if is_super or is_self_call or is_init_call:
                    calls.append({'lines': [sub.lineno, sub.end_lineno], 'source': ast.get_source_segment(text, sub)})
    return selfname, top, nested, calls


def lookup(dk, mro, attr):
    """Where `instance.<attr>` comes from, in Python's order.  Returns a dict; raises Unresolved."""
    trail = []
    type_hit = None
    for k in mro:
        if k[0] == 'devkit':
            node = dk.node_of(k)
            text = dk.parsed[k[1]][0]
            for special in ('__getattr__', '__getattribute__', '__slots__'):
                t, n = class_body_defs(node, special)
                if t or n:
                    raise Unresolved('%s defines %s; attribute lookup is not the default' % (k[2], special))
            top, nested = class_body_defs(node, attr)
            if nested:
                raise Unresolved('%s binds %s conditionally in its class body' % (k[2], attr))
            if len(top) > 1:
                raise Unresolved('%s binds %s %d times in its class body' % (k[2], attr, len(top)))
            trail.append({'class': k[2], 'file': k[1], 'class_lines': [node.lineno, node.end_lineno], 'defines': bool(top)})
            if top:
                type_hit = (k, describe_def(text, top[0]), top[0])
                break
        else:
            mod, name = k[1], k[2]
            if mod not in STDLIB_BASES:
                raise Unresolved('external class %s.%s in the MRO is not readable' % (mod, name))
            cls = getattr(importlib.import_module(mod), name.split('.')[-1])
            has = attr in vars(cls)
            if mod != 'builtins' and any(s in vars(cls) for s in ('__getattr__', '__getattribute__')):
                raise Unresolved('external class %s.%s overrides attribute lookup' % (mod, name))
            trail.append({'class': '%s.%s' % (mod, name), 'external_stdlib': True, 'defines': has})
            if has:
                raise Unresolved('standard-library class %s.%s defines %s' % (mod, name, attr))

    # the __init__ that runs: the first class in the MRO whose body defines __init__
    init_owner = None
    for k in mro:
        if k[0] != 'devkit':
            break
        node = dk.node_of(k)
        fn = [st for st in node.body if isinstance(st, ast.FunctionDef) and st.name == '__init__']
        if fn:
            init_owner = (k, fn[-1])
            break
    executed = None
    if init_owner:
        text = dk.parsed[init_owner[0][1]][0]
        selfname, top, nested, calls = init_assignments(text, init_owner[1])
        executed = {'class': init_owner[0][2], 'lines': [init_owner[1].lineno, init_owner[1].end_lineno], 'self': selfname,
                    'assignments': [{k2: v for k2, v in a.items() if k2 != 'value'} for a in top if a['attr'] == attr],
                    'conditional_assignments': [a for a in nested if a['attr'] == attr], 'calls': calls}
        mine = [a for a in top if a['attr'] == attr]
    else:
        mine, nested, calls = [], [], []
    # __init__ bodies that do not run (other classes in the MRO)
    unreached = []
    for k in mro:
        if k[0] != 'devkit' or (init_owner and k == init_owner[0]):
            continue
        node = dk.node_of(k)
        text = dk.parsed[k[1]][0]
        for fn in [st for st in node.body if isinstance(st, ast.FunctionDef) and st.name == '__init__']:
            _, t, n, _ = init_assignments(text, fn)
            for a in t + n:
                if a['attr'] == attr:
                    unreached.append({'class': k[2], 'init_lines': [fn.lineno, fn.end_lineno], 'lines': a['lines'], 'source': a['source']})

    res = {'attr': attr, 'mro_trail': trail, 'type_attribute': type_hit and {'class': type_hit[0][2], 'file': type_hit[0][1], **type_hit[1]},
           'executed_init': executed, 'unexecuted_init_assignments': unreached}
    if executed and (executed['conditional_assignments'] or calls):
        if executed['conditional_assignments']:
            raise Unresolved('%s is assigned conditionally in the __init__ that runs' % attr)
    if type_hit and type_hit[1]['kind'] == 'property':
        res['source'] = 'property'
        res['node'] = type_hit[2]
        res['self'] = type_hit[2].args.args[0].arg if type_hit[2].args.args else None
        return res
    if type_hit and type_hit[1]['kind'] not in ('method', 'class_attribute'):
        raise Unresolved('%s on the type is %s' % (attr, type_hit[1]['kind']))
    if mine:
        if executed['calls']:
            raise Unresolved('the __init__ that runs also calls %s; later assignments cannot be excluded statically'
                             % [c['source'] for c in executed['calls']])
        last = mine[-1]
        if last['augmented']:
            raise Unresolved('%s is last set by an augmented assignment' % attr)
        res['source'] = 'instance_assignment'
        res['node'] = last['value']
        res['self'] = executed['self']
        res['assignment'] = {k2: v for k2, v in last.items() if k2 != 'value'}
        res['assignment_count'] = len(mine)
        return res
    if type_hit:
        res['source'] = type_hit[1]['kind']
        res['node'] = None
        return res
    if unreached:
        if executed and executed['calls']:
            raise Unresolved('%s is assigned only in an __init__ of another class, and the __init__ that runs calls %s'
                             % (attr, [c['source'] for c in executed['calls']]))
        res['source'] = 'runtime_unreachable'
        return res
    res['source'] = 'not_found'
    return res


def is_self_attr(expr, selfname, attr):
    return isinstance(expr, ast.Attribute) and expr.attr == attr and isinstance(expr.value, ast.Name) and expr.value.id == selfname


def const(expr, values):
    return isinstance(expr, ast.Constant) and type(expr.value) in (int, float) and not isinstance(expr.value, bool) \
        and any(type(expr.value) is type(v) and expr.value == v for v in values)


def half_of_length(expr, selfname):
    """length / 2, length / 2.0, length * 0.5, 0.5 * length with length = self.length."""
    if not isinstance(expr, ast.BinOp):
        return None
    if isinstance(expr.op, ast.Div) and is_self_attr(expr.left, selfname, 'length') and const(expr.right, (2, 2.0)):
        return 'length / %r' % expr.right.value
    if isinstance(expr.op, ast.Mult) and is_self_attr(expr.left, selfname, 'length') and const(expr.right, (0.5,)):
        return 'length * 0.5'
    if isinstance(expr.op, ast.Mult) and const(expr.left, (0.5,)) and is_self_attr(expr.right, selfname, 'length'):
        return '0.5 * length'
    return None


def return_expr(fn):
    body = fn.body
    if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
        body = body[1:]
    if len(body) == 1 and isinstance(body[0], ast.Return) and body[0].value is not None:
        return body[0].value
    return None


def public(res):
    return {k: v for k, v in res.items() if k != 'node'}


def analyse(root, rel, want_sha, limit):
    """Yields (kind, fields) rows; the last row is ('verdict', ...)."""
    path = os.path.join(root, rel)
    raw = open(path, 'rb').read()
    got = sha_bytes(raw)
    st = os.stat(path)
    if got != want_sha:
        yield 'sha_changed', {'path': path, 'expected_sha256': want_sha, 'actual_sha256': got, 'size': len(raw)}
        yield 'verdict', {'result': 'STOP_SHA_CHANGED', 'reason': 'vehicle_parameters.py SHA differs from the stage B registration'}
        return
    yield 'vehicle_parameters_full', {'path': path, 'sha256': got, 'size': len(raw), 'mtime_ns': st.st_mtime_ns,
                                      'raw_b64': base64.b64encode(raw).decode('ascii'), 'text': raw.decode('utf-8')}
    dk = Devkit(root, limit)
    res_half = res_len = None
    try:
        text, tree = dk.load(path, 'vehicle_parameters.py (full text, B-2 item 1)')
        fn = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'get_pacifica_parameters']
        if len(fn) != 1:
            raise Unresolved('get_pacifica_parameters defined %d times at module level' % len(fn))
        call = return_expr(fn[0])
        if not (isinstance(call, ast.Call) and isinstance(call.func, ast.Name)):
            raise Unresolved('get_pacifica_parameters does not return a single constructor call')
        made = dk.resolve_name(path, call.func.id)
        if made[0] != 'class':
            raise Unresolved('get_pacifica_parameters calls %s, not a class' % call.func.id)
        ckey = (made[1], made[2])
        if made[2].name != 'VehicleParameters' or made[1] != path:
            raise Unresolved('the instantiated class is %s in %s' % (made[2].name, made[1]))
        mro = dk.mro(ckey)
        yield 'mro', {'instantiated': {'class': made[2].name, 'file': made[1], 'lines': [made[2].lineno, made[2].end_lineno],
                                       'by': ast.get_source_segment(text, fn[0])},
                      'mro': [{'class': k[2], 'file': k[1], 'line': k[3]} if k[0] == 'devkit' else {'class': '%s.%s' % (k[1], k[2]), 'external': True}
                              for k in mro],
                      'bases': {k[2]: [ast.get_source_segment(dk.parsed[k[1]][0], b) for b in dk.node_of(k).bases]
                                for k in mro if k[0] == 'devkit'},
                      'resolution_steps': dk.steps}
        res_half = lookup(dk, mro, 'half_length')
        yield 'half_length_source', public(res_half)
        res_len = lookup(dk, mro, 'length')
        yield 'length_source', public(res_len)
        init_fn = next(st for st in made[2].body if isinstance(st, ast.FunctionDef) and st.name == '__init__')
        error = None
    except Unresolved as exc:
        error = str(exc)
    except (OSError, SyntaxError, UnicodeDecodeError, StopIteration, KeyError, AttributeError, ImportError) as exc:
        error = '%s: %s' % (type(exc).__name__, exc)
    yield 'files_registered', {'files': list(dk.files.values()), 'size_limit_bytes': limit}
    if error:
        yield 'verdict', {'result': 'MISMATCH', 'reason': 'unresolvable: ' + error}
        return
    if res_half['source'] == 'runtime_unreachable':
        yield 'verdict', {'result': 'RUNTIME_UNREACHABLE',
                          'reason': 'half_length is only assigned in an __init__ that does not run',
                          'where': res_half['unexecuted_init_assignments']}
        return
    # pre-written rule
    form = None
    src_text = None
    if res_half['source'] == 'property':
        expr = return_expr(res_half['node'])
        form = expr is not None and half_of_length(expr, res_half['self'])
        src_text = res_half['type_attribute']['source']
    elif res_half['source'] == 'instance_assignment':
        form = half_of_length(res_half['node'], res_half['self'])
        src_text = res_half['assignment']['source']
    params = {a.arg for a in init_fn.args.args + init_fn.args.kwonlyargs}
    rebound = sorted({n.id for st in init_fn.body for n in ast.walk(st)
                      if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store) and n.id in ('front_length', 'rear_length')})
    length_ok = (res_len['source'] == 'instance_assignment' and res_len['executed_init']['class'] == 'VehicleParameters'
                 and isinstance(res_len['node'], ast.BinOp) and isinstance(res_len['node'].op, ast.Add)
                 and isinstance(res_len['node'].left, ast.Name) and res_len['node'].left.id == 'front_length'
                 and isinstance(res_len['node'].right, ast.Name) and res_len['node'].right.id == 'rear_length'
                 and {'front_length', 'rear_length'} <= params and not rebound)
    # informational re-check of the rest of the chain on the same text (stage B checked these already); it does not
    # enter the pre-written verdict
    chain = {'front_length_rear_length_are_init_parameters': {'front_length', 'rear_length'} <= params,
             'rebound_in_init': rebound}
    try:
        rac = lookup(dk, mro, 'rear_axle_to_center')
        rl = lookup(dk, mro, 'rear_length')
        rac_expr = return_expr(rac['node']) if rac.get('source') == 'property' else None
        chain.update({'rear_axle_to_center_source': rac['source'], 'rear_axle_to_center_is_half_length_minus_rear_length':
                      bool(rac_expr is not None and isinstance(rac_expr, ast.BinOp) and isinstance(rac_expr.op, ast.Sub)
                           and is_self_attr(rac_expr.left, rac['self'], 'half_length') and is_self_attr(rac_expr.right, rac['self'], 'rear_length')),
                      'rear_length_source': rl['source'], 'rear_length_is_parameter': bool(
                          rl.get('source') == 'instance_assignment' and isinstance(rl['node'], ast.Name) and rl['node'].id == 'rear_length')})
    except Unresolved as exc:
        chain['recheck_error'] = str(exc)
    lits = {kw.arg: kw.value for kw in call.keywords}
    try:
        front = decimal.Decimal(ast.get_source_segment(text, lits['front_length']))
        rear = decimal.Decimal(ast.get_source_segment(text, lits['rear_length']))
        chain['pacifica_front_length'] = str(front)
        chain['pacifica_rear_length'] = str(rear)
        chain['rear_axle_to_center_computed'] = str((front + rear) / 2 - rear)
    except Exception as exc:
        chain['pacifica_error'] = repr(exc)
    passed = bool(form) and length_ok
    yield 'verdict', {'result': 'PASS' if passed else 'MISMATCH', 'half_length_source': res_half['source'],
                      'half_length_definition': src_text, 'matched_form': form or None, 'length_resolves_to_vehicle_parameters_init': length_ok,
                      'length_assignment': res_len.get('assignment'), 'chain_recheck': chain,
                      'reason': None if passed else ('half_length definition is not one of the four forms' if not form
                                                     else 'length does not resolve to self.length = front_length + rear_length in VehicleParameters.__init__')}


def main():
    emit('nvidia_smi', **run(['nvidia-smi']))
    user = (run(['id', '-un']).get('stdout') or '').strip() or None
    emit('identity', user=user, python=sys.executable, python_version=sys.version, host=run(['hostname']).get('stdout', '').strip())
    emit('server_clock', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip())
    verdict = None
    for kind, fields in analyse(PAYLOAD['devkit_root'], PAYLOAD['vehicle_parameters_rel'], PAYLOAD['vehicle_parameters_sha256'],
                                PAYLOAD['size_limit_bytes']):
        emit(kind, **fields)
        if kind == 'verdict':
            verdict = fields['result']
    emit('server_clock_end', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip())
    emit('done', verdict=verdict)
    sys.exit({'PASS': 0, 'STOP_SHA_CHANGED': 3, 'MISMATCH': 5, 'RUNTIME_UNREACHABLE': 6}.get(verdict, 7))


if __name__ == '__main__':  # `python -` runs as __main__
    main()
