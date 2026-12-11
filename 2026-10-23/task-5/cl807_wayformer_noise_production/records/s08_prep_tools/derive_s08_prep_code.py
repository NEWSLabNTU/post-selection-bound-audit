r"""CL807 seed 08, dispatch 46d78c38 section 6 (line 29: step 6 in s08_production_prep_r1), owner ruling 2026-12-07
(records/OWNER_RULINGS_S08_STEP6_20261207.txt 93c75970, extending OWNER_RULINGS_S07_STEP6_20261207.txt 8df8ccb8 to seed 08):
derive the seed-08 production-path files from seed 07's signed release r2 (records/s07_production_prep_r2, PREP_SHA256
6ec5c4fd, approved release 35c620da) by exact, counted replacements of seed-identity constants 07 -> 08, into
records/s08_production_prep_r1/ (the PC copy of what goes to 142's s08_production_prep_r1). Each replacement must occur
the stated number of times, on the stated lines of the seed-07 file, or nothing is written.

Files:
- run_cl807_production_nas_r4.py (entry):
  - line 11, source root s07_gates_r1 -> s08_gates_r1;
  - lines 12-13, WAVE/manifest digests -> the 08 gate root's (read from records/package_s08_gates_r1 and checked here);
  - line 15, seed 20261007 -> 20261008;
  - line 19, record-only message 07 -> 08;
  - line 65, import run_cl807_s07 -> run_cl807_s08;
  - lines 122 and 132, event seed 20261007 -> 20261008.
- cl807_nas_input_r1.py: line 7, PREP s07_production_prep_r2 -> s08_production_prep_r1; line 38, seed.
- cl807_mtr_record_r4.py (07 r2 module with the MTR end handling):
  - line 19, SOURCE s07_gates_r1 -> s08_gates_r1 (GUARD on line 20 follows it; same bytes dcb15f83 in the 08 bundle);
  - line 41, s07_production_prep_r2 -> s08_production_prep_r1;
  - line 45, seed;
  - line 166, from run_cl807_s07 -> run_cl807_s08.
- run_cl807_resume_memory_v5.py (continuation form (i)): line 19, seed; line 37, attempt folder s07_resume_memory_v5 ->
  s08_resume_memory_v5; line 39, source root s07_gates_r1 -> s08_gates_r1.
- cl807_mig_memory_admission_v5.py: byte copy (reused unchanged).

Kept as is and reported: docstrings and comments that name seed 06 or 07 (entry line 1, MTR lines 1 and 2, and any other
line the KEPT_TEXT scan prints). They are text, not identity constants; comments are not in the AST.

Checks before writing:
- the five seed-07 files match r2's PREP_SHA256.txt and the signed release r2's entry and module digests;
- no 20261007, s07_, run_cl807_s07 or seed-07 WAVE/manifest digest is left;
- each file keeps its line count;
- the remaining "06"/"07" mentions are printed with line numbers.

usage: python -I -B derive_s08_prep_code.py
"""
from hashlib import sha256
import json
from pathlib import Path
import re

TASK = Path(__file__).resolve().parents[2]
REC = TASK / 'records'
BASE = REC / 's07_production_prep_r2'
OUT = REC / 's08_production_prep_r1'
PKG = REC / 'package_s08_gates_r1'
PREP07_SHA = '6ec5c4fdc27c29ffe57f5cf001be2baf348a005d61bf2be1c540e38a377e1349'
APPROVED07_SHA = '35c620da1937faa031db288f9bfe3fde323bb6b91ba42b4ece241dcccb3955df'
WAVE07 = '8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48'
MAN07 = '1ce1ee304235513843365f15d7d3ad060fa8969a1e9e15ce9c435b7d12720236'
WAVE08 = 'df238b6f0d7b119aa1b567859d988041f6d17275dc6af85d098b8b7e6b5fae16'
MAN08 = '0d5f7db357eeb641fc709a11b8d326bba4c1779d98ac7cdcf552df47d11b9afe'
SRC7 = "Path('/tmp3/thsxw_wf/cl807/s07_gates_r1')"
SRC8 = "Path('/tmp3/thsxw_wf/cl807/s08_gates_r1')"

