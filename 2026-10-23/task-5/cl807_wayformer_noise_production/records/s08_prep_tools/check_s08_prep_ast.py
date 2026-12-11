r"""CL807 seed 08, dispatch 46d78c38 section 6, owner ruling 2026-12-07 (OWNER_RULINGS_S08_STEP6_20261207.txt 93c75970):
AST comparison of the derived seed-08 production-path files (records/s08_production_prep_r1) against seed 07's signed
release r2 files (records/s07_production_prep_r2).

For each file it applies the allowed changes to seed 07's AST: a Constant on the stated line with the old value gets the
new value; an Import or ImportFrom on the stated line gets the new module name. It counts the hits and then requires
ast.dump of the result to equal ast.dump of the seed-08 file (docstrings included, line attributes left out).

It also requires:
- no allowed change lies inside the entry's Production class (share_worker and the per-window path);
- the admission module is byte-identical;
- the 08 gate root's bundle manifest (0d5f7db3, records/package_s08_gates_r1) differs from the 07 gate root's (1ce1ee30,
  records/package_s07_gates_r1) in exactly three listed lines: PRODUCTION_BINDINGS_CL788.json (07 d23bf877 / 08 e05e764a,
  the bindings file that adds 08's checkpoint), the gate acceptance plan (07 b6928f96 / 08 99f6dbe6) and the seed-bound gate
  script (run_cl807_s07.py ee117286 / run_cl807_s08.py 0545e0fb). Every other line is the same, so the share computation
  and noise sampling modules the candidate imports from the bundle (cl807_forward, cl807_artifacts, cl807_gates, model,
  gpu_rehearsal_r4, cl807_gpu_admission, wfledger) are byte-identical to seed 07's;
- the seed-bound gate script the entry imports as base (code/run_cl807_s08.py) equals run_cl807_s07.py's AST after three
  allowed changes: line 28 SEED, line 29 BINDINGS_SHA, line 87 the seed in one refusal message.

Self-tests on in-memory copies, each of which must be caught:
- a changed constant inside share_worker;
- entry line 122 reverted to seed 20261007;
- MTR line 166 reverted to run_cl807_s07;
- a changed end-handling constant in the MTR module (END_STATES);
- one changed manifest digest;
- the gate script's SEED reverted to 20261007.

usage: python -I -B check_s08_prep_ast.py
"""
import ast
from hashlib import sha256
from pathlib import Path

TASK = Path(__file__).resolve().parents[2]
CODE = TASK / 'code'
PREV = TASK / 'records/s07_production_prep_r2'
PREP = TASK / 'records/s08_production_prep_r1'
M07 = TASK / 'records/package_s07_gates_r1/BUNDLE_SHA256.txt'
M08 = TASK / 'records/package_s08_gates_r1/BUNDLE_SHA256.txt'
S07, S08 = '/tmp3/thsxw_wf/cl807/s07_gates_r1', '/tmp3/thsxw_wf/cl807/s08_gates_r1'
ALLOWED = {
    'run_cl807_production_nas_r4.py': [
        (11, 'const', S07, S08, 1),
        (12, 'const', '8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48',
         'df238b6f0d7b119aa1b567859d988041f6d17275dc6af85d098b8b7e6b5fae16', 1),
        (13, 'const', '1ce1ee304235513843365f15d7d3ad060fa8969a1e9e15ce9c435b7d12720236',
         '0d5f7db357eeb641fc709a11b8d326bba4c1779d98ac7cdcf552df47d11b9afe', 1),
        (15, 'const', 20261007, 20261008, 1),
        (19, 'const', '07 MTR record-only ruling is not bound', '08 MTR record-only ruling is not bound', 1),
        (65, 'import', 'run_cl807_s07', 'run_cl807_s08', 1),
        (122, 'const', 20261007, 20261008, 1),
        (132, 'const', 20261007, 20261008, 1),
    ],
    'cl807_nas_input_r1.py': [
        (7, 'const', '/tmp3/thsxw_wf/cl807/s07_production_prep_r2', '/tmp3/thsxw_wf/cl807/s08_production_prep_r1', 1),
        (38, 'const', 20261007, 20261008, 1),
    ],
    'cl807_mtr_record_r4.py': [
        (19, 'const', S07, S08, 1),
        (41, 'const', 's07_production_prep_r2', 's08_production_prep_r1', 1),
        (45, 'const', 20261007, 20261008, 1),
        (166, 'importfrom', 'run_cl807_s07', 'run_cl807_s08', 1),
    ],
    'run_cl807_resume_memory_v5.py': [
        (19, 'const', 20261007, 20261008, 1),
        (37, 'const', '/tmp3/thsxw_wf/cl807/s07_resume_memory_v5', '/tmp3/thsxw_wf/cl807/s08_resume_memory_v5', 1),
        (39, 'const', S07, S08, 1),
    ],
}
SOURCE_SHA = {
    'run_cl807_production_nas_r4.py': '05750714f248d6a2151b5498112c9aae3fe1dd2b6d4df9f141db0ae84d058f0c',
    'cl807_nas_input_r1.py': 'b3db42392d516ca05afbcb2e2f7cac05149814015f8ce5aac81285ef760e1950',
    'cl807_mtr_record_r4.py': '1232c6347aff5f9412220c345d3fe93f31f334c730810d5471d9945f92bc07b9',
    'run_cl807_resume_memory_v5.py': 'b950112a8ddbb647c97f3714f54aa47a6036867a5325f98e6e57bc241ab42408',
    'cl807_mig_memory_admission_v5.py': 'a860b81ad397c711f30708a230b48af37053edb770c8ca3c6692e97150a79449',
}
MAN07, MAN08 = ('1ce1ee304235513843365f15d7d3ad060fa8969a1e9e15ce9c435b7d12720236',
                '0d5f7db357eeb641fc709a11b8d326bba4c1779d98ac7cdcf552df47d11b9afe')
