r"""CL807 seed 07, dispatch 46d78c38 section 6, owner rulings 2026-12-07 (OWNER_RULINGS_S07_STEP6_20261207.txt 8df8ccb8):
AST comparison of the derived seed-07 production-path files (records/s07_production_prep_r1) against seed 06's (code/).

For each file it applies the allowed changes to seed 06's AST: a Constant on the stated line with the old value gets the
new value; an Import or ImportFrom on the stated line gets the new module name. It counts the hits and then requires
ast.dump of the result to equal ast.dump of the seed-07 file (docstrings included, line attributes left out).

It also requires:
- no allowed change lies inside the entry's Production class (share_worker and the per-window path);
- the admission module is byte-identical;
- every line of seed 06's bundle manifest (cf19c196, records/package_scopefix_r2) is present unchanged in the 07 gate root's
  manifest (1ce1ee30, records/package_s07_gates_r1). So the share computation and noise sampling modules the candidate
  imports from the bundle (cl807_forward, cl807_artifacts, cl807_gates, model, gpu_rehearsal_r4, cl807_gpu_admission,
  wfledger) are byte-identical, and the 07-only additions are listed.

Self-tests on in-memory copies, each of which must be caught:
- a changed constant inside share_worker;
- entry line 122 reverted to seed 20261006;
- MTR line 103 reverted to run_cl807_r2;
- one changed manifest digest.

usage: python -I -B check_s07_prep_ast.py
"""
import ast
from hashlib import sha256
from pathlib import Path

TASK = Path(__file__).resolve().parents[2]
CODE = TASK / 'code'
PREP = TASK / 'records/s07_production_prep_r1'
M06 = TASK / 'records/package_scopefix_r2/BUNDLE_SHA256.txt'
M07 = TASK / 'records/package_s07_gates_r1/BUNDLE_SHA256.txt'
S06, S07 = '/tmp3/thsxw_wf/cl807/r4_scopefix_a03', '/tmp3/thsxw_wf/cl807/s07_gates_r1'
ALLOWED = {
    'run_cl807_production_nas_r4.py': [
        (11, 'const', S06, S07, 1),
        (12, 'const', '46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c',
         '8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48', 1),
        (13, 'const', 'cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf',
         '1ce1ee304235513843365f15d7d3ad060fa8969a1e9e15ce9c435b7d12720236', 1),
        (15, 'const', 20261006, 20261007, 1),
        (19, 'const', '06 MTR record-only ruling is not bound', '07 MTR record-only ruling is not bound', 1),
        (65, 'import', 'run_cl807_r2', 'run_cl807_s07', 1),
        (122, 'const', 20261006, 20261007, 1),
        (132, 'const', 20261006, 20261007, 1),
    ],
    'cl807_nas_input_r1.py': [
        (7, 'const', '/tmp3/thsxw_wf/cl807/s06_nas_input_prep', '/tmp3/thsxw_wf/cl807/s07_production_prep_r1', 1),
        (38, 'const', 20261006, 20261007, 1),
    ],
    'cl807_mtr_record_r4.py': [
        (15, 'const', S06, S07, 1),
        (35, 'const', 's06_production_r4', 's07_production_prep_r1', 1),
        (39, 'const', 20261006, 20261007, 1),
        (103, 'importfrom', 'run_cl807_r2', 'run_cl807_s07', 1),
    ],
    'run_cl807_resume_memory_v5.py': [
        (19, 'const', 20261006, 20261007, 1),
        (37, 'const', '/tmp3/thsxw_wf/cl807/s06_resume_memory_v5', '/tmp3/thsxw_wf/cl807/s07_resume_memory_v5', 1),
        (39, 'const', S06, S07, 1),
    ],
}
SOURCE_SHA = {
    'run_cl807_production_nas_r4.py': 'a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c',
    'cl807_nas_input_r1.py': 'e3cf1d70eba7fe1657050ec7fb4dc52ffba72e52814edbf3a28422654e3995b1',
    'cl807_mtr_record_r4.py': '4ad6e0452aacd8f3a5121f2e8c836d312cf8c8f6269d02c12160e9a71d498ce1',
    'run_cl807_resume_memory_v5.py': '951e6420381ad4543abee485a12e5db9d4ec3e1c76979375ee984ed4f93f81c1',
    'cl807_mig_memory_admission_v5.py': 'a860b81ad397c711f30708a230b48af37053edb770c8ca3c6692e97150a79449',
}


