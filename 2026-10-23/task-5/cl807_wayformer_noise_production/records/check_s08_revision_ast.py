"""AST comparison of run_cl807_s08.py against run_cl807_r2.py (dispatch 46d78c38 section 3, plan rows A1/S2).

Allowed differences: SEED value; the BINDINGS_SHA value (seed-08 bindings file); the seed refusal message at r2:83-84; the dispatch binding at r2:85 plus the new
GATES_DISPATCH_SHA constant; one new import of cl807_shard_records; the new methods record_identity, window_evidence,
cpu_shard, cpu_merge; the cpu-shard/cpu-merge parser entries and their two branches in main(). Everything else must be
AST-identical. Also checks that window_evidence holds r2's per-window loop statements (r2:145-162) and that cpu_merge
holds r2's once-per-process statements (r2:132-138), its nine gate calls (r2:166-174) and its final guard check.
usage: python check_s08_revision_ast.py R2 S08 [--selftest]
"""
import ast
import copy
import sys
from hashlib import sha256
from pathlib import Path

NEW_METHODS = {'record_identity', 'window_evidence', 'cpu_shard', 'cpu_merge'}
GATES = '46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b'
BINDINGS_S08 = 'e05e764a9b7d165f924e4e49dae83ab90702b16825e4e4624e87f3a37f903aa4'


def dump(node):
    return ast.dump(node, include_attributes=False)


def dumps(nodes):
    return [dump(n) for n in nodes]


def run_class(tree):
    return next(x for x in tree.body if isinstance(x, ast.ClassDef) and x.name == 'Run')


def methods(cls):
    return {x.name: x for x in cls.body if isinstance(x, ast.FunctionDef)}


def func(tree, name):
    return next(x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name == name)


def is_assign(node, name):
    return isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) \
        and node.targets[0].id == name


