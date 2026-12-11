r"""CL807 seed 07, dispatch 46d78c38 section 6 step 1 (candidate), owner rulings 2026-12-07
(records/OWNER_RULINGS_S07_STEP6_20261207.txt 8df8ccb8): derive the seed-07 production-path files from seed 06's, by exact,
counted replacements, into records/s07_production_prep_r1/ (the PC copy of what goes to 142's s07_production_prep_r1).
Each replacement must occur the stated number of times, on the stated lines of the seed-06 file, or nothing is written.

Files:
- run_cl807_production_nas_r4.py (entry):
  - line 11, source root r4_scopefix_a03 -> s07_gates_r1;
  - lines 12-13, WAVE/manifest digests -> the 07 gate root's (read from records/package_s07_gates_r1 and checked here);
  - line 15, seed 20261006 -> 20261007;
  - line 19, record-only message 06 -> 07;
  - line 65, import run_cl807_r2 -> run_cl807_s07;
  - lines 122 and 132, event seed 20261006 -> 20261007.
- cl807_nas_input_r1.py: line 7, PREP s06_nas_input_prep -> s07_production_prep_r1; line 38, seed.
- cl807_mtr_record_r4.py:
  - line 15, SOURCE r4_scopefix_a03 -> s07_gates_r1 (GUARD on line 16 follows it; same bytes dcb15f83 in the 07 bundle);
  - line 35, s06_production_r4 -> s07_production_prep_r1;
  - line 39, seed;
  - line 103, from run_cl807_r2 -> run_cl807_s07.
- run_cl807_resume_memory_v5.py (continuation form (i)): line 19, seed; line 37, attempt folder s06_resume_memory_v5 ->
  s07_resume_memory_v5; line 39, source root r4_scopefix_a03 -> s07_gates_r1.
- cl807_mig_memory_admission_v5.py: byte copy (reused unchanged).

Kept as is and reported: docstrings and comments that mention seed 06 (entry line 1, MTR lines 1 and 94, admission
lines 1 and 53). They are text, not identity constants.

Checks after the replacements:
- no 20261006, r4_scopefix_a03, s06_, run_cl807_r2 or seed-06 digest is left;
- each file keeps its line count;
- the remaining "06" mentions are printed with line numbers.

usage: python -I -B derive_s07_prep_code.py
"""
from hashlib import sha256
from pathlib import Path
import re

TASK = Path(__file__).resolve().parents[2]
CODE = TASK / 'code'
OUT = TASK / 'records/s07_production_prep_r1'
PKG = TASK / 'records/package_s07_gates_r1'
WAVE06 = '46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c'
MAN06 = 'cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf'
WAVE07 = '8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48'
MAN07 = '1ce1ee304235513843365f15d7d3ad060fa8969a1e9e15ce9c435b7d12720236'
SRC = "Path('/tmp3/thsxw_wf/cl807/r4_scopefix_a03')"
SRC7 = "Path('/tmp3/thsxw_wf/cl807/s07_gates_r1')"

