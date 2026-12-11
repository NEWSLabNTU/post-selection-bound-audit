"""CL999G supplement 01 section 2: classify the successful opens of the v0/L recomputation trace whose path text
contains 'label' or 'scenario'.  Counts only; never prints a path.

Rules, constants and functions taken from CL999F classify_hits_01.py (bdde9f37...), unchanged: SCENARIONET, ENV,
FRAGMENTS, CLASSES, CALL_TT, PATH, the parse block (acceptance_checks_02.py lines 83-110), hits(), classify(), show().
Changed: class A is the 35 bound names under CODE_ROOT plus restage_v0L.py under RESTAGE_DIR; no a1/r2 digests or
totals; the result line is 'RESTAGE TRACE PASS' when the outside count is 0 for both fragments, else 'RESTAGE TRACE
FAIL'.  Three planted lines are classified in memory as in CL999F (one per class it should land in).
usage: python -I -B classify_restage_01.py TRACE CODE_ROOT RESTAGE_DIR
exit: 0 PASS, 1 FAIL or plant mismatch, 2 usage.
"""
import hashlib
import os
import re
import sys

ENV = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/'
FRAGMENTS = ('label', 'scenario')
CLASSES = ('A_code_root', 'B_scenarionet', 'C_environment', 'outside')
CODE_NAMES = (
    'actions.py', 'anchor_keys_v1.py', 'apply_heldout_r3.py', 'cl131/__init__.py', 'cl131/cache_build.py',
    'cl131/common.py', 'cl131/invariants.py', 'cl131/ledger.py', 'cl131/lw_report.py', 'cl131/model_adapter.py',
    'cl131/native_rows.py', 'cl131/predictor_quality.py', 'cl131/scoring.py', 'cl131/semantics.py', 'cl131/speed.py',
    'cl162/__init__.py', 'cl162/core.py', 'cl162/features_v1.py', 'cl240_core.py', 'cl243_core.py', 'cl244_core.py',
    'cl247_core.py', 'cl248_core.py', 'cl253_core.py', 'cl259_core.py', 'cl449/__init__.py', 'cl449/inputs.py',
    'coverage_v1.py', 'displacement.py', 'first_round_refs.py', 'handoff.py', 'load_heldout.py', 'prejoin.py',
    'prelabel.py', 'read_isolation_retry.py',
)
RESTAGE_NAMES = ('restage_v0L.py',)
SCENARIONET = (
    '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/__editable__.scenarionet-0.0.1.pth',
    '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/__pycache__/__editable___scenarionet_0_0_1_finder.cpython-310.pyc',
)
CALL_TT = re.compile(r'\b(open|openat|openat2)\((.*)\)\s*=\s*(-?\d+)')
PATH = re.compile(r'^(?:[A-Z_0-9]+(?:<[^>]*>)?, )?"((?:[^"\\]|\\.)*)"')

# ---- acceptance_checks_02.py lines 83-110, verbatim ----
OPEN = re.compile(r'^(\d+)\s+(openat2?|open)\((.*)$')
RESUMED = re.compile(r'^(\d+)\s+<\.\.\. (openat2?|open) resumed>(.*)$')
CALL = re.compile(r'^(?:[A-Z_]+(?:<[^>]*>)?, )?"((?:[^"\\]|\\.)*)", ([A-Z_|0-9x]+)')
RESULT = re.compile(r'\)\s+=\s+(-?\d+)(?:<[^>]*>)?(?:\s+([A-Z]+))?')


def parse_trace(lines):
    pending, events = {}, []
    for line in lines:
        m = OPEN.match(line)
        if m:
            pid, _, rest = m.groups()
            call = CALL.match(rest)
            if not call:
                continue
            if '<unfinished ...>' in rest:
                pending[pid] = call.groups()
                continue
            result = RESULT.search(rest)
            if result:
                events.append((*call.groups(), int(result.group(1)), result.group(2)))
            continue
        m = RESUMED.match(line)
        if m and m.group(1) in pending:
            result = RESULT.search(m.group(3))
            if result:
                events.append((*pending.pop(m.group(1)), int(result.group(1)), result.group(2)))
    return events