def compare(old_src, new_src):
    problems = []
    old, new = ast.parse(old_src), ast.parse(new_src)

    # module level
    new_body = []
    imports = 0
    for node in new.body:
        if isinstance(node, ast.ImportFrom) and node.module == 'cl807_shard_records':
            imports += 1
            continue
        if is_assign(node, 'GATES_DISPATCH_SHA'):
            if not (isinstance(node.value, ast.Constant) and node.value.value == GATES):
                problems.append('GATES_DISPATCH_SHA value differs from the filled dispatch digest')
            continue
        new_body.append(node)
    if imports != 1:
        problems.append(f'expected one cl807_shard_records import, found {imports}')
    if len(new_body) != len(old.body):
        problems.append('module statement count differs beyond the allowed additions')
    for a, b in zip(old.body, new_body):
        if is_assign(a, 'SEED') and is_assign(b, 'SEED'):
            if not (isinstance(b.value, ast.Constant) and b.value.value == 20261008):
                problems.append('SEED is not 20261008')
            continue
        if is_assign(a, 'BINDINGS_SHA') and is_assign(b, 'BINDINGS_SHA'):
            if not (isinstance(b.value, ast.Constant) and b.value.value == BINDINGS_S08):
                problems.append('BINDINGS_SHA is not the seed-08 bindings digest')
            continue
        if isinstance(a, ast.ClassDef) and a.name == 'Run':
            continue
        if isinstance(a, ast.FunctionDef) and a.name == 'main':
            continue
        if dump(a) != dump(b):
            problems.append(f'module statement changed at r2 line {a.lineno}')

    # class Run
    old_m, new_m = methods(run_class(old)), methods(run_class(new))
    if set(new_m) != set(old_m) | NEW_METHODS:
        problems.append(f'method set differs: added {sorted(set(new_m)-set(old_m))}, removed {sorted(set(old_m)-set(new_m))}')
    for name, node in old_m.items():
        if name == '__init__':
            continue
        if name in new_m and dump(node) != dump(new_m[name]):
            problems.append(f'unrelated method changed: {name}')
    oi, ni = old_m['__init__'].body, new_m['__init__'].body
    if len(oi) != len(ni):
        problems.append('__init__ statement count differs')
    changed = [i for i, (a, b) in enumerate(zip(oi, ni)) if dump(a) != dump(b)]
    allowed = []
    for i in changed:
        src = ast.unparse(oi[i])
        if "doc['seed'] == SEED" in src or "doc['dispatch_sha256']" in src:
            allowed.append(i)
    if changed != allowed or len(allowed) != 2:
        problems.append(f'__init__ changes outside the seed refusal and dispatch binding: {changed}')
    else:
        seed_new, disp_new = ast.unparse(ni[allowed[0]]), ast.unparse(ni[allowed[1]])
        if "doc['seed'] == SEED and doc['scope'] == 'rehearsal'" not in seed_new:
            problems.append('seed refusal condition changed')
        if "GATES_DISPATCH_SHA" not in disp_new or "DISPATCH_SHA, VOLUME_SHA" not in disp_new:
            problems.append('dispatch binding does not keep r4/volume and add the gates dispatch')

    # window_evidence == r2 per-window loop body without the window counter and the event line
    cpu = old_m['cpu']
    scope_loop = next(x for x in cpu.body if isinstance(x, ast.For))
    window_loop = next(x for x in scope_loop.body if isinstance(x, ast.For))
    expected = [s for s in window_loop.body
                if not (isinstance(s, ast.AugAssign) and isinstance(s.target, ast.Name) and s.target.id == 'windows')
                and not (isinstance(s, ast.Expr) and isinstance(s.value, ast.Call)
                         and getattr(s.value.func, 'id', None) == 'event')]
    if len(expected) != len(window_loop.body) - 2:
        problems.append('could not isolate the r2 per-window statements')
    we = new_m.get('window_evidence')
    if we is None or dumps(we.body[2:-1]) != dumps(expected):
        problems.append('window_evidence does not hold the r2 per-window statements unchanged')

    # cpu_merge: once-per-process statements, nine gate calls, final guard check
    merge = new_m.get('cpu_merge')
    if merge is not None:
        once_old = cpu.body[1:7]
        start = next((i for i, s in enumerate(merge.body) if is_assign(s, 'floor')), None)
        once_new = merge.body[start:start+6] if start is not None else []
        if dumps(once_new) != dumps(once_old):
            problems.append('cpu_merge once-per-process statements differ from r2:132-138')
        gates_old = [s for s in scope_loop.body if isinstance(s, ast.Expr) and 'self.gate(' in ast.unparse(s)]
        merge_loop = [s for s in merge.body if isinstance(s, ast.For)][-1]
        gates_new = [s for s in merge_loop.body if isinstance(s, ast.Expr) and 'self.gate(' in ast.unparse(s)]
        if len(gates_old) != 9 or dumps(gates_new) != dumps(gates_old):
            problems.append('cpu_merge gate calls differ from r2:166-174')
        if dump(cpu.body[-2]) not in dumps(merge.body):
            problems.append('cpu_merge lacks the final guard check')

    # main(): remove the added parser statements and branches, then compare
    om, nm = func(old, 'main'), copy.deepcopy(func(new, 'main'))
    added_parsers = [s for s in nm.body if 'shard_parser' in ast.unparse(s) or 'merge_parser' in ast.unparse(s)]
    if len(added_parsers) != 7:
        problems.append(f'expected 7 added parser statements, found {len(added_parsers)}')
    nm.body = [s for s in nm.body if s not in added_parsers]
    chain = next(s for s in nm.body if isinstance(s, ast.If) and "args.op == 'cpu'" in ast.unparse(s.test))
    removed, node = 0, chain
    while node.orelse and len(node.orelse) == 1 and isinstance(node.orelse[0], ast.If):
        nxt = node.orelse[0]
        test = ast.unparse(nxt.test)
        if test in ("args.op == 'cpu-shard'", "args.op == 'cpu-merge'"):
            node.orelse = nxt.orelse
            removed += 1
            continue
        node = nxt
    if removed != 2:
        problems.append(f'expected two added op branches in main, found {removed}')
    if dump(om) != dump(nm):
        problems.append('main differs beyond the added parser entries and branches')
    return problems


