r"""CL807 dispatch 46d78c38 sections 2-3, seed 08, step A: derive the seed-08 code and check tools from the seed-07 files by
exact, counted replacements. Every replacement must occur the stated number of times, or nothing is written.

  code/run_cl807_s07.py (ee117286)        -> code/run_cl807_s08.py: SEED 20261008; BINDINGS_SHA = the seed-08 bindings
                                              file (e05e764a); the refusal message names the 20261008 WAVE.
  records/check_s07_revision_ast.py       -> records/check_s08_revision_ast.py: SEED 20261008, BINDINGS_SHA allowed to equal
                                              e05e764a; self-tests: seed back to 20261007, bindings back to d23bf877.
  records/s07_tools/s4_job.sh             -> records/s08_tools/s4_job.sh: test root s08_shard_test_r1, entry run_cl807_s08.py.
  records/s07_tools/s4_single_reference.py -> records/s08_tools/s4_single_reference.py: loads run_cl807_s08.py.
  records/s07_tools/s5_compare.py         -> records/s08_tools/s5_compare.py: wording seed-07 -> seed-08 (logic unchanged).
s4_compare.py and test_cl807_shard_records_r3.py are seed-generic and are used unchanged.
usage: python -I -B derive_s08_code.py
"""
from hashlib import sha256
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
R = TASK / 'records'
OLD_B = 'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac'
NEW_B = 'e05e764a9b7d165f924e4e49dae83ab90702b16825e4e4624e87f3a37f903aa4'

SPECS = [
    (TASK / 'code/run_cl807_s07.py', 'ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722',
     TASK / 'code/run_cl807_s08.py', [
         ("SEED = 20261007\n", "SEED = 20261008\n", 1),
         (f"BINDINGS_SHA = '{OLD_B}'\n", f"BINDINGS_SHA = '{NEW_B}'\n", 1),
         ("accepts only the 20261007 WAVE", "accepts only the 20261008 WAVE", 1),
     ]),
    (R / 'check_s07_revision_ast.py', 'afb9a25cb972f93d90961e33641c6e21f4b7482f0d4ba0c580c735debb144e22',
     R / 'check_s08_revision_ast.py', [
         ('"""AST comparison of run_cl807_s07.py against', '"""AST comparison of run_cl807_s08.py against', 1),
         ("Allowed differences: SEED value;", "Allowed differences: SEED value; the BINDINGS_SHA value (seed-08 bindings file);", 1),
         ("usage: python check_s07_revision_ast.py R2 S07 [--selftest]", "usage: python check_s08_revision_ast.py R2 S08 [--selftest]", 1),
         ("GATES = '46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b'\n",
          "GATES = '46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b'\n"
          f"BINDINGS_S08 = '{NEW_B}'\n", 1),
         ("            if not (isinstance(b.value, ast.Constant) and b.value.value == 20261007):\n"
          "                problems.append('SEED is not 20261007')\n"
          "            continue\n",
          "            if not (isinstance(b.value, ast.Constant) and b.value.value == 20261008):\n"
          "                problems.append('SEED is not 20261008')\n"
          "            continue\n"
          "        if is_assign(a, 'BINDINGS_SHA') and is_assign(b, 'BINDINGS_SHA'):\n"
          "            if not (isinstance(b.value, ast.Constant) and b.value.value == BINDINGS_S08):\n"
          "                problems.append('BINDINGS_SHA is not the seed-08 bindings digest')\n"
          "            continue\n", 1),
         ("    ('seed constant', \"SEED = 20261007\\n\", \"SEED = 20261008\\n\"),\n",
          "    ('seed constant', \"SEED = 20261008\\n\", \"SEED = 20261007\\n\"),\n"
          f"    ('bindings digest back to d23bf877', \"BINDINGS_SHA = '{NEW_B}'\\n\", \"BINDINGS_SHA = '{OLD_B}'\\n\"),\n", 1),
         ("    print('s07', sha256(new_path.read_bytes()).hexdigest())", "    print('s08', sha256(new_path.read_bytes()).hexdigest())", 1),
     ]),
    (R / 's07_tools/s4_job.sh', '275b16dc50ac83c1d1c14c4ba5d2bdcc227bde0e2bdedc8cc6bc6375d9c18837',
     R / 's08_tools/s4_job.sh', [
         ("# CL807 seed 07,", "# CL807 seed 08,", 1),
         ("start_s07_s4_142.sh", "start_s08_s4_142.sh", 1),
         ("T=/tmp3/thsxw_wf/cl807/s07_shard_test_r1", "T=/tmp3/thsxw_wf/cl807/s08_shard_test_r1", 1),
         ("code/run_cl807_s07.py", "code/run_cl807_s08.py", 1),
     ]),
    (R / 's07_tools/s4_single_reference.py', '72dab7292d1e0b360314bac7189b55134f6b7aec7c5ce4e8513e95258e564719',
     R / 's08_tools/s4_single_reference.py', [
         ("spec_from_file_location('run_cl807_s07', code / 'run_cl807_s07.py')",
          "spec_from_file_location('run_cl807_s08', code / 'run_cl807_s08.py')", 1),
     ]),
    (R / 's07_tools/s5_compare.py', '642e076faa33a21821bbd2c97216babc04dd592804f0b765da58efb66e5fbfd3',
     R / 's08_tools/s5_compare.py', [
         ("seed-07", "seed-08", 6),
         ("S07_GATES_ROOT", "S08_GATES_ROOT", 1),
         ("s07_sha256=", "s08_sha256=", 1),
     ]),
]


def main():
    out = []
    for source, want, target, edits in SPECS:
        raw = source.read_bytes()
        if sha256(raw).hexdigest() != want:
            raise SystemExit(f'source digest differs: {source.name}')
        text = raw.decode('utf-8')
        for old, new, count in edits:
            found = text.count(old)
            if found != count:
                raise SystemExit(f'{source.name}: expected {count} occurrence(s), found {found}: {old[:70]!r}')
            text = text.replace(old, new)
        if target.exists():
            raise SystemExit(f'target exists: {target}')
        out.append((source, target, text.encode('utf-8'), len(edits)))
    (R / 's08_tools').mkdir()
    for source, target, data, n in out:
        with target.open('xb') as handle:
            handle.write(data)
        print('DERIVED', target.relative_to(TASK).as_posix(), sha256(data).hexdigest(), len(data),
              'from', source.relative_to(TASK).as_posix(), 'edits', n)


if __name__ == '__main__':
    main()
