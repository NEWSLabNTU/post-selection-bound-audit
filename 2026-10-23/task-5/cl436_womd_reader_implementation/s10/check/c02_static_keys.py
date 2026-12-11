"""CL436 supplement 10, check 02: static pre-run scan of a built candidate tree. Runs no reader code; writes nothing.

usage: c02_static_keys.py TREE

A every string constant of the S1 modules that has the shape of a field name, and every key of the binding record, is
  tested against the writer's FORBIDDEN_FIELD pattern (both parsed from the tree). The output keys that cl485_core and
  cl474_core produce are tested through the string constants and keyword names of those two files. One source word is
  expected to match and is renamed before writing: zero_error_window_frames (amendment 01, row 278).
B the six wording patterns of the joint module match the packaged registration exactly once each.
C the names the stand-in counters wrap exist in the modules they wrap.
Exit 1 on any unexpected match or miss.
"""
import ast
import pathlib
import re
import sys

T = pathlib.Path(sys.argv[1]).resolve()
n = [0, 0]


def tree(rel):
    return ast.parse((T / rel).read_text(encoding='utf-8'))


def mark(ok, *what):
    n[0] += 1
    n[1] += not ok
    print('ok  ' if ok else 'FAIL', *what)


pattern = None
for node in tree('womdr/writers.py').body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', None) == 'FORBIDDEN_FIELD':
        pattern = ast.literal_eval(node.value.args[0])
rx = re.compile(pattern, re.I)

print('## A field names')
SKIP_VALUES = {'traj', 'probs', 'truth'}                  # input array / context names read by the code, never written
names = {}
for rel in ('womdr/projection_sign.py', 'womdr/projection_sign_joint.py', 'womdr/projection_bindings.py',
            'frozen/cl485_core.py', 'frozen/cl474_core.py'):
    for node in ast.walk(tree(rel)):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and re.fullmatch(r'[A-Za-z0-9_./]+', node.value):
            names.setdefault(node.value, rel)
        elif isinstance(node, ast.keyword) and node.arg:
            names.setdefault(node.arg, rel)
renamed = 'zero_error_window_frames'
for name in sorted(names):
    hit = bool(rx.search(name))
    if name in SKIP_VALUES:
        print('input name, not a field |', name, names[name])
    elif name == renamed:
        mark(hit, 'expected match, renamed before writing |', name)
    else:
        mark(not hit, name, '|', names[name])

print('## B wording patterns')
add = sorted((T / 'governing/projection_sign').glob('ADDENDUM_*.md'))[0].read_text(encoding='utf-8')
pats = [r'\{(reached 0\.80 / [^}]*)\}', r'the reading carries "([^"]*)"', r'showing combined results carries "([^"]*)"',
        r'Failed seeds are printed as "([^"]*)"', r'^## 6 Disclosure[^\n]*\n\n"(.*)"$']
pats += [r'^\| %s \| (.*) \|$' % re.escape(c) for c in ('L ≥ 0.80', '0.50 ≤ L < 0.80', 'L < 0.50')]
src = (T / 'womdr/projection_sign_joint.py').read_text(encoding='utf-8')
for p in pats[:5]:
    mark(p in src, 'pattern is the one in the module |', p)
for p in pats:
    found = re.findall(p, add, re.M)
    mark(len(found) == 1, 'matches', len(found), '|', repr(found[0][:90]) if found else '')

print('## C wrapped names')
WRAPPED = {'womdr/provider.py': ('select_provider', 'consume_attempt', 'SyntheticProvider', 'RealProvider'),
           'womdr/census.py': ('prepare_mapping',), 'womdr/draws.py': ('build_matrix',), 'womdr/inputs.py': ('Cache',),
           'cl298/cl240_core.py': ('donor_pools', 'stream'), 'womdr/seed_main.py': ('select_provider',)}
for rel, wanted in WRAPPED.items():
    top = set()
    for node in tree(rel).body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            top.add(node.name)
        elif isinstance(node, ast.ImportFrom):
            top.update(a.asname or a.name for a in node.names)
    for w in wanted:
        mark(w in top, 'module attribute |', rel, w)

print('## total %d, failed %d' % (n[0], n[1]))
sys.exit(1 if n[1] else 0)