class Apply(ast.NodeTransformer):
    def __init__(self, rules):
        self.rules = rules
        self.hits = [0] * len(rules)

    def _match(self, node, kind, value):
        for i, (line, k, old, new, _) in enumerate(self.rules):
            if k == kind and getattr(node, 'lineno', None) == line and value == old and type(value) is type(old):
                self.hits[i] += 1
                return new
        return None

    def visit_Constant(self, node):
        new = self._match(node, 'const', node.value)
        if new is not None:
            node.value = new
        return node

    def visit_Import(self, node):
        for alias in node.names:
            new = self._match(node, 'import', alias.name)
            if new is not None:
                alias.name = new
        return node

    def visit_ImportFrom(self, node):
        new = self._match(node, 'importfrom', node.module)
        if new is not None:
            node.module = new
        return node


def production_class_lines(tree):
    cls = [n for n in ast.walk(tree) if isinstance(n, ast.ClassDef) and n.name == 'Production']
    if len(cls) != 1:
        raise ValueError('Production class not found once')
    return cls[0].lineno, cls[0].end_lineno


def compare(name, old_text, new_text):
    rules = ALLOWED[name]
    tree06 = ast.parse(old_text)
    applier = Apply(rules)
    applier.visit(tree06)
    counts_ok = all(h == r[4] for h, r in zip(applier.hits, rules))
    equal = ast.dump(tree06, include_attributes=False) == ast.dump(ast.parse(new_text), include_attributes=False)
    inside = []
    if name == 'run_cl807_production_nas_r4.py':
        lo, hi = production_class_lines(ast.parse(old_text))
        inside = [r[0] for r in rules if lo <= r[0] <= hi]
    return counts_ok and equal and not inside, dict(hits=applier.hits, counts_ok=counts_ok, ast_equal=equal,
                                                    changes_inside_Production_class=inside)


def manifest_check(m06_text, m07_text):
    old, new = set(m06_text.splitlines()), set(m07_text.splitlines())
    missing = sorted(old - new)
    added = sorted(new - old)
    return not missing, dict(seed06_lines=len(old), kept=len(old & new), missing_or_changed=missing,
                             added=[row.split('  ', 1)[1] for row in added])


def main():
    bad = 0
    texts = {}
    for name, want in SOURCE_SHA.items():
        raw06 = (CODE / name).read_bytes()
        raw07 = (PREP / name).read_bytes()
        if sha256(raw06).hexdigest() != want:
            raise SystemExit(f'seed-06 source differs: {name}')
        texts[name] = (raw06.decode('utf-8'), raw07.decode('utf-8'))
        if name not in ALLOWED:
            ok = raw06 == raw07
            print('AST_CASE', name, 'OK' if ok else 'DIFFERS', 'byte_identical', ok, sha256(raw07).hexdigest())
        else:
            ok, info = compare(name, *texts[name])
            print('AST_CASE', name, 'OK' if ok else 'DIFFERS', sha256(raw07).hexdigest(), info)
            for line, kind, old, new, count in ALLOWED[name]:
                print('   ALLOWED', name, f'line {line}', kind, repr(old), '->', repr(new), 'x', count)
        bad += not ok
    m06, m07 = M06.read_text(encoding='utf-8'), M07.read_text(encoding='utf-8')
    if (sha256(M06.read_bytes()).hexdigest(), sha256(M07.read_bytes()).hexdigest()) != (
            'cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf',
            '1ce1ee304235513843365f15d7d3ad060fa8969a1e9e15ce9c435b7d12720236'):
        raise SystemExit('bundle manifest digests differ')
    ok, info = manifest_check(m06, m07)
    print('MANIFEST_CASE seed06_lines_in_07_gate_root', 'OK' if ok else 'DIFFERS', info)
    bad += not ok

    entry06, entry07 = texts['run_cl807_production_nas_r4.py']
    mtr06, mtr07 = texts['cl807_mtr_record_r4.py']
    tests = [
        ('share_worker_constant_changed', lambda: compare('run_cl807_production_nas_r4.py', entry06,
                                                          entry07.replace("self.root / 'data_production' / phase",
                                                                          "self.root / 'data_production2' / phase", 1))[0]),
        ('entry_line122_seed_reverted', lambda: compare('run_cl807_production_nas_r4.py', entry06,
                                                        entry07.replace('seed=20261007,windows', 'seed=20261006,windows', 1))[0]),
        ('mtr_line103_import_reverted', lambda: compare('cl807_mtr_record_r4.py', mtr06,
                                                        mtr07.replace('from run_cl807_s07 import', 'from run_cl807_r2 import', 1))[0]),
        ('manifest_digest_changed', lambda: manifest_check(m06, m07.replace(m07.splitlines()[0][:8], '00000000', 1))[0]),
    ]
    for label, run in tests:
        caught = run() is False
        print('AST_SELFTEST', label, 'CAUGHT' if caught else 'MISSED')
        bad += not caught
    print('AST_TOTAL', len(SOURCE_SHA) + 1 + len(tests), 'UNEXPECTED', bad)
    print('AST_RESULT', 'PASS' if bad == 0 else 'FAIL')


if __name__ == '__main__':
    main()