P = 'cl807_wayformer_noise_production/'
ONLY07 = {
    'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac  cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json',
    f'b6928f9615fe8000aeb2ad9a96bacf74023a824006f00c7dfcc38fdcbe64126f  {P}ACCEPTANCE_PLAN_CL807_S07_GATES_r1.md',
    f'ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722  {P}code/run_cl807_s07.py',
}
ONLY08 = {
    'e05e764a9b7d165f924e4e49dae83ab90702b16825e4e4624e87f3a37f903aa4  cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json',
    f'99f6dbe6ab34e4ef7a176beb6e94266067c28bf1f1255caba118e2d56fd97fef  {P}ACCEPTANCE_PLAN_CL807_S08_GATES_r1.md',
    f'0545e0fb192c632cdf972b77ce2440029825d2848f3c754d86564ade27240741  {P}code/run_cl807_s08.py',
}
GATE07, GATE08 = 'run_cl807_s07.py', 'run_cl807_s08.py'
GATE_SHA = ('ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722',
            '0545e0fb192c632cdf972b77ce2440029825d2848f3c754d86564ade27240741')
MSG = 'this seed-bound gate revision accepts only the {} WAVE; production needs its own release identity'
GATE_ALLOWED = [
    (28, 'const', 20261007, 20261008, 1),
    (29, 'const', 'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac',
     'e05e764a9b7d165f924e4e49dae83ab90702b16825e4e4624e87f3a37f903aa4', 1),
    (87, 'const', MSG.format(20261007), MSG.format(20261008), 1),
]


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


def compare_rules(rules, old_text, new_text, entry=False):
    tree07 = ast.parse(old_text)
    applier = Apply(rules)
    applier.visit(tree07)
    counts_ok = all(h == r[4] for h, r in zip(applier.hits, rules))
    equal = ast.dump(tree07, include_attributes=False) == ast.dump(ast.parse(new_text), include_attributes=False)
    inside = []
    if entry:
        lo, hi = production_class_lines(ast.parse(old_text))
        inside = [r[0] for r in rules if lo <= r[0] <= hi]
    return counts_ok and equal and not inside, dict(hits=applier.hits, counts_ok=counts_ok, ast_equal=equal,
                                                    changes_inside_Production_class=inside)


def compare(name, old_text, new_text):
    return compare_rules(ALLOWED[name], old_text, new_text, entry=name == 'run_cl807_production_nas_r4.py')


def manifest_check(m07_text, m08_text):
    old, new = set(m07_text.splitlines()), set(m08_text.splitlines())
    only07, only08 = old - new, new - old
    ok = only07 == ONLY07 and only08 == ONLY08 and len(old) == len(new)
    return ok, dict(lines_07=len(old), lines_08=len(new), same=len(old & new),
                    only_07=sorted(r.split('  ', 1)[1] + ' ' + r[:8] for r in only07),
                    only_08=sorted(r.split('  ', 1)[1] + ' ' + r[:8] for r in only08))