# (seed-07 r2 file, its sha256, [(old, new, count, lines)])
SPECS = [
    ('run_cl807_production_nas_r4.py', '05750714f248d6a2151b5498112c9aae3fe1dd2b6d4df9f141db0ae84d058f0c', [
        (f'SOURCE = {SRC7}', f'SOURCE = {SRC8}', 1, (11,)),
        (WAVE07, WAVE08, 1, (12,)),
        (MAN07, MAN08, 1, (13,)),
        ("doc['seed']!=20261007", "doc['seed']!=20261008", 1, (15,)),
        ("'07 MTR record-only ruling is not bound'", "'08 MTR record-only ruling is not bound'", 1, (19,)),
        ('import run_cl807_s07 as base', 'import run_cl807_s08 as base', 1, (65,)),
        ('seed=20261007', 'seed=20261008', 2, (122, 132)),
    ]),
    ('cl807_nas_input_r1.py', 'b3db42392d516ca05afbcb2e2f7cac05149814015f8ce5aac81285ef760e1950', [
        ("PREP=Path('/tmp3/thsxw_wf/cl807/s07_production_prep_r2')", "PREP=Path('/tmp3/thsxw_wf/cl807/s08_production_prep_r1')", 1, (7,)),
        ("doc['seed']!=20261007", "doc['seed']!=20261008", 1, (38,)),
    ]),
    ('cl807_mtr_record_r4.py', '1232c6347aff5f9412220c345d3fe93f31f334c730810d5471d9945f92bc07b9', [
        (f'SOURCE={SRC7}', f'SOURCE={SRC8}', 1, (19,)),
        ("SOURCE.parent/'s07_production_prep_r2'", "SOURCE.parent/'s08_production_prep_r1'", 1, (41,)),
        ("doc.get('cl807_seed')!=20261007", "doc.get('cl807_seed')!=20261008", 1, (45,)),
        ('from run_cl807_s07 import BINDINGS_SHA,SEED,local_path', 'from run_cl807_s08 import BINDINGS_SHA,SEED,local_path', 1, (166,)),
    ]),
    ('run_cl807_resume_memory_v5.py', 'b950112a8ddbb647c97f3714f54aa47a6036867a5325f98e6e57bc241ab42408', [
        ("('cl807-continuation-v5',20261007,own,'owner_authorized')", "('cl807-continuation-v5',20261008,own,'owner_authorized')", 1, (19,)),
        ("Path('/tmp3/thsxw_wf/cl807/s07_resume_memory_v5')", "Path('/tmp3/thsxw_wf/cl807/s08_resume_memory_v5')", 1, (37,)),
        (f'source={SRC7}', f'source={SRC8}', 1, (39,)),
    ]),
    ('cl807_mig_memory_admission_v5.py', 'a860b81ad397c711f30708a230b48af37053edb770c8ca3c6692e97150a79449', []),
]
LEFTOVER = ['20261007', 's07_', 'run_cl807_s07', WAVE07, MAN07]


def lines_of(text, needle):
    return tuple(i for i, line in enumerate(text.splitlines(), 1) if needle in line)


def main():
    if (sha256((PKG / 'WAVE.json').read_bytes()).hexdigest(), sha256((PKG / 'BUNDLE_SHA256.txt').read_bytes()).hexdigest()) != (
            WAVE08, MAN08):
        raise SystemExit('08 gate package WAVE or manifest differs')
    prep07 = (BASE / 'PREP_SHA256.txt').read_bytes()
    if sha256(prep07).hexdigest() != PREP07_SHA:
        raise SystemExit('seed-07 r2 PREP_SHA256.txt differs')
    listed = dict(reversed(r.split('  ', 1)) for r in prep07.decode('utf-8').splitlines())
    approved = (BASE / 'PRODUCTION_RELEASE_APPROVED_CL807_S07_r2.json').read_bytes()
    if sha256(approved).hexdigest() != APPROVED07_SHA:
        raise SystemExit('seed-07 signed release r2 differs')
    rel = json.loads(approved)
    signed = {'run_cl807_production_nas_r4.py': rel['entry_sha256'], 'cl807_nas_input_r1.py': rel['nas_input']['module_sha256'],
              'cl807_mtr_record_r4.py': rel['training_control']['module_sha256']}
    if rel['status'] != 'approved':
        raise SystemExit('seed-07 release r2 is not the signed one')
    if OUT.exists():
        raise SystemExit(f'output folder exists: {OUT}')
    out = []
    for name, want, edits in SPECS:
        raw = (BASE / name).read_bytes()
        got = sha256(raw).hexdigest()
        if got != want or listed.get(name) != want or signed.get(name, want) != want:
            raise SystemExit(f'seed-07 r2 source differs from PREP_SHA256 or the signed release: {name}')
        text = raw.decode('utf-8')
        for old, new, count, lines in edits:
            found = text.count(old)
            where = lines_of(text, old)
            if found != count or where != lines:
                raise SystemExit(f'{name}: expected {count} at lines {lines}, found {found} at {where}: {old[:70]!r}')
            text = text.replace(old, new)
        left = [t for t in LEFTOVER if t in text]
        if left or text.count('\n') != raw.decode('utf-8').count('\n'):
            raise SystemExit(f'{name}: seed-07 identity token left {left} or line count changed')
        kept = [(i, line.strip()[:110]) for i, line in enumerate(text.splitlines(), 1) if re.search(r'\b0[67]\b|seed-0[67]', line)]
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