# ---- end of verbatim block ----


def digest(path):
    h, size = hashlib.sha256(), 0
    with open(path, 'rb') as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b''):
            h.update(chunk)
            size += len(chunk)
    return h.hexdigest(), size


def hits(lines):
    out = []
    for line in lines:
        m = CALL_TT.search(line)
        if not m or int(m.group(3)) < 0:
            continue
        low = m.group(2).lower()
        found = [f for f in FRAGMENTS if f in low]
        if found:
            p = PATH.match(m.group(2))
            out.append((found, p.group(1) if p else None))
    return out


def classify(found_hits, bound):
    table = {f: {c: 0 for c in CLASSES + ('total', 'outside_normpath_in_A', 'outside_path_unparsed')} for f in FRAGMENTS}
    for found, path in found_hits:
        if path is not None and path in bound:
            kind = 'A_code_root'
        elif path is not None and path in SCENARIONET:
            kind = 'B_scenarionet'
        elif path is not None and path.startswith(ENV):
            kind = 'C_environment'
        else:
            kind = 'outside'
        for f in found:
            table[f]['total'] += 1
            table[f][kind] += 1
            if kind == 'outside':
                if path is None:
                    table[f]['outside_path_unparsed'] += 1
                elif os.path.normpath(path) in bound:
                    table[f]['outside_normpath_in_A'] += 1
    return table


def show(tag, table):
    for f in FRAGMENTS:
        row = table[f]
        print('%s fragment %r: total %d, A_code_root %d, B_scenarionet %d, C_environment %d, outside %d, '
              'outside_normpath_in_A %d, outside_path_unparsed %d'
              % (tag, f, row['total'], row['A_code_root'], row['B_scenarionet'], row['C_environment'], row['outside'],
                 row['outside_normpath_in_A'], row['outside_path_unparsed']))


def main(argv):
    if len(argv) != 4:
        print('usage: classify_restage_01.py TRACE CODE_ROOT RESTAGE_DIR')
        return 2
    trace, code_root, restage_dir = argv[1], argv[2].rstrip('/'), argv[3].rstrip('/')
    bound = {code_root + '/' + n for n in CODE_NAMES} | {restage_dir + '/' + n for n in RESTAGE_NAMES}
    print('bound names %d, scenarionet paths %d' % (len(bound), len(SCENARIONET)))
    got, size = digest(trace)
    print('trace sha256 %s bytes %d' % (got, size))
    with open(trace, encoding='utf-8', errors='replace') as handle:
        lines = handle.read().splitlines()
    print('parse_trace events %d' % len(parse_trace(lines)))
    base = classify(hits(lines), bound)
    show('restage', base)
    plants = (
        ('code_root_postlabel_py', code_root + '/postlabel.py', 'outside'),
        ('environment_scenario_other', ENV + 'lib/python3.10/site-packages/scenario_dummy_module.py', 'C_environment'),
        ('home_label_dummy_npy', '/home/thsxw/x/label_dummy.npy', 'outside'),
    )
    planted_ok = True
    for name, path, want in plants:
        line = '999 openat(AT_FDCWD, "%s", O_RDONLY|O_CLOEXEC) = 7</x>' % path
        table = classify(hits(lines + [line]), bound)
        gained = sorted({c for f in FRAGMENTS for c in CLASSES if table[f][c] > base[f][c]})
        ok = gained == [want]
        planted_ok &= ok
        print('plant %s: gained %s, expected %s: %s' % (name, ','.join(gained) or 'none', want, 'PASS' if ok else 'MISMATCH'))
    print('plants %s' % ('PASS' if planted_ok else 'MISMATCH'))
    passed = all(base[f]['outside'] == 0 for f in FRAGMENTS)
    print('RESTAGE TRACE %s' % ('PASS' if passed and planted_ok else 'FAIL'))
    return 0 if passed and planted_ok else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