def main():
    bad = 0
    texts = {}
    for name, want in SOURCE_SHA.items():
        raw07 = (PREV / name).read_bytes()
        raw08 = (PREP / name).read_bytes()
        if sha256(raw07).hexdigest() != want:
            raise SystemExit(f'seed-07 r2 source differs: {name}')
        texts[name] = (raw07.decode('utf-8'), raw08.decode('utf-8'))
        if name not in ALLOWED:
            ok = raw07 == raw08
            print('AST_CASE', name, 'OK' if ok else 'DIFFERS', 'byte_identical', ok, sha256(raw08).hexdigest())
        else:
            ok, info = compare(name, *texts[name])
            print('AST_CASE', name, 'OK' if ok else 'DIFFERS', sha256(raw08).hexdigest(), info)
            for line, kind, old, new, count in ALLOWED[name]:
                print('   ALLOWED', name, f'line {line}', kind, repr(old), '->', repr(new), 'x', count)
        bad += not ok
    if (sha256(M07.read_bytes()).hexdigest(), sha256(M08.read_bytes()).hexdigest()) != (MAN07, MAN08):
        raise SystemExit('bundle manifest digests differ')
    m07, m08 = M07.read_text(encoding='utf-8'), M08.read_text(encoding='utf-8')
    ok, info = manifest_check(m07, m08)
    print('MANIFEST_CASE 07_vs_08_gate_root', 'OK' if ok else 'DIFFERS', info)
    bad += not ok

    g07, g08 = (CODE / GATE07).read_bytes(), (CODE / GATE08).read_bytes()
    if (sha256(g07).hexdigest(), sha256(g08).hexdigest()) != GATE_SHA:
        raise SystemExit('seed-bound gate script digests differ from the manifests')
    gate07, gate08 = g07.decode('utf-8'), g08.decode('utf-8')
    ok, info = compare_rules(GATE_ALLOWED, gate07, gate08)
    print('GATE_SCRIPT_CASE', GATE07, '->', GATE08, 'OK' if ok else 'DIFFERS', info)
    for line, kind, old, new, count in GATE_ALLOWED:
        print('   ALLOWED', GATE08, f'line {line}', kind, repr(old), '->', repr(new), 'x', count)
    bad += not ok

    entry07, entry08 = texts['run_cl807_production_nas_r4.py']
    mtr07, mtr08 = texts['cl807_mtr_record_r4.py']
    common = next(r for r in m08.splitlines() if r not in ONLY08)
    tests = [
        ('share_worker_constant_changed', lambda: compare('run_cl807_production_nas_r4.py', entry07,
                                                          entry08.replace("self.root / 'data_production' / phase",
                                                                          "self.root / 'data_production2' / phase", 1))[0]),
        ('entry_line122_seed_reverted', lambda: compare('run_cl807_production_nas_r4.py', entry07,
                                                        entry08.replace('seed=20261008,windows', 'seed=20261007,windows', 1))[0]),
        ('mtr_line166_import_reverted', lambda: compare('cl807_mtr_record_r4.py', mtr07,
                                                        mtr08.replace('from run_cl807_s08 import', 'from run_cl807_s07 import', 1))[0]),
        ('mtr_end_states_changed', lambda: compare('cl807_mtr_record_r4.py', mtr07,
                                                   mtr08.replace("END_STATES=('finished','controlled_stopped')",
                                                                 "END_STATES=('finished',)", 1))[0]),
        ('manifest_digest_changed', lambda: manifest_check(m07, m08.replace(common, '00000000' + common[8:], 1))[0]),
        ('gate_script_seed_reverted', lambda: compare_rules(GATE_ALLOWED, gate07,
                                                            gate08.replace('SEED = 20261008', 'SEED = 20261007', 1))[0]),
    ]
    for label, run in tests:
        caught = run() is False
        print('AST_SELFTEST', label, 'CAUGHT' if caught else 'MISSED')
        bad += not caught
    print('AST_TOTAL', len(SOURCE_SHA) + 2 + len(tests), 'UNEXPECTED', bad)
    print('AST_RESULT', 'PASS' if bad == 0 else 'FAIL')


if __name__ == '__main__':
    main()