# (seed-06 file, its sha256, [(old, new, count, lines)])
SPECS = [
    ('run_cl807_production_nas_r4.py', 'a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c', [
        (f'SOURCE = {SRC}', f'SOURCE = {SRC7}', 1, (11,)),
        (WAVE06, WAVE07, 1, (12,)),
        (MAN06, MAN07, 1, (13,)),
        ("doc['seed']!=20261006", "doc['seed']!=20261007", 1, (15,)),
        ("'06 MTR record-only ruling is not bound'", "'07 MTR record-only ruling is not bound'", 1, (19,)),
        ('import run_cl807_r2 as base', 'import run_cl807_s07 as base', 1, (65,)),
        ('seed=20261006', 'seed=20261007', 2, (122, 132)),
    ]),
    ('cl807_nas_input_r1.py', 'e3cf1d70eba7fe1657050ec7fb4dc52ffba72e52814edbf3a28422654e3995b1', [
        ("PREP=Path('/tmp3/thsxw_wf/cl807/s06_nas_input_prep')", "PREP=Path('/tmp3/thsxw_wf/cl807/s07_production_prep_r1')", 1, (7,)),
        ("doc['seed']!=20261006", "doc['seed']!=20261007", 1, (38,)),
    ]),
    ('cl807_mtr_record_r4.py', '4ad6e0452aacd8f3a5121f2e8c836d312cf8c8f6269d02c12160e9a71d498ce1', [
        (f'SOURCE={SRC}', f'SOURCE={SRC7}', 1, (15,)),
        ("SOURCE.parent/'s06_production_r4'", "SOURCE.parent/'s07_production_prep_r1'", 1, (35,)),
        ("doc.get('cl807_seed')!=20261006", "doc.get('cl807_seed')!=20261007", 1, (39,)),
        ('from run_cl807_r2 import BINDINGS_SHA,SEED,local_path', 'from run_cl807_s07 import BINDINGS_SHA,SEED,local_path', 1, (103,)),
    ]),
    ('run_cl807_resume_memory_v5.py', '951e6420381ad4543abee485a12e5db9d4ec3e1c76979375ee984ed4f93f81c1', [
        ("('cl807-continuation-v5',20261006,own,'owner_authorized')", "('cl807-continuation-v5',20261007,own,'owner_authorized')", 1, (19,)),
        ("Path('/tmp3/thsxw_wf/cl807/s06_resume_memory_v5')", "Path('/tmp3/thsxw_wf/cl807/s07_resume_memory_v5')", 1, (37,)),
        (f'source={SRC}', f'source={SRC7}', 1, (39,)),
    ]),
    ('cl807_mig_memory_admission_v5.py', 'a860b81ad397c711f30708a230b48af37053edb770c8ca3c6692e97150a79449', []),
]
LEFTOVER = ['20261006', 'r4_scopefix_a03', 's06_', 'run_cl807_r2', WAVE06, MAN06]


def lines_of(text, needle):
    return tuple(i for i, line in enumerate(text.splitlines(), 1) if needle in line)


def main():
    if (sha256((PKG / 'WAVE.json').read_bytes()).hexdigest(), sha256((PKG / 'BUNDLE_SHA256.txt').read_bytes()).hexdigest()) != (
            WAVE07, MAN07):
        raise SystemExit('07 gate package WAVE or manifest differs')
    if OUT.exists():
        raise SystemExit(f'output folder exists: {OUT}')
    out = []
    for name, want, edits in SPECS:
        raw = (CODE / name).read_bytes()
        if sha256(raw).hexdigest() != want:
            raise SystemExit(f'seed-06 source differs: {name}')
        text = raw.decode('utf-8')
        for old, new, count, lines in edits:
            found = text.count(old)
            where = lines_of(text, old)
            if found != count or where != lines:
                raise SystemExit(f'{name}: expected {count} at lines {lines}, found {found} at {where}: {old[:70]!r}')
            text = text.replace(old, new)
        left = [t for t in LEFTOVER if t in text]
        if left or text.count('\n') != raw.decode('utf-8').count('\n'):
            raise SystemExit(f'{name}: seed-06 identity token left {left} or line count changed')
        kept = [(i, line.strip()[:110]) for i, line in enumerate(text.splitlines(), 1) if re.search(r'\b06\b|seed-06', line)]
        out.append((name, raw, text.encode('utf-8'), edits, kept))
    OUT.mkdir(parents=False)
    for name, raw, data, edits, kept in out:
        with (OUT / name).open('xb') as handle:
            handle.write(data)
        print('DERIVED', name, sha256(data).hexdigest(), len(data), 'from', sha256(raw).hexdigest(),
              'replacements', [(lines, count) for _, _, count, lines in edits] or 'byte copy',
              'identical' if data == raw else 'changed')
        for i, line in kept:
            print('  KEPT_TEXT', name, f'line {i}:', line)
    print('DERIVED_FILES', len(out), 'folder', OUT.name)


if __name__ == '__main__':
    main()
