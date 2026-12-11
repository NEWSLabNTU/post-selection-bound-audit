r"""CL807 seed 07 release r2 (supplement 03 section 2, property M3): r2's staged code against r1's.

- Entry, continuation wrapper and memory admission module: r2 bytes equal r1 bytes. r1's AST check output
  (records/CHECK_S07_PREP_AST_OUTPUT.txt) showed these AST-identical to seed 06's outside the allowed constants, the
  allowed changes outside the Production class, and seed 06's bundle lines present unchanged in the 07 gate root; with the
  same bytes and the same bundle, the share computation and noise drawing stay AST-identical to seed 06's.
- NAS module: r1's AST with its line-7 folder constant s07_production_prep_r1 -> s07_production_prep_r2 equals r2's AST.
- MTR control module, top-level statements of r1 against r2 (ast.dump without line attributes):
  unchanged: module docstring, every import, SOURCE, GUARD, GUARD_SHA, kernels, identity, admission_probe,
  record_only_observer; folder constant only: load_control (s07_production_prep_r1 -> s07_production_prep_r2);
  renamed with an identical body: capture -> capture_live, validate_sample -> validate_live; changed: gpu_context;
  added: END_SCHEMA, END_STATES, end_record_path, ended, unless_ended, capture, validate_sample, end_aware_observer;
  removed: none. Any other change, or a declared one missing, fails. The unified text diff r1 -> r2 is printed.
Self-tests on in-memory copies, each of which must be caught: a constant changed in share_worker; a second NAS constant
changed; identity() changed in the MTR module; GUARD_SHA changed in the MTR module.

usage: python -I -B check_s07_prep_r2_ast.py
"""
import ast
import copy
import difflib
from hashlib import sha256
from pathlib import Path

TASK = Path(__file__).resolve().parents[2]
R1, R2 = TASK / 'records/s07_production_prep_r1', TASK / 'records/s07_production_prep_r2'
R1_AST_OUTPUT = TASK / 'records/CHECK_S07_PREP_AST_OUTPUT.txt'
SAME_BYTES = ['run_cl807_production_nas_r4.py', 'run_cl807_resume_memory_v5.py', 'cl807_mig_memory_admission_v5.py']
UNCHANGED = {'docstring', 'SOURCE', 'GUARD', 'GUARD_SHA', 'kernels', 'identity', 'admission_probe', 'record_only_observer'}
CONST_ONLY = {'load_control': ('s07_production_prep_r1', 's07_production_prep_r2')}
RENAMED = {'capture_live': 'capture', 'validate_live': 'validate_sample'}
CHANGED = {'gpu_context'}
ADDED = {'END_SCHEMA', 'END_STATES', 'end_record_path', 'ended', 'unless_ended', 'capture', 'validate_sample', 'end_aware_observer'}


def dump(node):
    return ast.dump(node, include_attributes=False)


def key(node):
    if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
        return node.name
    if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
        return node.targets[0].id
    if isinstance(node, (ast.Import, ast.ImportFrom)):
        return 'import ' + dump(node)
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
        return 'docstring'
    raise ValueError('unexpected top-level statement: ' + dump(node)[:80])


def top(text):
    nodes = {}
    for node in ast.parse(text).body:
        k = key(node)
        if k in nodes:
            raise ValueError('repeated top-level name: ' + k)
        nodes[k] = node
    return nodes


class Const(ast.NodeTransformer):
    def __init__(self, old, new):
        self.old, self.new, self.hits = old, new, 0

    def visit_Constant(self, node):
        if node.value == self.old and type(node.value) is type(self.old):
            node.value, self.hits = self.new, self.hits + 1
        return node


def renamed(node, name):
    other = copy.deepcopy(node)
    other.name = name
    return dump(other)


def mtr_compare(t1, t2):
    a, b = top(t1), top(t2)
    imports1 = {k for k in a if k.startswith('import ')}
    imports2 = {k for k in b if k.startswith('import ')}
    rows, ok = [], imports1 == imports2
    rows.append(('imports', 'unchanged' if ok else 'DIFFER', len(imports2)))
    for name in sorted(UNCHANGED):
        same = name in a and name in b and dump(a[name]) == dump(b[name])
        rows.append((name, 'unchanged' if same else 'DIFFERS', ''))
        ok &= same
    for name, (old, new) in CONST_ONLY.items():
        node = copy.deepcopy(a[name])
        t = Const(old, new)
        t.visit(node)
        same = t.hits == 1 and dump(node) == dump(b[name])
        rows.append((name, 'folder constant only' if same else 'DIFFERS', f'{old} -> {new} x {t.hits}'))
        ok &= same
    for new_name, old_name in RENAMED.items():
        same = new_name in b and renamed(a[old_name], new_name) == dump(b[new_name])
        rows.append((new_name, f'r1 {old_name} renamed, body identical' if same else 'DIFFERS', ''))
        ok &= same
    for name in sorted(CHANGED):
        present = name in a and name in b and dump(a[name]) != dump(b[name])
        rows.append((name, 'changed' if present else 'NOT CHANGED OR MISSING', ''))
        ok &= present
    names1 = {k for k in a if not k.startswith('import ')}
    names2 = {k for k in b if not k.startswith('import ')}
    added = (names2 - names1 - set(RENAMED)) | (ADDED & names1 & names2)
    removed = names1 - names2
    declared = UNCHANGED | set(CONST_ONLY) | set(RENAMED) | CHANGED | ADDED
    undeclared = sorted(names2 - declared)
    rows.append(('added', 'as declared' if added == ADDED else 'DIFFERS', sorted(added)))
    rows.append(('removed', 'none' if not removed else 'DIFFERS', sorted(removed)))
    rows.append(('undeclared r2 names', 'none' if not undeclared else 'DIFFERS', undeclared))
    ok &= added == ADDED and not removed and not undeclared
    return ok, rows