MUTATIONS = [
    ('ordinal from shard position', "        window, ordinal, meta = self.window(wid), self.wids[wid], self.meta[wid]\n"
     "        original_input(window, meta)\n        for method in METHODS:\n            zero.update(zero_input(window, method, ordinal))\n"
     "            for a in range(len(AMPS[method])):\n                floor.check()\n                one = positive_input(window, method, a, ordinal)\n"
     "                compare_group(one, counts[(wid, method, a)])\n                positive.update(one)\n                groups += 1\n"
     "                draw = Draws(window, method, a, ordinal)\n                with tempfile.TemporaryDirectory(prefix='k_', dir=self.root) as test:\n"
     "                    for version in VERSIONS:\n                        header = share_identity(self.binding, method, a, version, scope='gate', windows_sha=ws)\n"
     "                        markers.update(tagged_roundtrip(draw, header, Path(test) / version))\n        pseudo += pseudo_reference(self.ledger, meta)\n"
     "        original_input(window, meta)\n        return zero",
     None),
    ('unrelated zero_scope change', "        ws = self.rehearsal_sha if scope == 'rehearsal' else self.all_sha\n        for name, receipt in cpu.items():",
     "        ws = self.all_sha if scope == 'rehearsal' else self.all_sha\n        for name, receipt in cpu.items():"),
    ('merge gate P from positive', "            zero, positive, markers, groups, pseudo, windows = merge_scope(\n                windows_dir, identity, scope, steps[scope], self.wids)\n            self.gate('P', dict(zero), scope)",
     "            zero, positive, markers, groups, pseudo, windows = merge_scope(\n                windows_dir, identity, scope, steps[scope], self.wids)\n            self.gate('P', dict(positive), scope)"),
    ('seed constant', "SEED = 20261008\n", "SEED = 20261007\n"),
    ('bindings digest back to d23bf877', "BINDINGS_SHA = 'e05e764a9b7d165f924e4e49dae83ab90702b16825e4e4624e87f3a37f903aa4'\n", "BINDINGS_SHA = 'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac'\n"),
]


def main():
    old_path, new_path = Path(sys.argv[1]), Path(sys.argv[2])
    old_src, new_src = old_path.read_text(encoding='utf-8'), new_path.read_text(encoding='utf-8')
    print('r2', sha256(old_path.read_bytes()).hexdigest())
    print('s08', sha256(new_path.read_bytes()).hexdigest())
    problems = compare(old_src, new_src)
    for p in problems:
        print('PROBLEM', p)
    print('AST_CHECK', 'PASS' if not problems else 'FAIL')
    status = 0 if not problems else 1
    if '--selftest' in sys.argv:
        for name, old, new in MUTATIONS:
            if new is None:
                # replace the cache ordinal in window_evidence only (the second occurrence of the line)
                line = "        window, ordinal, meta = self.window(wid), self.wids[wid], self.meta[wid]\n        original_input(window, meta)\n        for method in METHODS:\n            zero.update(zero_input(window, method, ordinal))\n            for a in range(len(AMPS[method])):\n                floor.check()\n                one = positive_input(window, method, a, ordinal)\n                compare_group(one, counts[(wid, method, a)])\n                positive.update(one)\n                groups += 1\n                draw = Draws(window, method, a, ordinal)\n                with tempfile.TemporaryDirectory(prefix='k_', dir=self.root) as test:\n                    for version in VERSIONS:\n                        header = share_identity(self.binding, method, a, version, scope='gate', windows_sha=ws)\n                        markers.update(tagged_roundtrip(draw, header, Path(test) / version))\n        pseudo += pseudo_reference(self.ledger, meta)\n        original_input(window, meta)\n        return zero"
                if new_src.count(line) != 1:
                    print('SELFTEST', name, 'SETUP_FAIL'); status = 1; continue
                mutated = new_src.replace(line, line.replace('self.wids[wid], self.meta[wid]', 'len(windows_dir.name), self.meta[wid]'))
            else:
                if new_src.count(old) != 1:
                    print('SELFTEST', name, 'SETUP_FAIL'); status = 1; continue
                mutated = new_src.replace(old, new)
            caught = bool(compare(old_src, mutated))
            print('SELFTEST', name, 'CAUGHT' if caught else 'MISSED')
            status |= 0 if caught else 1
        # the unmodified pair must pass (a passing case)
        print('SELFTEST unmodified', 'PASS' if not compare(old_src, new_src) else 'FAIL')
    sys.exit(status)


if __name__ == '__main__':
    main()