def nas_compare(t1, t2):
    tree = ast.parse(t1)
    t = Const('/tmp3/thsxw_wf/cl807/s07_production_prep_r1', '/tmp3/thsxw_wf/cl807/s07_production_prep_r2')
    t.visit(tree)
    return t.hits == 1 and dump(tree) == dump(ast.parse(t2)), t.hits


def main():
    bad = 0
    r1_out = R1_AST_OUTPUT.read_text(encoding='utf-8')
    for name in SAME_BYTES:
        b1, b2 = (R1 / name).read_bytes(), (R2 / name).read_bytes()
        h = sha256(b2).hexdigest()
        listed = name in ('run_cl807_production_nas_r4.py', 'run_cl807_resume_memory_v5.py', 'cl807_mig_memory_admission_v5.py') and (
            f'AST_CASE {name} OK' in r1_out)
        ok = b1 == b2 and listed
        print('R2_AST_CASE', name, 'OK' if ok else 'DIFFERS', 'byte_identical_to_r1', b1 == b2, 'r1_ast_case_ok', listed, h)
        bad += not ok
    ok = 'AST_RESULT PASS' in r1_out
    print('R2_AST_CASE r1_ast_output_pass', 'OK' if ok else 'DIFFERS', sha256(R1_AST_OUTPUT.read_bytes()).hexdigest())
    bad += not ok
    n1, n2 = (R1 / 'cl807_nas_input_r1.py').read_text(encoding='utf-8'), (R2 / 'cl807_nas_input_r1.py').read_text(encoding='utf-8')
    ok, hits = nas_compare(n1, n2)
    print('R2_AST_CASE cl807_nas_input_r1.py', 'OK' if ok else 'DIFFERS', 'folder constant hits', hits,
          sha256((R2 / 'cl807_nas_input_r1.py').read_bytes()).hexdigest())
    bad += not ok
    m1, m2 = (R1 / 'cl807_mtr_record_r4.py').read_text(encoding='utf-8'), (R2 / 'cl807_mtr_record_r4.py').read_text(encoding='utf-8')
    ok, rows = mtr_compare(m1, m2)
    print('R2_AST_CASE cl807_mtr_record_r4.py', 'OK' if ok else 'DIFFERS', sha256((R2 / 'cl807_mtr_record_r4.py').read_bytes()).hexdigest())
    for row in rows:
        print('   MTR_TOP', *row)
    bad += not ok
    print('=== unified diff r1 -> r2, cl807_mtr_record_r4.py')
    for line in difflib.unified_diff(m1.splitlines(), m2.splitlines(), 'r1/cl807_mtr_record_r4.py', 'r2/cl807_mtr_record_r4.py', lineterm=''):
        print(line)
    print('=== end of diff')
    e2 = (R2 / 'run_cl807_production_nas_r4.py').read_text(encoding='utf-8')
    tests = [
        ('share_worker_constant_changed', lambda: e2.replace("self.root / 'data_production' / phase",
                                                             "self.root / 'data_production2' / phase", 1).encode() == (R1 / 'run_cl807_production_nas_r4.py').read_bytes()),
        ('nas_second_constant_changed', lambda: nas_compare(n1, n2.replace('2916', '2915', 1))[0]),
        ('mtr_identity_changed', lambda: mtr_compare(m1, m2.replace("ticks!=doc['pid_start_ticks']", "ticks==ticks", 1))[0]),
        ('mtr_guard_sha_changed', lambda: mtr_compare(m1, m2.replace("GUARD_SHA='dcb15f83", "GUARD_SHA='00000000", 1))[0]),
    ]
    for label, run in tests:
        caught = run() is False
        print('R2_AST_SELFTEST', label, 'CAUGHT' if caught else 'MISSED')
        bad += not caught
    print('R2_AST_TOTAL', len(SAME_BYTES) + 3 + len(tests), 'UNEXPECTED', bad)
    print('R2_AST_RESULT', 'PASS' if bad == 0 else 'FAIL')


if __name__ == '__main__':
    main()
